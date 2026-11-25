#!/usr/bin/env python3
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
oa-kontrol — olcut_cetveli.py  (2026-11-24, sürümsüz — KURGUSAL PROVADA ÖLÇÜT CETVELİ)

NEDEN VAR: mekanik kapılar biçim, künye ve iz denetler; çıktının işe yarayıp yaramadığını
ölçmez. Bir saha koşusunda bütün kapılar geçtiği hâlde avukat çıktıyı reddetmiş ve ret
gerekçesi hiçbir yere yazılmamıştı (docs/SICRAMA-NOTU.md §2). Bu motor, kurgusal bir dava
dosyasında hat koşturulduktan sonra çıkan metni AVUKATIN yazdığı ölçüt cetveliyle karşılaştırır:
"zamanaşımı def'i ileri sürülmüş mü", "netice-i talepte vekalet ücreti var mı", "ikrar
sayılabilecek ifade yok mu". Amaç sürümler arası gerilemeyi görmektir.

İKİ SINIR — motor ikisini de denetler, ama ikisi de BEYANA dayalıdır:
  · CETVELİ AVUKAT YAZAR; makine yalnız karşılaştırır. Ölçüt bir olgusal varlık sorusudur.
    Motor puan, yüzde, sıralama ya da "iyi / kötü" hükmü ÜRETMEZ. `yazan` alanı "avukat"
    değilse ya da cetvel `taslak` alanı taşıyorsa çıkış 3'tür.
  · YALNIZ KURGUSAL DOSYADA çalışır. Dava kökünde dolu bir `KURGUSAL-DOSYA.md` işareti yoksa ya
    da ölçülen metin o kökün dışındaysa motor durur. Gerçek dosyanın çıktısı makineyle ölçülmez
    ("hüküm veren makine" yasağı); onun hükmünü avukat verir.
  DÜRÜST SINIR: motor cetveli KİMİN yazdığını ve klasörün gerçekten kurgusal olduğunu
  kanıtlayamaz; alanı ve işaret dosyasını model de yazabilir. Bu denetimler dalgınlığı durdurur,
  kasıtlı aşmayı durdurmaz. Avukat onayının kanıta bağlanması ayrı ve açık bir iştir.

Cetvel (JSON):
    {"surum": 1, "yazan": "avukat", "olcutler": [
        {"id": "Ö1", "soru": "Zamanaşımı def'i ileri sürülmüş mü?",
         "ara": ["zamanaşımı def", "re:zamana[şs]ımı\\s+itiraz"], "beklenen": "var",
         "bolum": "USULE İLİŞKİN"}]}
  `ara`: seçeneklerden biri geçiyorsa ölçüt VAR'dır. Düz söz büyük-küçük harf (Türkçe) ve boşluk
  farkına bakmadan aranır; `re:` ile başlayan seçenek düzenli ifadedir (satır bazlı). `bolum`
  verilirse yalnız o başlığın altında aranır; başlık metinde YOKSA ölçüm durur (çıkış 3) —
  aksi hâlde "… yok mu?" ölçütü bölüm bulunamadığı için yanlış yeşil verirdi. `beklenen`: "var"
  ya da "yok".

Kullanım:
    python olcut_cetveli.py --kok <kurgusal dava kökü> --cetvel cetvel.json --cikti <metin> [--json]

Çıkış: 0 bütün ölçütler beklenenle uyumlu · 1 en az bir ölçüt uymuyor · 2 argüman hatası ·
3 ölçülemedi (kurgusal işaret yok, metin kök dışında, cetvel avukatın değil / taslak / bozuk /
boş, metin okunamadı ya da boş). Dosya yazmaz.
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

ARAC = "olcut_cetveli"
SURUM = 1   # --json şeması; alanların anlamı ya da biçimi değişirse artırılır
ISARET_DOSYASI = "KURGUSAL-DOSYA.md"
_TR_KUCUK = {ord("İ"): "i", ord("I"): "ı"}
# Bölüm sınırı: Markdown başlığı, Roma rakamlı başlık ya da tamamı büyük harfli kısa satır.
_BASLIK_RE = re.compile(r"^\s*(?:#{1,6}\s+\S|[IVXLC]+\.\s+\S)")
_KESIT = 60


class OlculemezHatasi(Exception):
    """Ölçüm YAPILAMADI (çıkış 3) — sonuç üretilmez."""


def _kucuk(s):
    return s.translate(_TR_KUCUK).lower()


def _duz(s):
    return " ".join(_kucuk(s).split())


def _baslik_mi(satir):
    s = satir.strip()
    if not s:
        return False
    if _BASLIK_RE.match(satir):
        return True
    harfler = [c for c in s if c.isalpha()]
    # Tamamı büyük harfli CÜMLE ("ÖDEME YAPILMIŞTIR.") başlık değildir: nokta ile bitmez, kısadır.
    return (len(harfler) >= 3 and len(s) <= 80 and len(s.split()) <= 8
            and not s.endswith((".", "!", "?", ";")) and all(c.isupper() for c in harfler))


