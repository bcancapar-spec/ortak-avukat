#!/usr/bin/env python3
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
oa-sozlesme — izli_degisiklik.py  (2026-11-24, sürümsüz — REVİZE → WORD İZLİ DEĞİŞİKLİK)

NEDEN VAR: sözleşme müzakeresinde revize, karşı tarafa Word'ün "Değişiklikleri İzle"
görünümüyle gider; karşı vekil her değişikliği tek tek kabul ya da reddeder. Revizeyi düz
metin olarak vermek, karşılaştırmayı avukata elle yaptırır ve gözden kaçan bir değişiklik
müvekkilin aleyhine imzalanabilir. Bu motor karşı taraf taslağı ile revize metni
karşılaştırır ve farkı sözcük düzeyinde izli değişiklik (w:ins / w:del) olarak yeni bir .docx
belgesine yazar.

Üç güvence:
  · GİDİŞ-DÖNÜŞ: çıktıda "tümünü kabul et" = revize metin, "tümünü reddet" = karşı taraf
    metni. Motor bunu yazmadan ÖNCE kendisi doğrular; doğrulanamayan belge yazılmaz.
  · İÇ NOT DIŞARI ÇIKMAZ (anayasa m.6): revize metinde iç analiz izi ("İÇ NOT", geri çekilme
    pozisyonu, kırmızı çizgi, HTML yorumu) varsa belge ÜRETİLMEZ. Geri çekilme pozisyonları
    ve gerekçeler ayrı iç nottadır; karşı tarafa giden belgede yer almaz.
  · Girdilerin üzerine yazılmaz; yazım atomiktir; aynı girdi ve aynı tarih bayt bayt aynı
    belgeyi üretir.

SINIR (gizlenmez): çıktı YENİ bir belgedir. Karşı tarafın belgesindeki biçim, tablo, üst/alt
bilgi ve Word'ün otomatik numaralandırması taşınmaz; karşılaştırma paragraf metni üzerinden
yapılır. Karşı taraf belgesi otomatik numaralandırma kullanıyorsa numaralar metne yansımaz ve
motor bunu uyarır. Motor hangi değişikliğin yapılacağına karar vermez; revizeyi yazar ve
avukat yapar.

Kullanım:
    python izli_degisiklik.py --eski karsi-taraf.docx --yeni revize.md --cikti revize-izli.docx
        [--yazar "Vekil"] [--tarih 2026-11-24T10:00:00Z]

Girdi biçimleri: .docx (izli değişikliği varsa eklenen metin okunur, silinen okunmaz),
.md / .txt, .udf. Çıkış: 0 belge yazıldı (ya da fark yok) · 1 revizede iç not izi var ·
2 argüman hatası · 3 üretilemedi (girdi okunamadı ya da boş, çıktı yolu girdiyle aynı, öz
denetim başarısız).
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import argparse
import datetime
import difflib
import importlib.util
import io
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape, quoteattr

ARAC = "izli_degisiklik"
_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
_TARIH_RE = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
_BENZERLIK_ESIGI = 0.5    # altında kalan paragraf çifti "değişti" değil "silindi + eklendi" sayılır
_TR_KUCUK = {ord("İ"): "i", ord("I"): "ı"}
# Revize metinde bulunmaması gereken iç analiz izleri. NEDEN KATLANIR: iç not kalın, alıntı imli,
# madde imli, satır içi, şapkasız ya da ASCII yazılmış olabilir («**İÇ NOT:**», «> İç not», «IC
# NOT», «(iç not: …)»); süzgeç yalnız dost yazımı tanırsa iç analiz karşı tarafa giden belgeye
# "eklenen metin" olarak girer (anayasa m.6). Metin Türkçe küçük harfe ve ASCII'ye katlanır,
# Markdown imleri atılır, iz paragrafın HER yerinde aranır. Süzgeç bilinen izleri yakalar;
# tanımadığı bir iç notu yakalayamaz — revize metni göndermeden önce avukat okur.
_ASCII_KAT = str.maketrans("çğıöşüâîû", "cgiosuaiu")
_MD_IM_RE = re.compile(r"[*_`#>~\[\]()]+")
_IC_NOT_RE = re.compile(r"\bic\s+not(?:u|lar|lari)?\b|\bic\s+analiz|\bavukata\s+not|\bdahili\s+not|"
                        r"\bgeri\s+cekilme\s+pozisyon|\bfall[\s-]?back\b|\bred[\s-]?line\b|"
                        r"\bkirmizi\s+cizgi|\bmuzakere\s+notu|\balt\s+sinirimiz\b|"
                        r"\bkarsi\s+tarafa\s+soyleme")
