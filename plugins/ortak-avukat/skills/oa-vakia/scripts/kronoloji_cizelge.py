#!/usr/bin/env python3
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
oa-vakia — kronoloji_cizelge.py  (2026-11-24, sürümsüz — KRONOLOJİ ÇİZELGESİ + İLİŞKİ CETVELİ)

NEDEN VAR: vakıa matrisi (`vakia_matris.py`) ve illiyet grafı (`grafik_denetim.py`) dosyanın
olgu yarısını zaten tutuyor; ama mahkemeye "ek" olarak sunulabilecek bir zaman çizelgesi ve
ilişki cetveli üretilmiyordu. Uzun bir olay örgüsünü hâkim on dakikada okuyamaz; tarih
sırasına dizilmiş, her satırı bir delile bağlı bir çizelge okur. Bu motor o çizelgeyi aynı
iki dosyadan HESAPLAR — olgu icat etmez, yeniden yazmaz.

Çizelge DIŞ ÇIKTIDIR; bu yüzden taraf vekilinin iki süzgecinden geçer:
  · DELİL BAĞI (anayasa m.4) — POZİTİF LİSTE: çizelgeye yalnız tek başına ispat eden araçla
    (vakıa matrisinin ISPAT_TAM kümesi: belgeli, ikrar, yemin, bilirkişi) ya da CAİZ tanıkla
    desteklenen ve dayanağı yazılı olay girer. Yalnız beyana, caizliği belirsiz tanığa ya da
    karineye dayanan, etiketi tanınmayan ya da dayanağı boş olan olay GİRMEZ. Şema, olgu bağı
    sağlam değilse yanlışı güzelleştirir. Dışarıda kalan olay iç raporda sayılır ve çıkış 1
    olur: ya delil bulunur ya olay çizelgeden vazgeçilir.
  · MÜVEKKİL LEHİ (anayasa m.6/a): varsayılan çizelgeye yalnız vakıa dosyasında TANIMLI bir
    iddiamızı destekleyen olay girer. Desteklemeyen olay ancak avukat kararıyla
    (`--tum-olaylar`) eklenir.
  · İÇ NOT DIŞARI ÇIKMAZ (anayasa m.6): olgu ya da dayanak alanında iç analiz izi ("iç not",
    "avukata not" …) taşıyan olay çizelgeye girmez.
  · İLİŞKİ CETVELİ VARSAYILAN OLARAK İÇ ANALİZDİR: bir kenarın müvekkil lehine mi aleyhine mi
    olduğunu motor bilemez. Cetvel iç rapora yazılır; dış çıktıya ancak avukat kararıyla
    (`--iliski-dis-cikti`) alınır. O zaman da dayanağı `delil` düğümü olmayan kenar ve
    illiyeti kesen savunma (`kesme_flag`) taşıyan kenar alınmaz.
Motor sıralar ve süzer. Olgunun doğruluğuna, delilin caizliğine ya da ispatın yeterliliğine
hüküm vermez (onu `vakia_matris.py` ve avukat değerlendirir).

Girdi:  --vakia vakia.json  (vakia_matris şeması: iddialar[], olaylar[] — tarih YYYY-AA-GG)
        --graf  graf.json   (isteğe bağlı; grafik_denetim şeması: dugumler[], kenarlar[])
Çıktı:  Markdown çizelge (stdout ya da --cikti; UDF hattı Markdown tabloyu işler) ve isteğe
        bağlı --svg zaman çizelgesi. İç rapor stderr'e gider; dış metne karışmaz.

Kullanım:
    python kronoloji_cizelge.py --vakia _oa/cikti/vakia.json [--graf _oa/cikti/01-graf.json]
        [--cikti ek-kronoloji.md] [--svg ek-kronoloji.svg] [--tum-olaylar]
        [--iliski-dis-cikti] [--kategori iliski|illiyet|hepsi] [--json]

Çıkış: 0 çizelge kuruldu, bulgu yok · 1 delil bağı zayıf / tarihi okunamayan / iç not izi
taşıyan olay ya da dayanaksız kenar dışarıda kaldı (ya da çizelgeye girecek olay yok) ·
2 argüman hatası · 3 kurulamadı (girdi okunamadı, olay listesi boş, çıktı yolu girdiyle aynı
ya da korunan bir yolda, çıktı yazılamadı).
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import argparse
import importlib.util
import json
import os
import re
import sys
import textwrap
from datetime import date
from xml.sax.saxutils import escape