def _metin_oku(yol):
    """Ölçülen metin; .udf ise gövdesi. Okuma `alinti_sadakat.py` ile aynı yoldan yapılır."""
    betik = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alinti_sadakat.py")
    spec = importlib.util.spec_from_file_location("_oa_olcut_cetveli_sadakat", betik)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    try:
        metin, _udf = mod.taslak_oku(str(yol))
    except mod.GirdiHatasi as e:
        raise OlculemezHatasi(str(e)) from e
    return metin


def cetvel_oku(yol):
    try:
        with open(yol, encoding="utf-8-sig") as f:
            c = json.load(f)
    except (OSError, ValueError) as e:
        raise OlculemezHatasi("cetvel okunamadı (%s: %s)" % (type(e).__name__, e)) from e
    if not isinstance(c, dict):
        raise OlculemezHatasi("cetvel üst düzeyi sözlük değil")
    if str(c.get("yazan") or "").strip().lower() != "avukat":
        raise OlculemezHatasi("cetveli AVUKAT yazar (\"yazan\": \"avukat\"); makinenin yazdığı "
                              "cetvelle ölçüm yapılmaz")
    if "taslak" in c and c["taslak"] is not False:
        raise OlculemezHatasi("TASLAK cetvel — avukat onaylamadan ölçüm yapılmaz (cetvelden "
                              "\"taslak\" alanını avukat kaldırır)")
    olcutler = c.get("olcutler")
    if not isinstance(olcutler, list) or not olcutler:
        raise OlculemezHatasi("cetvelde ölçüt yok")
    gorulen = set()
    for i, o in enumerate(olcutler, 1):
        if not isinstance(o, dict):
            raise OlculemezHatasi("%d. ölçüt sözlük değil" % i)
        kimlik = str(o.get("id") or "").strip()
        ara = o.get("ara")
        if not kimlik or kimlik in gorulen:
            raise OlculemezHatasi("%d. ölçütün kimliği boş ya da mükerrer" % i)
        gorulen.add(kimlik)
        if not str(o.get("soru") or "").strip():
            raise OlculemezHatasi("%s: soru boş" % kimlik)
        if not isinstance(ara, list) or not ara or not all(isinstance(a, str) and a.strip() for a in ara):
            raise OlculemezHatasi("%s: \"ara\" boş ya da geçersiz" % kimlik)
        if o.get("beklenen") not in ("var", "yok"):
            raise OlculemezHatasi("%s: \"beklenen\" yalnız \"var\" ya da \"yok\" olabilir" % kimlik)
        if "bolum" in o and not (isinstance(o["bolum"], str) and o["bolum"].strip()):
            raise OlculemezHatasi("%s: \"bolum\" boş olmayan bir söz olmalı" % kimlik)
        for a in ara:
            if a.startswith("re:"):
                try:
                    re.compile(a[3:])
                except re.error as e:
                    raise OlculemezHatasi("%s: düzenli ifade derlenemedi (%s)" % (kimlik, e)) from e
    return olcutler


def _bolum_satirlari(satirlar, bolum):
    """(satır no, satır) çiftleri: `bolum` verilmişse o başlıktan sonraki başlığa kadar."""
    numarali = list(enumerate(satirlar, 1))
    if not bolum:
        return numarali
    hedef = _duz(bolum)
    # Bölüm bulunamazsa None döner: çağıran ölçümü DURDURUR (boş bölümde "yok" yanlış yeşildir).
    for i, (_no, s) in enumerate(numarali):
        if hedef in _duz(s) and _baslik_mi(s):
            son = next((j for j in range(i + 1, len(numarali)) if _baslik_mi(numarali[j][1])),
                       len(numarali))
            return numarali[i:son]
    return None


def _ara(numarali, secenek):
    """→ (satır no, kesit) ya da None. Düz söz satır kırığını aşabilir: bölüm tek metne
    indirilip aranır, satır numarası eşleşmenin başladığı satırdır."""
    if secenek.startswith("re:"):
        desen = re.compile(secenek[3:])
        for no, s in numarali:
            m = desen.search(s)
            if m:
                return no, " ".join(s.split())[:_KESIT]
        return None
    hedef = _duz(secenek)
    if not hedef:
        return None
    birikim, sinirlar = "", []
    for no, s in numarali:
        d = _duz(s)
        if not d:
            continue
        if birikim:
            birikim += " "
        sinirlar.append((len(birikim), no))
        birikim += d
    k = birikim.find(hedef)
    if k == -1:
        return None
    no = max((n for bas, n in sinirlar if bas <= k), default=sinirlar[0][1] if sinirlar else 0)
    return no, birikim[k:k + _KESIT]


