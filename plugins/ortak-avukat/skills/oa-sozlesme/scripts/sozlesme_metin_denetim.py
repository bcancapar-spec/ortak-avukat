#!/usr/bin/env python3
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
oa-sozlesme — sozlesme_metin_denetim.py  (2026-11-24, sürümsüz — TANIMLI TERİM + İÇ ATIF)

NEDEN VAR: `sozlesme_denetim.py` kloz kapsamını modelin doldurduğu cetvelden denetler;
sözleşmenin METNİNİ görmez. Revizeden revizeye en sık bozulan iki şey ise metnin kendisindedir:
  (1) TANIMLI TERİM: aynı terim iki kez tanımlanır, tanımlanıp hiç kullanılmaz, küçük harfle
      "sıradan sözcük" gibi kullanılır ya da tırnak içinde kullanılıp hiç tanımlanmaz.
      Uyuşmazlık çıktığında yorum kavgası buradan doğar.
  (2) İÇ ATIF: madde eklenip çıkarıldıkça "5.2. madde" ya da "Ek-3" atfı boşa düşer; cezai
      şartın ya da fesih hakkının bağlandığı madde artık yoktur.
Türk sözleşme yazımının kalıpları tanınır: `(bundan böyle "X" olarak anılacaktır)`, `("X")`,
`ayrı ayrı "Taraf", birlikte "Taraflar" olarak anılacaktır`, Tanımlar maddesindeki `"X": …`
satırı, `Madde N` başlığı, `N.N` alt fıkra, `Ek-N`. Mevzuat atfı ("6098 sayılı Kanun'un 120.
maddesi", "TBK m. 117") iç atıf SAYILMAZ; onu norm teyidi ayrıca denetler.

Taraf vekili için iki kullanım: kendi taslağımız bu denetimden bulgusuz çıkar; karşı taraf
taslağındaki bulgu müzakere malzemesidir — nasıl kullanılacağına avukat karar verir. Motor
hüküm vermez, metni değiştirmez, dosya yazmaz.

Girdi: .md / .txt; .docx (izli değişiklikte SİLİNMİŞ ve TAŞINMIŞ metnin eski yeri okunmaz,
       EKLENEN metin okunur); .udf (content.xml gövdesi).
Word'ün OTOMATİK NUMARALANDIRDIĞI taslakta madde numaraları metinde yoktur: madde atıfları
doğrulanamaz; motor bunu söyler ve madde bulgularını uyarıya indirir (yanlış bulgu üretmez).

Kullanım:
    python sozlesme_metin_denetim.py --girdi taslak.docx [--json]

BULGU (çıkış 1): çift tanım · olmayan maddeye / eke atıf · mükerrer madde numarası.
UYARI (çıkış 0): kullanılmayan tanım · küçük harfli kullanım · tanımsız tırnaklı terim ·
                 atlanan madde numarası.
Çıkış: 0 bulgu yok · 1 bulgu · 2 argüman hatası · 3 denetlenemedi (girdi okunamadı, boş ya da
madde / tanım yapısı bulunamadı).
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import argparse
import json
import os
import re
import sys
import zipfile
import xml.etree.ElementTree as ET

ARAC = "sozlesme_metin_denetim"
SURUM = 1   # --json şeması; alanların anlamı ya da biçimi değişirse artırılır
_AZAMI_GOVDE = 64 * 1024 * 1024   # açılmış XML gövdesi — zip bombasına karşı
_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"

_H = "A-Za-zÇĞİÖŞÜçğıöşü0-9"                    # sözcük harfleri (Türkçe)
_AC, _KAPA = '"“«', '"”»'    # açan / kapayan tırnaklar
_TIRNAKLI_RE = re.compile("[%s]([^%s%s\n]{2,60})[%s]" % (_AC, _AC, _KAPA, _KAPA))
_PARANTEZ_RE = re.compile(r"\(([^()\n]{2,200})\)")
_TANIM_SOZU_RE = re.compile(r"olarak\s+an[ıi]l|bundan\s+(?:böyle|sonra)|aşağıda|kısaca|ifade\s+eder|"
                            r"anlamına\s+gelir|demektir")
_ANILIR_RE = re.compile(r"olarak\s+an[ıi]l")
_ANILIR_GERI = 140      # «olarak anıl…» sözünden geriye bakılan pencere (aynı cümle içinde)
_IC_ATIF_IZI_RE = re.compile(r"işbu|[Ss]özleşme|yukarıdaki|aşağıdaki")
_TANIM_SATIRI_RE = re.compile(r"^\s*(?:\(?[a-zçğıöşü0-9]{1,3}[.)]\s*|[-•*]\s*)?[%s]([^%s%s\n]{2,60})[%s]"
                              r"\s*(?:[:;]|[–—-]\s)" % (_AC, _AC, _KAPA, _KAPA))
_BASLIK_RE = re.compile(r"^\s*(?:#+\s*)?(?:MADDE|Madde)\s+(\d{1,3})(?!\.\d)(?!['’])"
                        r"\s*(?:$|[–—:.\-]|\s+[A-ZÇĞİÖŞÜ])")
_ALT_RE = re.compile(r"^\s*(\d{1,3}(?:\.\d{1,3}){1,3})\.?(?:\s+(?![Mm]adde)|$)")
_ATIF_ON_RE = re.compile(r"(?<![%s.])(?:[Mm]adde|MADDE|m\.)\s*(\d{1,3}(?:[./]\d{1,3}){0,3})" % _H)
_ATIF_SON_RE = re.compile(r"(?<![%s./])(\d{1,3}(?:\.\d{1,3}){0,3})\.?\s*madde[a-zçğıöşü]*" % _H)
_EK_TANIM_RE = re.compile(r"^\s*(?:#+\s*)?(?:EK|Ek)\s*[-–]?\s*(\d{1,2})\s*(?:[:.–—-]|$)")
_EK_ATIF_RE = re.compile(r"(?<![%s])(?:EK|Ek)\s*[-–]?\s*(\d{1,2})(?!\d)" % _H)
# İç atfı mevzuat atfından ayıran izler: numaradan ÖNCEKİ kısa pencerede aranır.
_MEVZUAT_RE = re.compile(r"sayılı|[Kk]anun|Yönetmeli|Tüzü|Tebliğ|Anayasa|"
                         r"\b(?:TBK|TMK|TTK|HMK|İİK|KVKK|TCK|CMK|VUK|İYUK|FSEK|SMK|TKHK|AY)\b")
_MEVZUAT_PENCERE = 50
_BAGLAC = {"ve", "ile", "veya", "ya", "da", "de"}
_TR_KUCUK = {ord("İ"): "i", ord("I"): "ı"}


class GirdiHatasi(Exception):
    """Girdi okunamadı — denetim YAPILAMADI (çıkış 3)."""


def _kucuk(s):
    return s.translate(_TR_KUCUK).lower()   # str.lower() tek başına I→i yapar (Türkçede yanlış)


def _zip_govde(yol, ad):
    try:
        with zipfile.ZipFile(yol) as z:
            if z.getinfo(ad).file_size > _AZAMI_GOVDE:
                raise GirdiHatasi("%s gövdesi çok büyük: %s" % (ad, yol))
            ham = z.read(ad)
    except GirdiHatasi:
        raise
    except Exception as e:   # bozuk sıkıştırma akışı, şifreli üye, eksik parça: hepsi "okunamadı"
        raise GirdiHatasi("%s açılamadı (%s: %s)" % (yol, type(e).__name__, e)) from e
    # Belge tipi / varlık reddi bayt düzeyindedir; UTF-16 gövde onu aşardı — UTF-8 dışı okunmaz.
    if ham[:2] in (b"\xff\xfe", b"\xfe\xff") or b"\x00" in ham[:256]:
        raise GirdiHatasi("%s gövdesi UTF-8 değil — okunmadı" % yol)
    if b"<!DOCTYPE" in ham or b"<!ENTITY" in ham:
        raise GirdiHatasi("%s içinde belge tipi / varlık bildirimi var — okunmadı" % yol)
    return ham


def docx_ozellikleri(yol):
    """Karşılaştırmayı ve denetimi etkileyen Word özellikleri → {ad: sayı}. .docx değilse boş.
    NEDEN VAR: metin okuması paragraf metniyle sınırlıdır; dipnot, metin kutusu ve otomatik
    numara metne yansımaz. Sessiz kayıp yerine ADIYLA uyarı verilsin diye sayılır."""
    if os.path.splitext(str(yol))[1].lower() != ".docx":
        return {}
    ham = _zip_govde(yol, "word/document.xml")
    adlar = (("otomatik_numara", b"<w:numPr"), ("dipnot", b"<w:footnoteReference"),
             ("sonnot", b"<w:endnoteReference"), ("metin_kutusu", b"<w:txbxContent"),
             ("tasinmis_metin", b"<w:moveFrom "))
    return {ad: ham.count(iz) for ad, iz in adlar if ham.count(iz)}


def metin_oku(yol):
    """Girdiyi satır listesine çevirir. .docx'te her paragraf bir satırdır; izli değişiklikte
    silinmiş metin (w:delText) sözleşmenin parçası sayılmaz, eklenen metin sayılır."""
    uzanti = os.path.splitext(yol)[1].lower()
    if uzanti == ".docx":
        try:
            kok = ET.fromstring(_zip_govde(yol, "word/document.xml"))
        except ET.ParseError as e:
            raise GirdiHatasi("%s XML'i ayrıştırılamadı (%s)" % (yol, e)) from e
        satirlar = []
        for p in kok.iter(_W + "p"):
            # Taşınmış metnin ESKİ yeri (w:moveFrom) silinmiş sayılır; iç içe paragraf (metin
            # kutusu) kendi sırasında ayrıca okunur — iki kez sayılmasın. Özyineleme yok.
            haric = {id(x) for ad in ("moveFrom", "txbxContent")
                     for kap in p.iter(_W + ad) for x in kap.iter()}
            parca = []
            for el in p.iter():
                if id(el) in haric:
                    continue
                if el.tag == _W + "t":
                    parca.append(el.text or "")
                elif el.tag in (_W + "tab", _W + "br", _W + "cr"):
                    parca.append(" ")
                elif el.tag == _W + "noBreakHyphen":
                    parca.append("-")
            satirlar.append("".join(parca))
        return satirlar
    if uzanti == ".udf":
        ham = _zip_govde(yol, "content.xml").decode("utf-8", "replace")
        m = re.search(r"<content><!\[CDATA\[(.*?)\]\]></content>", ham, re.S)
        if not m:
            raise GirdiHatasi("%s içinde metin gövdesi bulunamadı" % yol)
        return m.group(1).split("\n")
    try:
        with open(yol, encoding="utf-8-sig") as f:
            return f.read().split("\n")
    except (OSError, UnicodeDecodeError) as e:
        raise GirdiHatasi("%s okunamadı (%s: %s)" % (yol, type(e).__name__, e)) from e


def _terim_gibi(s):
    """Tırnak içindeki söz bir TERİM gibi mi yazılmış: en çok beş sözcük, bağlaçlar dışında her
    sözcük büyük harfle başlıyor. Alıntı cümlesini terim sanmamak içindir."""
    sozcukler = s.split()
    if not 1 <= len(sozcukler) <= 5:
        return False
    return all(w in _BAGLAC or w[0].isupper() for w in sozcukler) and sozcukler[0][0].isupper()


def _tanimlari_bul(satirlar):
    """→ {terim: [(satır no, başlangıç, bitiş), …]} — bitiş/başlangıç tırnak içi sözün yeridir."""
    tanimlar = {}

    def ekle(terim, no, bas, son):
        terim = " ".join(terim.split())
        if _terim_gibi(terim):
            tanimlar.setdefault(terim, [])
            if all(k[0] != no or k[1] != bas for k in tanimlar[terim]):
                tanimlar[terim].append((no, bas, son))

    for no, satir in enumerate(satirlar, 1):
        m = _TANIM_SATIRI_RE.match(satir)
        if m:
            ekle(m.group(1), no, m.start(1), m.end(1))
        for p in _PARANTEZ_RE.finditer(satir):
            ic = p.group(1)
            tirnaklilar = list(_TIRNAKLI_RE.finditer(ic))
            if not tirnaklilar:
                continue
            kalan = _TIRNAKLI_RE.sub("", ic).strip(" ,;.")
            if not kalan or _TANIM_SOZU_RE.search(_kucuk(kalan)):
                for t in tirnaklilar:
                    ekle(t.group(1), no, p.start(1) + t.start(1), p.start(1) + t.end(1))
        # Parantezsiz kalıp: «ayrı ayrı "Taraf", birlikte "Taraflar" olarak anılacaktır». Yalnız
        # o söze BAĞLI (aynı cümlede, hemen önceki) tırnaklar tanımdır; satırdaki başka terime
        # yapılan gönderme tanım sayılmaz (yanlış ÇİFT TANIM üretirdi).
        for a in _ANILIR_RE.finditer(_kucuk(satir)):
            bas = max(0, a.start() - _ANILIR_GERI)
            cumle = satir.rfind(". ", bas, a.start())
            bas = cumle + 2 if cumle != -1 else bas
            for t in _TIRNAKLI_RE.finditer(satir, bas, a.start()):
                ekle(t.group(1), no, t.start(1), t.end(1))
    return tanimlar


def _kullanim_deseni(terim, kucuk=False):
    """Terimin kullanımı: kendisi + (kesmeli ek | kısa çekim eki). Küçük harfli aramada yalnız
    kesmeli ek kabul edilir — "taraf" ararken "tarafından" sözcüğünü terim sanmamak için."""
    govde = re.escape(_kucuk(terim) if kucuk else terim)
    ek = "(?:['’][a-zçğıöşü]+)?" if kucuk else "(?:['’][a-zçğıöşü]+|[a-zçğıöşü]{0,6})?"
    return re.compile("(?<![%s])%s%s(?![%s])" % (_H, govde, ek, _H))


def denetle(satirlar, otomatik_numara=False):
    """→ sonuç sözlüğü (`--json` şeması). Hiçbir dosyaya YAZMAZ. `otomatik_numara`: Word
    taslağı madde numaralarını kendisi üretiyorsa numaralar metinde yoktur; madde atıfları
    doğrulanamaz ve madde bulguları uyarıya indirilir."""
    bulgular, uyarilar = [], []
    tanimlar = _tanimlari_bul(satirlar)
    tanim_yerleri = {(no, bas) for yerler in tanimlar.values() for (no, bas, _s) in yerler}

    # ── tanımlı terimler ──
    for terim, yerler in sorted(tanimlar.items()):
        if len({no for no, _b, _s in yerler}) > 1:
            bulgular.append({"tur": "cift-tanim", "satir": yerler[1][0], "deger": terim,
                             "aciklama": "ÇİFT TANIM: \"%s\" satır %s'de tanımlanmış"
                             % (terim, ", ".join(str(no) for no, _b, _s in yerler))})
        desen, kucuk_desen = _kullanim_deseni(terim), _kullanim_deseni(terim, kucuk=True)
        kullanim, kucukler = 0, []
        for no, satir in enumerate(satirlar, 1):
            for m in desen.finditer(satir):
                if (no, m.start()) not in tanim_yerleri:
                    kullanim += 1
            if _kucuk(terim) != terim and kucuk_desen.search(satir):
                kucukler.append(no)
        if not kullanim:
            uyarilar.append({"tur": "kullanilmayan-tanim", "satir": yerler[0][0], "deger": terim,
                             "aciklama": "KULLANILMAYAN TANIM: \"%s\" tanımlanmış ama metinde "
                                         "kullanılmamış" % terim})
        if kucukler:
            uyarilar.append({"tur": "kucuk-harf", "satir": kucukler[0], "deger": _kucuk(terim),
                             "aciklama": "KÜÇÜK HARFLİ KULLANIM: \"%s\" tanımlı terim; \"%s\" yazımı "
                                         "satır %s'de geçiyor (tanımlı anlamda mı, sıradan anlamda "
                                         "mı?)" % (terim, _kucuk(terim),
                                                   ", ".join(str(n) for n in kucukler[:5]))})
    gorulen = set()
    for no, satir in enumerate(satirlar, 1):
        for t in _TIRNAKLI_RE.finditer(satir):
            terim = " ".join(t.group(1).split())
            if _terim_gibi(terim) and terim not in tanimlar and terim not in gorulen:
                gorulen.add(terim)
                uyarilar.append({"tur": "tanimsiz-terim", "satir": no, "deger": terim,
                                 "aciklama": "TANIMSIZ TIRNAKLI TERİM: \"%s\" tırnak içinde "
                                             "kullanılmış ama tanımlanmamış" % terim})

    # ── madde yapısı ──
    basliklar, altlar, ekler, ek_tanim_yeri = [], set(), set(), set()
    yapi_satiri = {}   # satır no → o satırın BAŞINDAKİ numaranın bittiği yer (atıf sayılmasın)
    for no, satir in enumerate(satirlar, 1):
        m = _BASLIK_RE.match(satir)
        if m:
            basliklar.append((int(m.group(1)), no))
            yapi_satiri[no] = m.end(1)
            continue
        m = _ALT_RE.match(satir)
        if m:
            altlar.add(m.group(1))
            yapi_satiri[no] = m.end(1)
        m = _EK_TANIM_RE.match(satir)
        if m:
            ekler.add(int(m.group(1)))
            ek_tanim_yeri.add(no)
    ust = {n for n, _no in basliklar} | {int(a.split(".")[0]) for a in altlar}
    gorulmus = {}
    for n, no in basliklar:
        if n in gorulmus:
            bulgular.append({"tur": "mukerrer-madde", "satir": no, "deger": str(n),
                             "aciklama": "MÜKERRER MADDE NUMARASI: Madde %d satır %d ve %d'de"
                                         % (n, gorulmus[n], no)})
        gorulmus.setdefault(n, no)
    if basliklar:
        eksik = sorted(set(range(min(gorulmus), max(gorulmus) + 1)) - set(gorulmus))
        if eksik:
            uyarilar.append({"tur": "atlanan-numara", "satir": basliklar[0][1],
                             "deger": ", ".join(map(str, eksik)),
                             "aciklama": "ATLANAN NUMARA: Madde %s yok (numaralandırma revizede "
                                         "kaymış olabilir)" % ", ".join(map(str, eksik))})

    # ── iç atıflar ──
    ic_atif = mevzuat_atfi = dogrulanamayan = 0
    for no, satir in enumerate(satirlar, 1):
        gorulen_yer = set()
        for desen in (_ATIF_ON_RE, _ATIF_SON_RE):
            for m in desen.finditer(satir):
                if m.start(1) in gorulen_yer or m.start(1) < yapi_satiri.get(no, 0):
                    continue
                gorulen_yer.add(m.start(1))
                pencere = satir[max(0, m.start() - _MEVZUAT_PENCERE):m.start()]
                mevzuat = [x.end() for x in _MEVZUAT_RE.finditer(pencere)]
                ic = [x.end() for x in _IC_ATIF_IZI_RE.finditer(pencere)]
                # «TBK m. 179 uyarınca ve işbu Sözleşme'nin 9. maddesi»: numaraya daha yakın
                # olan iz belirler; iç atıf izi mevzuat izinden SONRA geliyorsa atıf içtir.
                if mevzuat and not (ic and ic[-1] > mevzuat[-1]):
                    mevzuat_atfi += 1
                    continue
                ic_atif += 1
                ref = m.group(1).replace("/", ".")
                tepe = int(ref.split(".")[0])
                yok = tepe not in ust
                if not yok and "." in ref and ref not in altlar:
                    if any(a.startswith("%d." % tepe) for a in altlar):
                        yok = True
                    else:
                        dogrulanamayan += 1
                if yok:
                    bulgular.append({"tur": "olmayan-madde", "satir": no, "deger": ref,
                                     "aciklama": "OLMAYAN MADDEYE ATIF: %s — sözleşmede böyle bir "
                                                 "madde / fıkra yok" % ref})
        for m in _EK_ATIF_RE.finditer(satir):
            if no in ek_tanim_yeri and m.start() <= len(satir) - len(satir.lstrip()) + 3:
                continue
            if int(m.group(1)) not in ekler:
                bulgular.append({"tur": "olmayan-ek", "satir": no, "deger": "Ek-%s" % m.group(1),
                                 "aciklama": "OLMAYAN EKE ATIF: Ek-%s — sözleşme metninde böyle "
                                             "bir ek tanımlı değil" % m.group(1)})

    if otomatik_numara:
        madde = [b for b in bulgular if b["tur"] in ("olmayan-madde", "mukerrer-madde")]
        bulgular = [b for b in bulgular if b not in madde]
        for b in madde:
            b["aciklama"] = "DOĞRULANAMADI (otomatik numara) — " + b["aciklama"]
        uyarilar += madde
        uyarilar = [u for u in uyarilar if u["tur"] != "atlanan-numara"]
        uyarilar.append({"tur": "otomatik-numara", "satir": 1, "deger": "",
                         "aciklama": "OTOMATİK NUMARALANDIRMA: belge Word'ün otomatik madde "
                                     "numaralarını kullanıyor; numaralar metinde yok, madde atıfları "
                                     "doğrulanamadı. Numaraları Word'de görerek elle denetleyin."})
    bulgular.sort(key=lambda b: (b["satir"], b["tur"], b["deger"]))
    uyarilar.sort(key=lambda b: (b["satir"], b["tur"], b["deger"]))
    yapi_var = bool(ust or tanimlar)
    return {"arac": ARAC, "surum": SURUM, "yapi_var": yapi_var,
            "sayimlar": {"tanim": len(tanimlar), "madde": len(gorulmus), "alt_fikra": len(altlar),
                         "ek": len(ekler), "ic_atif": ic_atif, "mevzuat_atfi": mevzuat_atfi,
                         "dogrulanamayan_alt_fikra": dogrulanamayan},
            "bulgular": bulgular, "uyarilar": uyarilar,
            "cikis_kodu": 3 if not yapi_var else (1 if bulgular else 0)}


def rapor(sonuc, girdi):
    s = sonuc["sayimlar"]
    L = ["SÖZLEŞME METNİ DENETİMİ — tanımlı terim ve iç atıf (oa-sozlesme · hüküm vermez)",
         "Girdi : %s" % girdi,
         "SAYIM : %d tanımlı terim · %d madde · %d alt fıkra · %d ek · iç atıf %d (mevzuat atfı %d "
         "— burada denetlenmez; alt fıkrası doğrulanamayan %d)"
         % (s["tanim"], s["madde"], s["alt_fikra"], s["ek"], s["ic_atif"], s["mevzuat_atfi"],
            s["dogrulanamayan_alt_fikra"])]
    if not sonuc["yapi_var"]:
        L.append("SONUÇ: DENETLENEMEDİ — metinde madde ya da tanım yapısı bulunamadı (çıkış 3). "
                 "Bu bir 'temiz' hükmü DEĞİLDİR.")
        return "\n".join(L)
    L += ["[BULGU] satır %d — %s" % (b["satir"], b["aciklama"]) for b in sonuc["bulgular"]]
    L += ["[UYARI] satır %d — %s" % (b["satir"], b["aciklama"]) for b in sonuc["uyarilar"]]
    if sonuc["bulgular"]:
        L.append("SONUÇ: ✗ %d bulgu · %d uyarı (çıkış 1). Kendi taslağımızsa düzeltilir; karşı "
                 "taraf taslağıysa müzakere malzemesidir — nasıl kullanılacağına avukat karar verir."
                 % (len(sonuc["bulgular"]), len(sonuc["uyarilar"])))
    else:
        L.append("SONUÇ: bulgu yok · %d uyarı (çıkış 0). Denetlenen yalnız tanım ve iç atıf "
                 "yapısıdır; hükümlerin içeriği, geçerliliği ve müvekkil lehine olup olmadığı "
                 "denetlenmedi." % len(sonuc["uyarilar"]))
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="sozlesme_metin_denetim.py",
        description="SÖZLEŞME METNİ DENETİMİ — tanımlı terim tutarlılığı ve iç atıf bütünlüğü "
                    "(hüküm vermez, dosya yazmaz). Çıkış: 0 bulgu yok · 1 bulgu · 3 denetlenemedi "
                    "· 2 argüman hatası.")
    ap.add_argument("--girdi", required=True, metavar="DOSYA", help="sözleşme metni (.md/.txt/.docx/.udf)")
    ap.add_argument("--json", action="store_true", help="sonucu makine okur JSON olarak bas")
    a = ap.parse_args(argv)
    try:
        satirlar = metin_oku(a.girdi)
        if not any(s.strip() for s in satirlar):
            raise GirdiHatasi("girdi BOŞ: %s" % a.girdi)
        ozellik = docx_ozellikleri(a.girdi)
        sonuc = denetle(satirlar, otomatik_numara=bool(ozellik.get("otomatik_numara")))
        sonuc["belge_ozellikleri"] = ozellik
    except Exception as e:   # çöken denetim "bulgu" (1) değil "denetlenemedi" (3) demektir
        print("✗ DENETLENEMEDİ — %s (çıkış 3). Bu bir 'temiz' hükmü DEĞİLDİR."
              % e, file=sys.stderr)
        return 3
    print(json.dumps(sonuc, ensure_ascii=False, indent=2) if a.json else rapor(sonuc, a.girdi))
    return sonuc["cikis_kodu"]


if __name__ == "__main__":
    sys.exit(main())