ARAC = "kronoloji_cizelge"
SURUM = 1   # --json şeması; alanların anlamı ya da biçimi değişirse artırılır
KATEGORILER = ("iliski", "illiyet", "hepsi")
_SVG_SATIR_GENISLIGI = 76   # karakter; uzun olgu satırlara bölünür


_TR_KUCUK = {ord("İ"): "i", ord("I"): "ı"}
# İç not süzgeci `oa-sozlesme/scripts/izli_degisiklik.py` ile AYNIDIR (iki kopya; ikiz kilit:
# tests/test_karsi_gorus_motorlar.py). Metin Türkçe küçük harfe ve ASCII'ye katlanır, Markdown
# imleri atılır, iz metnin HER yerinde aranır.
_ASCII_KAT = str.maketrans("çğıöşüâîû", "cgiosuaiu")
_MD_IM_RE = re.compile(r"[*_`#>~\[\]()]+")
_IC_NOT_RE = re.compile(r"\bic\s+not(?:u|lar|lari)?\b|\bic\s+analiz|\bavukata\s+not|\bdahili\s+not|"
                        r"\bgeri\s+cekilme\s+pozisyon|\bfall[\s-]?back\b|\bred[\s-]?line\b|"
                        r"\bkirmizi\s+cizgi|\bmuzakere\s+notu|\balt\s+sinirimiz\b|"
                        r"\bkarsi\s+tarafa\s+soyleme")
# Çıktı bu `_oa` alt dizinlerine YAZILMAZ: kaynak dökümü, alım metni, defter ve harita korunur.
_KORUNAN_OA = ("teyit", "metin", "defter", "gizlilik", "devir", "oturum", "arsiv-yerel")


class GirdiHatasi(Exception):
    """Girdi okunamadı ya da şeması tanınmadı — çizelge KURULAMAZ (çıkış 3)."""


def _ic_not_izi(metin):
    katli = str(metin or "").translate(_TR_KUCUK).lower().translate(_ASCII_KAT)
    return "<!--" in katli or bool(_IC_NOT_RE.search(" ".join(_MD_IM_RE.sub(" ", katli).split())))


def _korunan_yol(yol):
    """Yol, `_oa` altındaki korunan bir dizinde mi (kaynak dökümü, alım metni, defter …)?"""
    parcalar = [x.lower() for x in re.split(r"[\\/]+", os.path.realpath(yol)) if x]
    return any(a == "_oa" and b.startswith(_KORUNAN_OA) for a, b in zip(parcalar, parcalar[1:]))


_ISPAT_TAM = None


def _ispat_tam():
    """Tek başına ispat eden araçlar — `vakia_matris.ISPAT_TAM`dan, süreç içinde okunur. İki
    motor aynı kümeyi kullansın: matrisin "belgeli" saymadığı olay eke de girmesin. Küme
    okunamazsa çizelge KURULMAZ (tahmini bir listeyle dış çıktı üretilmez)."""
    global _ISPAT_TAM
    if _ISPAT_TAM is None:
        yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "vakia_matris.py")
        try:
            spec = importlib.util.spec_from_file_location("_oa_kronoloji_vakia_matris", yol)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            _ISPAT_TAM = frozenset(mod.ISPAT_TAM)
        except Exception as e:
            raise GirdiHatasi("ispat kümesi okunamadı (vakia_matris.py: %s)" % e) from e
    return _ISPAT_TAM


def _json_oku(yol, ad):
    try:
        with open(yol, encoding="utf-8-sig") as f:
            veri = json.load(f)
    except (OSError, ValueError) as e:
        raise GirdiHatasi("%s okunamadı (%s: %s): %s" % (ad, type(e).__name__, e, yol)) from e
    if not isinstance(veri, dict):
        raise GirdiHatasi("%s üst düzeyi sözlük değil: %s" % (ad, yol))
    return veri


def _tarih(deger):
    """Vakıa şemasının tarih biçimi (YYYY-AA-GG) → date; başka her şey None. Tahminle
    tamamlama YOK: 'yakında', '2099-03' ya da gün/ay sırası belirsiz yazım tarihsizdir."""
    try:
        return date.fromisoformat(str(deger).strip())
    except (TypeError, ValueError):
        return None


def _duz(deger):
    return " ".join(str(deger or "").split())