def olc(olcutler, metin):
    satirlar = metin.split("\n")
    sonuc = []
    for o in olcutler:
        numarali = _bolum_satirlari(satirlar, o.get("bolum"))
        if numarali is None:
            raise OlculemezHatasi("%s: aranan BÖLÜM başlığı metinde bulunamadı (\"%s\") — ölçüt "
                                  "ölçülemedi; başlığı metindeki yazımıyla verin"
                                  % (str(o["id"]).strip(), o.get("bolum")))
        bulgu = next((b for b in (_ara(numarali, a) for a in o["ara"]) if b), None)
        bulunan = "var" if bulgu else "yok"
        sonuc.append({"id": str(o["id"]).strip(), "soru": " ".join(str(o["soru"]).split()),
                      "beklenen": o["beklenen"], "bulunan": bulunan,
                      "uyum": bulunan == o["beklenen"],
                      "satir": bulgu[0] if bulgu else None, "kesit": bulgu[1] if bulgu else None})
    return sonuc


def rapor(sonuc):
    L = ["ÖLÇÜT CETVELİ — kurgusal prova (oa-kontrol · avukatın sorularıyla karşılaştırma; puan "
         "ve kalite hükmü üretilmez)"]
    for o in sonuc:
        yer = " — satır %d: «%s»" % (o["satir"], o["kesit"]) if o["satir"] else ""
        L.append("[%s] %s — %s · beklenen: %s · bulunan: %s%s"
                 % ("UYUYOR" if o["uyum"] else "UYMUYOR", o["id"], o["soru"],
                    o["beklenen"].upper(), o["bulunan"].upper(), yer))
    uymayan = [o["id"] for o in sonuc if not o["uyum"]]
    if uymayan:
        L.append("SONUÇ: beklenenle UYMAYAN ölçüt: %s (çıkış 1). Bu bir gerileme işaretidir; "
                 "nedenine ve önemine avukat karar verir." % ", ".join(uymayan))
    else:
        L.append("SONUÇ: bütün ölçütler beklenenle uyumlu (çıkış 0). Cetvel yalnız sorduğu şeyi "
                 "ölçer; metnin hukuki doğruluğuna ve yeterliliğine hüküm değildir.")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="olcut_cetveli.py",
        description="ÖLÇÜT CETVELİ — kurgusal prova çıktısını avukatın yazdığı cetvelle karşılaştırır "
                    "(puan üretmez; yalnız kurgusal dosyada çalışır). Çıkış: 0 uyumlu · 1 uymayan "
                    "ölçüt var · 3 ölçülemedi · 2 argüman hatası.")
    ap.add_argument("--kok", required=True, metavar="DİZİN", help="kurgusal dava kökü (KURGUSAL-DOSYA.md taşır)")
    ap.add_argument("--cetvel", required=True, metavar="DOSYA", help="avukatın yazdığı ölçüt cetveli (JSON)")
    ap.add_argument("--cikti", required=True, metavar="DOSYA", help="ölçülecek metin (.md/.txt/.udf) — kökün içinde")
    ap.add_argument("--json", action="store_true", help="sonucu makine okur JSON olarak bas")
    a = ap.parse_args(argv)
    try:
        kok = os.path.realpath(a.kok)
        isaret = os.path.join(kok, ISARET_DOSYASI)
        if not (os.path.isfile(isaret) and os.path.getsize(isaret) > 0):
            raise OlculemezHatasi("bu klasör KURGUSAL prova dosyası değil (%s yok) — gerçek dosyanın "
                                  "çıktısı makineyle ölçülmez; hükmünü avukat verir" % ISARET_DOSYASI)
        hedef = os.path.realpath(a.cikti)
        if os.path.commonpath([kok, hedef]) != kok:
            raise OlculemezHatasi("ölçülecek metin kurgusal kökün DIŞINDA: %s" % a.cikti)
        olcutler = cetvel_oku(a.cetvel)
        metin = _metin_oku(hedef)
        if not metin.strip():
            raise OlculemezHatasi("ölçülecek metin BOŞ: %s" % a.cikti)
        sonuc = olc(olcutler, metin)
    except Exception as e:   # çöken ölçüm "uymuyor" (1) değil "ölçülemedi" (3) demektir
        print("✗ ÖLÇÜLEMEDİ — %s (çıkış 3)." % e, file=sys.stderr)
        return 3
    kod = 0 if all(o["uyum"] for o in sonuc) else 1
    if a.json:
        print(json.dumps({"arac": ARAC, "surum": SURUM, "olcutler": sonuc, "cikis_kodu": kod},
                         ensure_ascii=False, indent=2))
    else:
        print(rapor(sonuc))
    return kod


if __name__ == "__main__":
    sys.exit(main())