# Tek paragrafta sözcük düzeyi karşılaştırmanın üst sınırı (belirteç çarpımı): üstünde paragraf
# "silindi + eklendi" yazılır. Karşılaştırma karesel büyür; sınırsız bırakılırsa tek uzun paragraf
# motoru dakikalarca kilitler.
_SOZCUK_FARKI_TAVANI = 4_000_000

_ICERIK_TURLERI = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-'
    'officedocument.wordprocessingml.document.main+xml"/></Types>')
_ILISKILER = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
    'relationships/officeDocument" Target="word/document.xml"/></Relationships>')
_SAYFA = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1417" w:right="1417" '
          'w:bottom="1417" w:left="1417" w:header="708" w:footer="708" w:gutter="0"/></w:sectPr>')


class UretilemezHatasi(Exception):
    """Belge ÜRETİLEMEDİ (çıkış 3)."""


_METIN_MOD = None


def _metin_modulu():
    """`sozlesme_metin_denetim.py` — süreç içinde, tek örnek. Sözleşme metni TEK yerden okunsun:
    denetimin gördüğü metin ile karşılaştırmanın gördüğü metin ayrışmasın."""
    global _METIN_MOD
    if _METIN_MOD is None:
        yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sozlesme_metin_denetim.py")
        spec = importlib.util.spec_from_file_location("_oa_izli_degisiklik_metin", yol)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _METIN_MOD = mod
    return _METIN_MOD


_MD_BAS_RE = re.compile(r"^\s{0,3}(?:#{1,6}\s+|>\s*)+")
_MD_VURGU_RE = re.compile(r"(\*\*|__)(?=\S)(.+?)(?<=\S)\1")


def _md_soy(satir):
    """Markdown başlık / alıntı imi ve kalın vurgu Word belgesine HARFİYEN girmesin: karşı
    tarafa giden sözleşmede `##` ya da `**` kalmaz. Madde imi (`- `) metnin parçası olabilir,
    dokunulmaz."""
    return _MD_VURGU_RE.sub(r"\2", _MD_BAS_RE.sub("", satir))


def paragraflar(yol, ham=False):
    """Dosyanın boş olmayan paragrafları (sağ boşluk atılmış). XML'de yasak denetim karakterleri
    atılır (belge bozulmasın). `.md` girdide Markdown imleri soyulur; `ham=True` soymadan verir
    (iç not denetimi imler soyulmadan ÖNCEKİ metinde de yapılır)."""
    mod = _metin_modulu()
    try:
        satirlar = mod.metin_oku(str(yol))
    except mod.GirdiHatasi as e:
        raise UretilemezHatasi(str(e)) from e
    satirlar = ["".join(c for c in s if c >= " " or c == "\t") for s in satirlar]
    if not ham and os.path.splitext(str(yol))[1].lower() == ".md":
        satirlar = [_md_soy(s) for s in satirlar]
    return [s.rstrip() for s in satirlar if s.strip()]


def _ic_not_izi(paragraf):
    katli = paragraf.translate(_TR_KUCUK).lower().translate(_ASCII_KAT)
    return "<!--" in katli or bool(_IC_NOT_RE.search(" ".join(_MD_IM_RE.sub(" ", katli).split())))