def _hucre(deger):
    """Markdown tablo hücresi: satır kırığı boşluğa iner, sütun ayracı kaçışlanır."""
    return _duz(deger).replace("|", "\\|")


def kronoloji(vakia, tum_olaylar=False):
    """Olayları sınıflar → {"satirlar": [...], "delilsiz": [...], "zayif": [...], "ic_not": [...],
    "tarihsiz": [...], "desteklemeyen": [...], "olay": n}. Satır: {"id", "tarih", "olgu", "belge"}."""
    olaylar = vakia.get("olaylar")
    if not isinstance(olaylar, list):
        raise GirdiHatasi('vakıa dosyasında "olaylar" listesi yok')
    if not olaylar:
        raise GirdiHatasi("vakıa dosyasında olay yok — çizelge kurulamaz")
    tam = _ispat_tam()
    iddialar = vakia.get("iddialar")
    iddia_idleri = {_duz(i.get("id")) for i in (iddialar if isinstance(iddialar, list) else [])
                    if isinstance(i, dict) and _duz(i.get("id"))}
    s = {"satirlar": [], "delilsiz": [], "zayif": [], "ic_not": [], "tarihsiz": [],
         "desteklemeyen": [], "olay": len(olaylar)}
    for sira, o in enumerate(olaylar, 1):
        if not isinstance(o, dict):
            s["tarihsiz"].append({"id": "#%d" % sira, "olgu": "(kayıt biçimi bozuk)"})
            continue
        kimlik = _duz(o.get("id")) or "#%d" % sira
        olgu, belge = _duz(o.get("olgu")), _duz(o.get("belge"))
        destek = o.get("destekler")
        # Destek yalnız vakıa dosyasında TANIMLI bir iddiaya yapılmışsa sayılır.
        destekliyor = isinstance(destek, list) and any(_duz(d) in iddia_idleri for d in destek)
        kalem = {"id": kimlik, "olgu": olgu}
        if not destekliyor and not tum_olaylar:
            s["desteklemeyen"].append(kalem)
            continue
        gun = _tarih(o.get("tarih"))
        ispat = _duz(o.get("ispat_durumu")).translate(_TR_KUCUK).lower()
        caiz = _duz(o.get("caizlik")).translate(_TR_KUCUK).lower() == "caiz"
        if _ic_not_izi(olgu) or _ic_not_izi(belge):
            s["ic_not"].append({"id": kimlik, "olgu": "(iç not izi — metin burada gösterilmez)"})
        elif gun is None:
            s["tarihsiz"].append(kalem)
        elif not belge or ispat == "ispatsiz":
            s["delilsiz"].append(kalem)
        elif not (ispat in tam or (ispat == "tanik" and caiz)):
            s["zayif"].append({"id": kimlik, "olgu": "%s [ispat: %s]" % (olgu, ispat or "etiket yok")})
        else:
            s["satirlar"].append({"id": kimlik, "tarih": gun, "olgu": olgu, "belge": belge,
                                  "sira": sira})
    s["satirlar"].sort(key=lambda x: (x["tarih"], x["sira"]))
    return s


def iliski_cetveli(graf, kategori="iliski"):
    """Kenarları sınıflar → {"satirlar": [...], "dayanaksiz": [...], "kesmeli": [...],
    "kenar": n}. Satır: {"kimden", "iliski", "kime", "dayanak"}."""
    dugumler, kenarlar = graf.get("dugumler"), graf.get("kenarlar")
    if not isinstance(dugumler, list) or not isinstance(kenarlar, list):
        raise GirdiHatasi('graf dosyasında "dugumler" / "kenarlar" listesi yok')
    ad, delil = {}, set()
    for d in dugumler:
        if isinstance(d, dict) and _duz(d.get("id")):
            ad[_duz(d["id"])] = _duz(d.get("ad")) or _duz(d["id"])
            if _duz(d.get("tip")).lower() == "delil":
                delil.add(_duz(d["id"]))
    s = {"satirlar": [], "dayanaksiz": [], "kesmeli": [], "kenar": 0}
    for k in kenarlar:
        if not isinstance(k, dict):
            continue
        kat = _duz(k.get("kategori")).lower() or "iliski"
        if kategori != "hepsi" and kat != kategori:
            continue
        s["kenar"] += 1
        kaynak, hedef, tur = _duz(k.get("kaynak")), _duz(k.get("hedef")), _duz(k.get("tur"))
        etiket = "%s → %s (%s)" % (ad.get(kaynak, kaynak), ad.get(hedef, hedef), tur or "tür yok")
        if _duz(k.get("kesme_flag")):
            s["kesmeli"].append(etiket)
            continue
        deliller = k.get("dayanak_delil")
        # Dayanak yalnız `delil` düğümü olabilir: bir kişiyi ya da olayı "dayanak" göstermek
        # delil bağı değildir.
        dayanak = [ad[_duz(d)] for d in (deliller if isinstance(deliller, list) else [])
                   if _duz(d) in delil]
        if not dayanak or _ic_not_izi(tur) or any(_ic_not_izi(x) for x in dayanak):
            s["dayanaksiz"].append(etiket)
            continue
        s["satirlar"].append({"kimden": ad.get(kaynak, kaynak), "iliski": tur,
                              "kime": ad.get(hedef, hedef), "dayanak": "; ".join(dayanak)})
    return s


def _gun(g):
    return "%02d.%02d.%04d" % (g.day, g.month, g.year)


def markdown(kr, il=None):
    """Dış metin: yalnız süzgeçten geçen satırlar. Boş bölüm BASILMAZ."""
    L = []
    if kr["satirlar"]:
        L += ["## KRONOLOJİ ÇİZELGESİ", "", "| Sıra | Tarih | Olay | Dayanak |", "|---|---|---|---|"]
        L += ["| %d | %s | %s | %s |" % (n, _gun(x["tarih"]), _hucre(x["olgu"]), _hucre(x["belge"]))
              for n, x in enumerate(kr["satirlar"], 1)]
    if il and il["satirlar"]:
        if L:
            L.append("")
        L += ["## İLİŞKİ CETVELİ", "", "| Kimden | İlişki | Kime | Dayanak |", "|---|---|---|---|"]
        L += ["| %s | %s | %s | %s |" % (_hucre(x["kimden"]), _hucre(x["iliski"]),
                                        _hucre(x["kime"]), _hucre(x["dayanak"]))
              for x in il["satirlar"]]
    return "\n".join(L) + ("\n" if L else "")


def svg(kr):
    """Dikey zaman çizelgesi (kendi kendine yeten SVG; betik, dış kaynak ve gömülü yazı tipi
    yok). Metin XML kaçışından geçer."""
    bloklar, y = [], 70
    for x in kr["satirlar"]:
        satirlar = textwrap.wrap(x["olgu"], _SVG_SATIR_GENISLIGI) or [""]
        bloklar.append((y, x, satirlar))
        y += 22 * len(satirlar) + 34
    yukseklik = y + 10
    P = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="%d" viewBox="0 0 900 %d" '
         'role="img" aria-label="Kronoloji çizelgesi" font-family="Times New Roman, serif">'
         % (yukseklik, yukseklik),
         '<rect width="900" height="%d" fill="#ffffff"/>' % yukseklik,
         '<text x="450" y="34" text-anchor="middle" font-size="18" font-weight="bold">'
         'KRONOLOJİ ÇİZELGESİ</text>',
         '<line x1="150" y1="52" x2="150" y2="%d" stroke="#333333" stroke-width="2"/>'
         % (yukseklik - 14)]
    for y0, x, satirlar in bloklar:
        P.append('<circle cx="150" cy="%d" r="5" fill="#333333"/>' % (y0 - 5))
        P.append('<text x="136" y="%d" text-anchor="end" font-size="14" font-weight="bold">%s</text>'
                 % (y0, _gun(x["tarih"])))
        for i, s in enumerate(satirlar):
            P.append('<text x="168" y="%d" font-size="14">%s</text>' % (y0 + 22 * i, escape(s)))
        P.append('<text x="168" y="%d" font-size="12" font-style="italic" fill="#444444">'
                 'Dayanak: %s</text>' % (y0 + 22 * len(satirlar), escape(x["belge"])))
    P.append("</svg>")
    return "\n".join(P) + "\n"


def _atomik_yaz(yol, metin):
    """Geçici dosya + os.replace: yazım yarıda kesilirse yarım bir ek kalmaz."""
    gecici = "%s.tmp-%d" % (yol, os.getpid())
    try:
        with open(gecici, "w", encoding="utf-8", newline="\n") as f:
            f.write(metin)
            f.flush()
            os.fsync(f.fileno())
        os.replace(gecici, yol)
    except BaseException:
        try:
            os.remove(gecici)
        except OSError:
            pass
        raise