def ic_not_izleri(yeni):
    """Revize metinde iç analiz izi taşıyan paragrafların sıra numaraları."""
    return [i for i, p in enumerate(yeni, 1) if _ic_not_izi(p)]


class _Iz:
    """Her izli değişikliğe benzersiz kimlik veren öznitelik üreticisi."""

    def __init__(self, yazar, tarih):
        self.n, self.yazar, self.tarih = 0, quoteattr(yazar), quoteattr(tarih)

    def __call__(self):
        self.n += 1
        return 'w:id="%d" w:author=%s w:date=%s' % (self.n, self.yazar, self.tarih)


def _kosu(metin):
    return '<w:r><w:t xml:space="preserve">%s</w:t></w:r>' % escape(metin)


def _silinen_kosu(metin):
    return '<w:r><w:delText xml:space="preserve">%s</w:delText></w:r>' % escape(metin)


def _tam_paragraf(tur, metin, iz):
    """Bütünüyle eklenen ('ins') ya da silinen ('del') paragraf: paragraf işareti de izlidir."""
    govde = _kosu(metin) if tur == "ins" else _silinen_kosu(metin)
    return ('<w:p><w:pPr><w:rPr><w:%s %s/></w:rPr></w:pPr><w:%s %s>%s</w:%s></w:p>'
            % (tur, iz(), tur, iz(), govde, tur))


def _degisen_paragraf(eski, yeni, iz):
    """Sözcük düzeyi izli paragraf; paragraflar fazla farklıysa ya da karşılaştırma tavanı
    aşılıyorsa None (çağıran "silindi + eklendi" yazar)."""
    a, b = re.findall(r"\s+|\S+", eski), re.findall(r"\s+|\S+", yeni)
    if len(a) * len(b) > _SOZCUK_FARKI_TAVANI:
        return None
    esleyici = difflib.SequenceMatcher(None, a, b, autojunk=False)
    if esleyici.ratio() < _BENZERLIK_ESIGI:
        return None
    parca = []
    for tur, i1, i2, j1, j2 in esleyici.get_opcodes():
        if tur == "equal":
            parca.append(_kosu("".join(a[i1:i2])))
            continue
        if i2 > i1:
            parca.append("<w:del %s>%s</w:del>" % (iz(), _silinen_kosu("".join(a[i1:i2]))))
        if j2 > j1:
            parca.append("<w:ins %s>%s</w:ins>" % (iz(), _kosu("".join(b[j1:j2]))))
    return "<w:p>%s</w:p>" % "".join(parca)


def belge_xml(eski, yeni, yazar, tarih):
    """İki paragraf listesinden izli değişiklikli document.xml → (xml, sayımlar)."""
    iz = _Iz(yazar, tarih)
    P, s = [], {"degisen": 0, "eklenen": 0, "silinen": 0, "ayni": 0}
    for tur, i1, i2, j1, j2 in difflib.SequenceMatcher(None, eski, yeni, autojunk=False).get_opcodes():
        if tur == "equal":
            P += ["<w:p>%s</w:p>" % _kosu(x) for x in eski[i1:i2]]
            s["ayni"] += i2 - i1
            continue
        a, b = eski[i1:i2], yeni[j1:j2]
        ortak = min(len(a), len(b)) if tur == "replace" else 0
        for x, y in zip(a[:ortak], b[:ortak]):
            izli = _degisen_paragraf(x, y, iz)
            if izli is not None:
                P.append(izli)
                s["degisen"] += 1
            else:
                P += [_tam_paragraf("del", x, iz), _tam_paragraf("ins", y, iz)]
                s["silinen"] += 1
                s["eklenen"] += 1
        P += [_tam_paragraf("del", x, iz) for x in a[ortak:]]
        P += [_tam_paragraf("ins", y, iz) for y in b[ortak:]]
        s["silinen"] += len(a) - ortak
        s["eklenen"] += len(b) - ortak
    xml = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<w:document xmlns:w="%s">'
           '<w:body>%s%s</w:body></w:document>' % (_W_NS, "".join(P), _SAYFA))
    return xml, s


def _paragraf_izi(p, tur):
    pPr = p.find(_W + "pPr")
    rPr = pPr.find(_W + "rPr") if pPr is not None else None
    return rPr is not None and rPr.find(_W + tur) is not None


def kabul_metni(xml):
    """Bütün değişiklikler KABUL edilmiş hâlin paragrafları (revize metin)."""
    cikti = []
    for p in ET.fromstring(xml).iter(_W + "p"):
        if _paragraf_izi(p, "del"):
            continue
        metin = "".join(t.text or "" for t in p.iter(_W + "t"))
        if metin.strip():
            cikti.append(metin)
    return cikti


def ret_metni(xml):
    """Bütün değişiklikler REDDEDİLMİŞ hâlin paragrafları (karşı taraf metni)."""
    cikti = []
    for p in ET.fromstring(xml).iter(_W + "p"):
        if _paragraf_izi(p, "ins"):
            continue
        eklenenler = {id(t) for i in p.iter(_W + "ins") for t in i.iter(_W + "t")}
        parca = []
        for el in p.iter():
            if el.tag == _W + "delText" or (el.tag == _W + "t" and id(el) not in eklenenler):
                parca.append(el.text or "")
        if "".join(parca).strip():
            cikti.append("".join(parca))
    return cikti


def _docx_baytlari(xml):
    """Belirlenimli paket: sabit zaman damgası, sabit sıra — aynı girdi aynı baytları verir."""
    tampon = io.BytesIO()
    with zipfile.ZipFile(tampon, "w", zipfile.ZIP_DEFLATED) as z:
        for ad, govde in (("[Content_Types].xml", _ICERIK_TURLERI), ("_rels/.rels", _ILISKILER),
                          ("word/document.xml", xml)):
            bilgi = zipfile.ZipInfo(ad, date_time=(1980, 1, 1, 0, 0, 0))
            bilgi.compress_type = zipfile.ZIP_DEFLATED
            bilgi.external_attr = 0o600 << 16
            z.writestr(bilgi, govde.encode("utf-8"))
    return tampon.getvalue()