def _sayimlar(kr, il):
    return {"olay": kr["olay"], "cizelgede": len(kr["satirlar"]), "delilsiz": len(kr["delilsiz"]),
            "zayif_ispat": len(kr["zayif"]), "ic_not": len(kr["ic_not"]),
            "tarihsiz": len(kr["tarihsiz"]), "desteklemeyen": len(kr["desteklemeyen"]),
            "kenar": il["kenar"] if il else 0, "cetvelde": len(il["satirlar"]) if il else 0,
            "dayanaksiz_kenar": len(il["dayanaksiz"]) if il else 0,
            "kesmeli_kenar": len(il["kesmeli"]) if il else 0}


def _ic_rapor(kr, il, tum_olaylar, iliski_dis=False, bayat=None):
    """Avukata özel iç rapor (stderr): dışarıda kalanlar ADLARIYLA. Dış metne yazılmaz."""
    s = _sayimlar(kr, il)
    L = ["KRONOLOJİ ÇİZELGESİ — iç rapor (dış metne yazılmaz): %d olaydan %d'i çizelgede."
         % (s["olay"], s["cizelgede"])]

    def liste(baslik, kalemler, goster=lambda k: "%s — %s" % (k["id"], k["olgu"])):
        if kalemler:
            L.append("%s (%d):" % (baslik, len(kalemler)))
            L.extend("  [!] %s" % goster(k) for k in kalemler)

    liste("DELİL BAĞI YOK — çizelgeye alınmadı; ya delil bulunur ya olaydan vazgeçilir", kr["delilsiz"])
    liste("İSPAT ARACI TEK BAŞINA YETMEZ — çizelgeye alınmadı (yalnız beyan, caizliği belirsiz "
          "tanık, karine ya da tanınmayan etiket)", kr["zayif"])
    liste("İÇ NOT İZİ — çizelgeye alınmadı; olgu / dayanak alanından iç analizi çıkarın", kr["ic_not"])
    liste("TARİHİ OKUNAMADI — çizelgeye alınmadı (beklenen biçim YYYY-AA-GG)", kr["tarihsiz"])
    if kr["desteklemeyen"] and not tum_olaylar:
        liste("HİÇBİR İDDİAYI DESTEKLEMİYOR — dış çizelgeye alınmadı (anayasa m.6); avukat "
              "kararıyla --tum-olaylar", kr["desteklemeyen"])
    if il:
        if iliski_dis:
            L.append("İLİŞKİ CETVELİ (dış çıktıya alındı — avukat kararı): %d kenardan %d'i cetvelde."
                     % (s["kenar"], s["cetvelde"]))
        else:
            L.append("İLİŞKİ CETVELİ — İÇ ANALİZ (dış metne YAZILMADI; kenarın lehe mi aleyhe mi "
                     "olduğunu motor bilemez. Dış çıktıya almak avukat kararıdır: --iliski-dis-cikti):")
            L.extend("  · %s → %s (%s) — dayanak: %s" % (x["kimden"], x["kime"], x["iliski"], x["dayanak"])
                     for x in il["satirlar"])
        liste("DAYANAK DELİLİ YOK — cetvele alınmadı", il["dayanaksiz"], goster=str)
        liste("KESME SAVUNMASI taşıyan kenar — cetvele alınmadı; karar avukatın", il["kesmeli"],
              goster=str)
    if not kr["satirlar"]:
        L.append("ÇİZELGEYE GİRECEK OLAY YOK — ek üretilmedi.")
    if bayat:
        L.append("⚠ BAYAT ÇIKTI: %s daha önceki bir koşudan kalmış ve bu koşuda YAZILMADI; içeriği "
                 "güncel sonucu göstermez." % bayat)
    L.append("Çizelge dış çıktıdır: ek olarak sunulmadan önce avukat okur. Motor sıralar ve süzer; "
             "olgunun doğruluğuna ve ispatın yeterliliğine hüküm vermez.")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="kronoloji_cizelge.py",
        description="KRONOLOJİ ÇİZELGESİ + İLİŞKİ CETVELİ — vakıa matrisi ve illiyet grafından, "
                    "her satırı delile bağlı dış çıktı çizelgesi kurar (hüküm vermez). Çıkış: "
                    "0 kuruldu · 1 dışarıda kalan var · 3 kurulamadı · 2 argüman hatası.")
    ap.add_argument("--vakia", required=True, metavar="DOSYA", help="vakıa matrisi JSON'u")
    ap.add_argument("--graf", metavar="DOSYA", help="illiyet/ilişki grafı JSON'u (isteğe bağlı)")
    ap.add_argument("--cikti", metavar="DOSYA", help="Markdown çizelgeyi bu dosyaya yaz (yoksa stdout)")
    ap.add_argument("--svg", metavar="DOSYA", help="zaman çizelgesini SVG olarak da yaz")
    ap.add_argument("--tum-olaylar", action="store_true",
                    help="hiçbir iddiayı desteklemeyen olayları da al (AVUKAT KARARI — dış çıktı "
                         "müvekkil lehine kurulur)")
    ap.add_argument("--iliski-dis-cikti", action="store_true",
                    help="ilişki cetvelini dış çıktıya al (AVUKAT KARARI — varsayılan: iç rapor)")
    ap.add_argument("--kategori", choices=KATEGORILER, default="iliski",
                    help="ilişki cetveline girecek kenar kategorisi (varsayılan: iliski)")
    ap.add_argument("--json", action="store_true", help="sonucu makine okur JSON olarak bas")
    a = ap.parse_args(argv)

    girdiler = {os.path.realpath(p) for p in (a.vakia, a.graf) if p}
    try:
        for yol in (a.cikti, a.svg):
            if yol and os.path.realpath(yol) in girdiler:
                raise GirdiHatasi("çıktı yolu girdiyle AYNI — girdinin üzerine yazılmaz: %s" % yol)
            if yol and _korunan_yol(yol):
                raise GirdiHatasi("çıktı yolu korunan bir dizinde (kaynak dökümü, alım metni, defter "
                                  "…) — oraya yazılmaz: %s" % yol)
        kr = kronoloji(_json_oku(a.vakia, "vakıa dosyası"), a.tum_olaylar)
        il = iliski_cetveli(_json_oku(a.graf, "graf dosyası"), a.kategori) if a.graf else None
    except GirdiHatasi as e:
        print("✗ ÇİZELGE KURULAMADI — %s" % e, file=sys.stderr)
        return 3

    dis_il = il if a.iliski_dis_cikti else None
    metin = markdown(kr, dis_il)
    bulgu = bool(kr["delilsiz"] or kr["zayif"] or kr["ic_not"] or kr["tarihsiz"]
                 or (dis_il and dis_il["dayanaksiz"]) or not kr["satirlar"])
    bayat = None
    try:
        if a.cikti and metin:
            _atomik_yaz(a.cikti, metin)
        elif a.cikti and os.path.exists(a.cikti):
            bayat = a.cikti
        if a.svg and kr["satirlar"]:
            _atomik_yaz(a.svg, svg(kr))
    except OSError as e:
        print("✗ ÇİZELGE KURULAMADI — çıktı yazılamadı (%s: %s)" % (type(e).__name__, e),
              file=sys.stderr)
        return 3
    if a.json:
        print(json.dumps({
            "arac": ARAC, "surum": SURUM, "sayimlar": _sayimlar(kr, il),
            "cizelge": [{"id": x["id"], "tarih": x["tarih"].isoformat(), "olgu": x["olgu"],
                         "belge": x["belge"]} for x in kr["satirlar"]],
            "delilsiz": [k["id"] for k in kr["delilsiz"]],
            "zayif_ispat": [k["id"] for k in kr["zayif"]],
            "ic_not": [k["id"] for k in kr["ic_not"]],
            "tarihsiz": [k["id"] for k in kr["tarihsiz"]],
            "desteklemeyen": [k["id"] for k in kr["desteklemeyen"]],
            "iliski_cetveli": dis_il["satirlar"] if dis_il else [],
            "iliski_ic_analiz": il["satirlar"] if (il and not dis_il) else [],
            "cikis_kodu": 1 if bulgu else 0}, ensure_ascii=False, indent=2))
    elif not a.cikti:
        sys.stdout.write(metin)
    print(_ic_rapor(kr, il, a.tum_olaylar, a.iliski_dis_cikti, bayat), file=sys.stderr)
    return 1 if bulgu else 0


if __name__ == "__main__":
    sys.exit(main())