def _atomik_yaz(yol, baytlar):
    gecici = "%s.tmp-%d" % (yol, os.getpid())
    try:
        with open(gecici, "wb") as f:
            f.write(baytlar)
            f.flush()
            os.fsync(f.fileno())
        os.replace(gecici, yol)
    except BaseException:
        try:
            os.remove(gecici)
        except OSError:
            pass
        raise


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="izli_degisiklik.py",
        description="REVİZE → WORD İZLİ DEĞİŞİKLİK — karşı taraf taslağı ile revize metnin farkını "
                    "izli değişiklikli yeni bir .docx'e yazar. Çıkış: 0 yazıldı ya da fark yok · "
                    "1 revizede iç not izi · 3 üretilemedi · 2 argüman hatası.")
    ap.add_argument("--eski", required=True, metavar="DOSYA", help="karşı taraf taslağı (.docx/.md/.txt/.udf)")
    ap.add_argument("--yeni", required=True, metavar="DOSYA", help="revize metin (.md/.txt/.docx/.udf)")
    ap.add_argument("--cikti", required=True, metavar="DOSYA", help="yazılacak izli değişiklikli .docx")
    ap.add_argument("--yazar", default="Vekil", metavar="AD",
                    help="izli değişikliklerde görünecek yazar adı (varsayılan: Vekil)")
    ap.add_argument("--tarih", metavar="ZAMAN",
                    help="izli değişiklik zamanı, YYYY-AA-GGTSS:DD:SSZ (varsayılan: şimdi, UTC)")
    a = ap.parse_args(argv)
    tarih = a.tarih or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    if not _TARIH_RE.match(tarih):
        ap.error("--tarih biçimi YYYY-AA-GGTSS:DD:SSZ olmalı")
    if not a.yazar.strip():
        ap.error("--yazar boş olamaz")
    try:
        if os.path.realpath(a.cikti) in {os.path.realpath(a.eski), os.path.realpath(a.yeni)}:
            raise UretilemezHatasi("çıktı yolu girdiyle AYNI — girdinin üzerine yazılmaz: %s" % a.cikti)
        eski, yeni = paragraflar(a.eski), paragraflar(a.yeni)
        if not eski or not yeni:
            raise UretilemezHatasi("girdi BOŞ: %s" % (a.eski if not eski else a.yeni))
        izler = ic_not_izleri(paragraflar(a.yeni, ham=True))
        if izler:
            print("✗ BELGE ÜRETİLMEDİ — revize metinde İÇ NOT / iç analiz izi var (paragraf %s). "
                  "Dış belgeye iç analiz yazılmaz (anayasa m.6): geri çekilme pozisyonu, gerekçe ve "
                  "kırmızı çizgi ayrı iç nottadır. İzi revize metinden çıkarıp yeniden koşun."
                  % ", ".join(map(str, izler)), file=sys.stderr)
            return 1
        if eski == yeni:
            print("FARK YOK — karşı taraf metni ile revize metin aynı; belge yazılmadı.",
                  file=sys.stderr)
            return 0
        xml, s = belge_xml(eski, yeni, a.yazar.strip(), tarih)
        if kabul_metni(xml) != yeni or ret_metni(xml) != eski:
            raise UretilemezHatasi("öz denetim başarısız: kabul / ret görünümü girdilerle "
                                   "örtüşmüyor — belge yazılmadı")
        _atomik_yaz(a.cikti, _docx_baytlari(xml))
        ozellik = _metin_modulu().docx_ozellikleri(a.eski)
    except Exception as e:   # çöken motor "iç not izi" (1) demesin: üretilemedi demektir
        print("✗ ÜRETİLEMEDİ — %s (çıkış 3)." % e, file=sys.stderr)
        return 3
    L = ["İZLİ DEĞİŞİKLİK YAZILDI → %s" % a.cikti,
         "  paragraf: %d değişti · %d eklendi · %d silindi · %d aynı kaldı (yazar: %s)"
         % (s["degisen"], s["eklenen"], s["silinen"], s["ayni"], a.yazar.strip()),
         "  Öz denetim: tümünü kabul et = revize metin; tümünü reddet = karşı taraf metni.",
         "  SINIR: çıktı YENİ bir belgedir — karşı tarafın belgesindeki biçim, tablo ve otomatik "
         "numaralandırma taşınmaz; karşılaştırma paragraf metni üzerindendir.",
         "  Göndermeden önce Word'de açıp her değişikliği okuyun; hangi değişikliğin kalacağına "
         "avukat karar verir."]
    kayiplar = [ad for anahtar, ad in (("dipnot", "DİPNOT"), ("sonnot", "SON NOT"),
                                       ("metin_kutusu", "METİN KUTUSU"),
                                       ("tasinmis_metin", "TAŞINMIŞ METİN")) if ozellik.get(anahtar)]
    if kayiplar:
        L.append("  ⚠ KARŞI TARAF BELGESİNDE %s VAR: dipnot ve son not metni karşılaştırmaya GİRMEDİ; "
                 "metin kutusu ayrı paragraf okundu; taşınmış metnin yalnız YENİ yeri okundu. Bu "
                 "kısımları Word'ün kendi \"Karşılaştır\" işleviyle doğrulayın." % " · ".join(kayiplar))
    if ozellik.get("otomatik_numara"):
        L.append("  ⚠ OTOMATİK NUMARALANDIRMA: karşı taraf belgesi Word'ün otomatik numaralarını "
                 "kullanıyor; numaralar metne yansımadı ve çıktıda görünmez. Madde numaralarını "
                 "revize metne elle yazın ya da karşılaştırmayı Word'ün kendi \"Karşılaştır\" "
                 "işleviyle doğrulayın.")
    print("\n".join(L), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
