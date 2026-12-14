#!/usr/bin/env python3
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
oa-kontrol — alinti_kur.py  (2026-11-24, sürümsüz — ALINTIYI KOD KURAR)

NEDEN VAR (anayasa m.4 "olguda doğaçlama yok", m.5 "doğrulama mimarisi"): alıntı sadakati
kapısı (`alinti_sadakat.py`) yanlış aktarılmış alıntıyı SONRADAN yakalar. Bu motor bir adım
öncesidir: model alıntının metnini hiç yazmaz; kaynağı ve pasajın baş / son sözcüklerini
gösterir, metni script kaynaktan alır. Yanlış aktarma böylece ifade edilemez hâle gelir
(model kurar → script yerleştirir). Künyesi doğru, sözü yanlış bir alıntı uydurma künyeden
daha tehlikelidir; bu yol o hatayı yazım anında kapatır.

KAYNAK EVRENİ DARDIR: dava kökündeki resmî kaynak dökümü (`_oa/teyit/dokum`) ve alım metni
(`_oa/metin`). Başka bir dosya ancak komut satırından AÇIK İZİNLE (`--ek-kaynak`) kaynak olur —
işaretteki `kaynak` alanını model yazar; izin verilmemiş yol (taslağın kendisi, modelin notu,
başka dava klasörü) alıntı kaynağı OLAMAZ. `_oa` altındaki çalışma evrakı, alım yan ürünleri
(dizin, künye) ve ikili dosya izinle de kaynak olmaz. Kurallar `alinti_sadakat.py`den, süreç
içinde okunur.

PASAJ TEK BİR KARARIN KESİNTİSİZ SÖZÜDÜR: çapalar arasına başka kararın başlığı, sayfa ayracı,
güvenlik damgası (anayasa m.11: damgalı metin dayanak olamaz) ya da görünmez karakter giriyorsa
alıntı ÜRETİLMEZ. `.json` dökümde iki çapa aynı metin alanında olmalıdır.

İki kip:
  --cikar      Çapalar arasındaki pasajı kaynaktaki karakterlerle stdout'a basar. Değişen iki
               şey vardır: satır kırıkları boşluğa iner; alıntı düz çift tırnakla sarılır ve
               pasajın içindeki çift tırnak türevleri tek tırnağa iner (avukat talimatı,
               2026-12-08: « » dilekçede kullanılmaz). Şapka, noktalama ve yazım aynen kalır
               (dilekçedeki şapkasız yazım kuralı birebir alıntıyı kapsamaz). Dosya yazmaz.
  --yerlestir  Taslaktaki `{{ALINTI kaynak="…" bas="…" son="…"}}` işaretlerini alıntıya çevirir
               ve AYRI dosyaya yazar (taslağın üzerine asla). Tek işaret bile kurulamazsa çıktı
               HİÇ yazılmaz: yarım yerleştirilmiş taslak üretilmez.

Motor pasajı SEÇMEZ ve hüküm vermez: hangi pasajın davayla ilgili olduğuna yazar ve avukat
karar verir. Çapa bulunamazsa, birden çok yerde geçiyorsa ya da pasaj çok uzunsa alıntı
ÜRETİLMEZ (tahminle tamamlama yok).

Kullanım:
    python alinti_kur.py --cikar --kaynak _oa/teyit/dokum/karar.md --bas "ilk sözcükler" \\
        --son "son sözcükler." [--sira N] [--kok .] [--azami-kelime 400] [--ek-kaynak YOL] [--json]
    python alinti_kur.py --yerlestir --taslak taslak.md --cikti taslak-alintili.md [--kok .]
        [--ek-kaynak YOL]

Çıkış: 0 kuruldu (ya da yerleştirilecek işaret yok) · 1 çapa bulunamadı / birden çok yerde /
pasaj çok uzun ya da sınır aşıyor / işaret hatalı · 2 argüman hatası · 3 kurulamaz (kaynak
okunamadı ya da kaynak sayılmayan yer; taslak okunamadı; çıktı yolu taslakla aynı, bir kaynağın
kendisi ya da korunan bir dizinde).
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

ARAC = "alinti_kur"
SURUM = 2   # --json şeması; alanların anlamı ya da biçimi değişirse artırılır
            # (2: `tirnakli` hep düz çift tırnakla sarılır, iç tırnak tek tırnaktır)
VARSAYILAN_AZAMI_KELIME = 400
TAMAM = "tamam"

# İşaret tek satırdadır ve çapalar düz çift tırnak içermez (tırnaksız bir yerden seçilir).
ISARET_RE = re.compile(
    r'\{\{ALINTI\s+kaynak="([^"\r\n]+)"\s+bas="([^"\r\n]+)"\s+son="([^"\r\n]+)"'
    r'(?:\s+sira=(\d+))?\s*\}\}')
# Biçimi bozuk ya da farklı harfle yazılmış işaret de görülsün ("{{alinti", "{{ ALINTİ").
GEVSEK_ISARET_RE = re.compile(r"\{\{\s*[Aa][Ll][İIıi][Nn][Tt][İIıi]\b")
# Pasajın aşamayacağı sınırlar: sonraki Markdown başlığı (başka karar / kayıt), alım sayfa ayracı
# ve HTML yorumu, güvenlik damgası ayraçları.
_SINIR_RE = re.compile(r"\n[ \t]{0,3}#{1,6}[ \t]|<!--|[\u27e6\u27e7]")
_GORUNMEZ = "".join(chr(k) for k in (0xAD, 0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF))
# Çıktı bu `_oa` alt dizinlerine YAZILMAZ: kaynak dökümü, alım metni, defter ve harita korunur.
_KORUNAN_OA = ("teyit", "metin", "defter", "gizlilik", "devir", "oturum", "arsiv-yerel")

# Sarmalayıcı HEP düz çift tırnaktır; pasajın içindeki çift tırnak türevleri tek tırnağa iner.
# NEDEN VAR (avukat talimatı, 2026-12-08): « ve » işaretleri dilekçede ASLA kullanılmaz. Eski
# kural pasajın içinde geçmeyen ilk çifti seçiyor, içinde " geçen pasajı « » ile sarıyordu:
# işareti dilekçeye bu motor sokuyordu. İç içe aynı tür tırnak alıntıyı böleceği için iç tırnak
# tek tırnağa çevrilir; kaynaktaki « » ve kıvrık çift tırnak da aynı yere iner. Çevrilen küme
# `alinti_sadakat.py`nin tek sınıfa indirdiği tırnak türevlerinin içindedir (iç alıntının "…"
# yerine '…' ile aktarılması söz farkı değildir); çevrilmiş pasaj ayrıca öz denetimden geçer.
# Tek tırnak türevlerine ve kesme işaretine (Yargıtay'ın) dokunulmaz.
_SARMA = '"'
_IC_TIRNAKLAR = '"“”„‟«»'

_ILETI = {
    "bas-yok": "BAŞ ÇAPASI kaynakta bulunamadı",
    "son-yok": "SON ÇAPASI baş çapasından sonra bulunamadı",
    "cok-eslesme": "baş çapası kaynakta birden çok yerde geçiyor",
    "sira-yok": "--sira değeri eşleşme sayısını aşıyor",
    "cok-uzun": "pasaj ÇOK UZUN — yalnız davayla ilgili pasaj alıntılanır",
    "sinir-asimi": "pasaj bir SINIRI aşıyor (başka kararın başlığı, sayfa ayracı, güvenlik damgası "
                   "ya da görünmez karakter içeriyor) — alıntı tek bir kararın kesintisiz sözü "
                   "olmalıdır; çapaları daraltın",
    "kaynak-degil": "bu yol kaynak sayılmaz",
    "okunamadi": "kaynak okunamadı",
    "oz-denetim": "kurulan pasaj kaynakta doğrulanamadı (iç tutarsızlık)",
}
_KURULAMAZ = ("kaynak-degil", "okunamadi", "oz-denetim")   # çıkış 3; kalan hatalar çıkış 1

_SADAKAT = None


def _sadakat():
    """`alinti_sadakat.py` — süreç içinde, tek örnek. Kaynak evreni ve normalizasyon TEK
    yerden gelsin diye buradan okunur: iki motor ayrışırsa birinin kurduğu alıntıyı öteki
    reddeder."""
    global _SADAKAT
    if _SADAKAT is None:
        yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alinti_sadakat.py")
        spec = importlib.util.spec_from_file_location("_oa_alinti_kur_sadakat", yol)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _SADAKAT = mod
    return _SADAKAT


def _capa_deseni(capa):
    """Çapa sözcükleri arasında her türlü boşluk (satır kırığı dahil) kabul edilir; sözcüklerin
    kendisi kaynaktaki yazımıyla AYNEN aranır."""
    return re.compile(r"\s+".join(re.escape(s) for s in capa.split()))


def _satir_no(metin, konum):
    return metin.count("\n", 0, konum) + 1


def _sonuc(durum, **ek):
    s = {"arac": ARAC, "surum": SURUM, "durum": durum, "kaynak": None, "kaynak_sinifi": None,
         "metin": None, "tirnakli": None, "satir_bas": None, "satir_son": None, "kelime": 0,
         "aciklama": _ILETI.get(durum, ""), "not": None}
    s.update(ek)
    return s


def _yol_parcalari(yol):
    return [x.lower() for x in re.split(r"[\\/]+", os.path.realpath(yol)) if x]


def _korunan_yol(yol):
    """Yol, `_oa` altındaki korunan bir dizinde mi (kaynak dökümü, alım metni, defter …)?"""
    parcalar = _yol_parcalari(yol)
    return any(a == "_oa" and b.startswith(_KORUNAN_OA) for a, b in zip(parcalar, parcalar[1:]))


def _kimlik(yol):
    return os.path.normcase(os.path.realpath(yol))


def _json_alanlari(AS, gercek):
    """`.json` dökümün metin alanları (belge sırasıyla) → liste; ayrıştırılamazsa None. Pasaj
    TEK alanın içinde kalmalıdır: iki kaydın alanları birleşirse iki ayrı karar tek alıntı olur."""
    try:
        metin, _neden = AS._metin_coz(AS._bayt_oku(gercek))
        veri = json.loads(metin)
    except (OSError, ValueError, TypeError):
        return None
    alanlar, yigin = [], [veri]
    while yigin:                       # özyinelemesiz: derin iç içe döküm motoru düşürmesin
        x = yigin.pop()
        if isinstance(x, str):
            if x.strip():
                alanlar.append(x)
        elif isinstance(x, dict):
            yigin.extend(reversed(list(x.values())))
        elif isinstance(x, list):
            yigin.extend(reversed(x))
    return alanlar or None


def cikar(kok, kaynak, bas, son, sira=None, azami_kelime=VARSAYILAN_AZAMI_KELIME, izinli=(),
          yasak=()):
    """Çapalar arasındaki pasajı kaynaktan kurar → sonuç sözlüğü (`durum` == "tamam" ise
    `tirnakli` alıntıdır). Hiçbir dosyaya YAZMAZ. `izinli`: döküm / alım dışında AÇIKÇA izin
    verilen yollar; `yasak`: hiçbir koşulda kaynak olamayacak yollar (taslak, çıktı)."""
    AS = _sadakat()
    kok_gercek = os.path.realpath(kok)
    if "_oa" in _yol_parcalari(kok):
        return _sonuc("kaynak-degil", aciklama="dava kökü `_oa` çalışma evrakının İÇİNDE olamaz "
                                               "(çalışma evrakı kaynak yapılamaz): %s" % kok)
    yol = kaynak if os.path.isabs(kaynak) else os.path.join(kok, kaynak)
    gercek = os.path.realpath(yol)
    goreli = AS._goreli(gercek, kok_gercek)
    if not os.path.isfile(gercek):
        return _sonuc("okunamadi", kaynak=goreli, aciklama="kaynak dosya yok: %s" % kaynak)
    if _kimlik(gercek) in {_kimlik(y) for y in yasak}:
        return _sonuc("kaynak-degil", kaynak=goreli,
                      aciklama="taslağın kendisi ya da çıktı dosyası alıntı kaynağı olamaz: %s" % goreli)
    uzanti = os.path.splitext(gercek)[1].lower()
    sinif = AS._oa_konumu(goreli)
    if sinif == "":
        return _sonuc("kaynak-degil", kaynak=goreli,
                      aciklama="_oa altındaki çalışma evrakı kaynak olamaz (kendi kendini "
                               "teyit deliği): %s" % goreli)
    if uzanti in AS.IKILI_UZANTILAR:
        return _sonuc("kaynak-degil", kaynak=goreli,
                      aciklama="ikili dosya kaynak olarak okunmaz; alım metnini ya da resmî "
                               "kaynak dökümünü gösterin: %s" % goreli)
    if sinif == AS.SINIF_INGEST and (uzanti != ".md"
                                     or os.path.basename(gercek).lower().startswith("00-index")):
        return _sonuc("kaynak-degil", kaynak=goreli,
                      aciklama="alım yan ürünü (dizin / künye) kaynak olamaz: %s" % goreli)
    try:
        kok_icinde = os.path.commonpath([kok_gercek, gercek]) == kok_gercek
    except ValueError:                 # farklı sürücü
        kok_icinde = False
    if not (kok_icinde and sinif in (AS.SINIF_DOKUM, AS.SINIF_INGEST)):
        izinliler = {_kimlik(x if os.path.isabs(x) else os.path.join(kok, x)) for x in izinli}
        if _kimlik(gercek) not in izinliler:
            return _sonuc("kaynak-degil", kaynak=goreli,
                          aciklama="kaynak, dava kökündeki resmî kaynak dökümü ya da alım metni "
                                   "DEĞİL: %s — avukatın gösterdiği bir dosyaysa komut satırından "
                                   "--ek-kaynak ile açıkça izin verin" % goreli)
    sinif = sinif or AS.SINIF_VERILEN
    metin, neden = AS._kaynak_metni(gercek, uzanti)
    if metin is None or not metin.strip():
        return _sonuc("okunamadi", kaynak=goreli, kaynak_sinifi=sinif,
                      aciklama="kaynak okunamadı ya da boş (%s): %s" % (neden or "boş", goreli))
    ortak = {"kaynak": goreli, "kaynak_sinifi": sinif}
    bolutler = (_json_alanlari(AS, gercek) if uzanti == ".json" else None) or [metin]
    tek = len(bolutler) == 1

    desen = _capa_deseni(bas)
    eslesmeler = [(govde, x) for govde in bolutler for x in desen.finditer(govde)]
    if not eslesmeler:
        ipucu = ""
        if AS.normalize(bas) and AS.normalize(bas) in AS.normalize(metin):
            ipucu = (" — söz kaynakta yazım farkıyla geçiyor (büyük-küçük harf, tırnak ya da "
                     "tire); çapayı kaynaktaki yazımıyla verin")
        return _sonuc("bas-yok", aciklama=_ILETI["bas-yok"] + ipucu, **ortak)
    if sira is None and len(eslesmeler) > 1:
        yerler = (" (satır %s)" % ", ".join(str(_satir_no(g, x.start())) for g, x in eslesmeler[:8])
                  if tek else "")
        return _sonuc("cok-eslesme",
                      aciklama="baş çapası kaynakta %d yerde geçiyor%s — çapayı uzatın ya da "
                               "--sira N ile seçin" % (len(eslesmeler), yerler), **ortak)
    if sira is not None and not 1 <= sira <= len(eslesmeler):
        return _sonuc("sira-yok", aciklama="--sira %d verildi; baş çapası kaynakta %d yerde "
                                           "geçiyor" % (sira, len(eslesmeler)), **ortak)
    govde, b = eslesmeler[(sira or 1) - 1]
    s = _capa_deseni(son).search(govde, b.start())
    if s is None or s.end() <= b.start():
        return _sonuc("son-yok", **ortak)

    ham = govde[b.start():max(s.end(), b.end())]
    satir_basi = govde.rfind("\n", 0, b.start()) + 1
    if (_SINIR_RE.search(ham) or any(c in ham for c in _GORUNMEZ)
            or govde[satir_basi:b.start() + 1].lstrip().startswith("#")):
        return _sonuc("sinir-asimi", **ortak)
    duz = " ".join(ham.split())
    kelime = len(duz.split())
    if kelime > azami_kelime:
        return _sonuc("cok-uzun", kelime=kelime,
                      aciklama="pasaj ÇOK UZUN (%d kelime; sınır %d) — yalnız davayla ilgili "
                               "pasaj alıntılanır; çapaları daraltın ya da --azami-kelime ile "
                               "sınırı bilinçli yükseltin" % (kelime, azami_kelime), **ortak)
    tirnak_ici = duz
    for c in _IC_TIRNAKLAR:
        if c in tirnak_ici:
            tirnak_ici = tirnak_ici.replace(c, "'")
    # Taslağa girecek pasaj, sadakat denetiminin aradığı biçimde kaynakta GEÇMEK zorundadır.
    if AS._sinirda_ara(AS.normalize(metin), AS.normalize(tirnak_ici)) == -1:
        return _sonuc("oz-denetim",
                      aciklama="kurulan pasaj kaynakta sözcük sınırına oturmuyor (çapa bir sözcüğü "
                               "ortasından kesiyor ya da kaynakta satır sonunda bölünmüş sözcük var) "
                               "— alıntı üretilmedi", **ortak)
    return _sonuc(TAMAM, metin=duz, tirnakli=_SARMA + tirnak_ici + _SARMA, kelime=kelime,
                  satir_bas=_satir_no(govde, b.start()) if tek else None,
                  satir_son=_satir_no(govde, b.start() + len(ham) - 1) if tek else None,
                  aciklama="", **{"not": AS.INGEST_NOTU if sinif == AS.SINIF_INGEST else None},
                  **ortak)


def _cikis_kodu(durum):
    if durum == TAMAM:
        return 0
    return 3 if durum in _KURULAMAZ else 1


def _taslak_oku(yol):
    """Taslağı satır sonlarını KORUYARAK okur (yerleştirme yalnız işaretleri değiştirir)."""
    with open(yol, encoding="utf-8-sig", newline="") as f:
        return f.read()


def _atomik_yaz(yol, metin):
    """Geçici dosya + os.replace: yazım yarıda kesilirse yarım bir çıktı kalmaz."""
    gecici = "%s.tmp-%d" % (yol, os.getpid())
    try:
        with open(gecici, "w", encoding="utf-8", newline="") as f:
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


def yerlestir(taslak_yolu, cikti_yolu, kok=".", azami_kelime=VARSAYILAN_AZAMI_KELIME, izinli=()):
    """İşaretleri alıntıya çevirir → (çıkış kodu, sonuç sözlüğü). Çıktı yalnız BÜTÜN işaretler
    kurulabildiyse yazılır."""
    sonuc = {"arac": ARAC, "surum": SURUM, "taslak": str(taslak_yolu), "cikti": None,
             "isaret": 0, "kurulan": 0, "hatalar": [], "neden": None}
    if os.path.realpath(taslak_yolu) == os.path.realpath(cikti_yolu):
        sonuc["neden"] = "çıktı yolu taslakla AYNI — taslağın üzerine yazılmaz"
        return 3, sonuc
    if _korunan_yol(cikti_yolu):
        sonuc["neden"] = ("çıktı yolu korunan bir dizinde (kaynak dökümü, alım metni, defter …) — "
                          "oraya yazılmaz: %s" % cikti_yolu)
        return 3, sonuc
    try:
        metin = _taslak_oku(taslak_yolu)
    except (OSError, UnicodeDecodeError) as e:
        sonuc["neden"] = "taslak okunamadı (%s: %s)" % (type(e).__name__, e)
        return 3, sonuc
    gevsek = [m.start() for m in GEVSEK_ISARET_RE.finditer(metin)]
    tam = {m.start(): m for m in ISARET_RE.finditer(metin)}
    sonuc["isaret"] = len(gevsek)
    for konum in gevsek:
        if konum not in tam:
            sonuc["hatalar"].append({"satir": _satir_no(metin, konum), "durum": "bicim",
                                     "aciklama": "işaretin BİÇİMİ BOZUK — beklenen: {{ALINTI "
                                                 'kaynak="…" bas="…" son="…"}} (isteğe bağlı sira=N)'})
    kaynaklar = {_kimlik(k if os.path.isabs(k) else os.path.join(kok, k))
                 for k in (x.group(1) for x in tam.values())}
    if _kimlik(cikti_yolu) in kaynaklar:
        sonuc["neden"] = "çıktı yolu işaretlerdeki bir KAYNAĞIN kendisi — kaynağın üzerine yazılmaz"
        return 3, sonuc
    yerine = {}
    for konum, m in tam.items():
        r = cikar(kok, m.group(1), m.group(2), m.group(3),
                  int(m.group(4)) if m.group(4) else None, azami_kelime, izinli,
                  yasak=(taslak_yolu, cikti_yolu))
        if r["durum"] == TAMAM:
            yerine[konum] = r["tirnakli"]
        else:
            sonuc["hatalar"].append({"satir": _satir_no(metin, konum), "durum": r["durum"],
                                     "aciklama": r["aciklama"], "kaynak": m.group(1)})
    sonuc["kurulan"] = len(yerine)
    if sonuc["hatalar"]:
        sonuc["hatalar"].sort(key=lambda h: h["satir"])
        return 1, sonuc
    if not tam:
        return 0, sonuc
    yeni = ISARET_RE.sub(lambda m: yerine[m.start()], metin)
    _atomik_yaz(cikti_yolu, yeni)
    sonuc["cikti"] = str(cikti_yolu)
    return 0, sonuc


def _cikar_raporu(r):
    if r["durum"] != TAMAM:
        return "✗ ALINTI KURULMADI — %s" % r["aciklama"]
    yer = ("satır %d–%d" % (r["satir_bas"], r["satir_son"]) if r["satir_bas"]
           else "tek metin alanı (JSON)")
    satir = ("KAYNAK: %s (%s) · %s · %d kelime — metin kaynaktan alındı, elle değiştirmeyin."
             % (r["kaynak"], r["kaynak_sinifi"], yer, r["kelime"]))
    if r["not"]:
        satir += "\nNOT: %s" % r["not"]
    return satir


def _yerlestir_raporu(kod, s):
    if s["neden"]:
        return "✗ YERLEŞTİRİLEMEDİ — %s" % s["neden"]
    if s["hatalar"]:
        satirlar = ["✗ YERLEŞTİRİLMEDİ — %d işaretin %d'i kurulamadı; çıktı YAZILMADI (yarım "
                    "yerleştirilmiş taslak üretilmez):" % (s["isaret"], len(s["hatalar"]))]
        satirlar += ["  [!] satır %d — %s" % (h["satir"], h["aciklama"]) for h in s["hatalar"]]
        return "\n".join(satirlar)
    if not s["isaret"]:
        return ("YERLEŞTİRİLECEK İŞARET YOK — çıktı yazılmadı. Bu, alıntıların doğru olduğu "
                "anlamına gelmez; elle yazılmış alıntı alinti_sadakat.py ile denetlenir.")
    return ("✓ %d alıntı kaynaktan yerleştirildi → %s. Teslimden önce alinti_sadakat.py ile "
            "denetleyin; taslağın kendisi değişmedi." % (s["kurulan"], s["cikti"]))


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="alinti_kur.py",
        description="ALINTIYI KOD KURAR — alıntı metnini kaynaktan alır (model yazmaz). Çıkış: "
                    "0 kuruldu · 1 çapa/işaret hatası · 3 kurulamaz · 2 argüman hatası.")
    kip = ap.add_mutually_exclusive_group(required=True)
    kip.add_argument("--cikar", action="store_true",
                     help="çapalar arasındaki pasajı stdout'a tırnaklı alıntı olarak bas")
    kip.add_argument("--yerlestir", action="store_true",
                     help="taslaktaki {{ALINTI …}} işaretlerini alıntıya çevirip --cikti'ye yaz")
    ap.add_argument("--kok", default=".", metavar="DİZİN", help="dava kökü (varsayılan: .)")
    ap.add_argument("--kaynak", metavar="YOL", help="--cikar: kaynak dosya (köke göreli ya da tam yol)")
    ap.add_argument("--bas", metavar="SÖZ", help="--cikar: pasajın ilk sözcükleri (kaynaktaki yazımıyla)")
    ap.add_argument("--son", metavar="SÖZ", help="--cikar: pasajın son sözcükleri (kaynaktaki yazımıyla)")
    ap.add_argument("--sira", type=int, metavar="N",
                    help="--cikar: baş çapası birden çok yerde geçiyorsa kaçıncısı (1'den başlar)")
    ap.add_argument("--taslak", metavar="DOSYA", help="--yerlestir: işaretli taslak (.md/.txt)")
    ap.add_argument("--cikti", metavar="DOSYA", help="--yerlestir: alıntıları yerleştirilmiş yeni dosya")
    ap.add_argument("--azami-kelime", type=int, default=VARSAYILAN_AZAMI_KELIME, metavar="N",
                    help="tek alıntının kelime sınırı (varsayılan: %d)" % VARSAYILAN_AZAMI_KELIME)
    ap.add_argument("--ek-kaynak", action="append", default=[], metavar="YOL",
                    help="döküm / alım metni DIŞINDA kaynak sayılacak dosya (yinelenebilir) — "
                         "AVUKATIN gösterdiği dosya için açık izin; işaretteki kaynak alanı tek "
                         "başına izin değildir")
    ap.add_argument("--json", action="store_true", help="sonucu makine okur JSON olarak bas")
    a = ap.parse_args(argv)
    if a.azami_kelime < 1:
        ap.error("--azami-kelime en az 1 olmalı")
    if a.cikar:
        if not (a.kaynak and a.bas and a.son and a.bas.strip() and a.son.strip()):
            ap.error("--cikar için --kaynak, --bas ve --son gerekir")
        try:
            r = cikar(a.kok, a.kaynak, a.bas, a.son, a.sira, a.azami_kelime, a.ek_kaynak)
        except Exception as e:   # çöken motor "çapa yok" (1) demesin: kurulamadı demektir
            r = _sonuc("okunamadi", aciklama="beklenmeyen hata (%s: %s)" % (type(e).__name__, e))
        if a.json:
            print(json.dumps(r, ensure_ascii=False, indent=2))
        else:
            if r["durum"] == TAMAM:
                print(r["tirnakli"])           # stdout'ta YALNIZ alıntı
            print(_cikar_raporu(r), file=sys.stderr)
        return _cikis_kodu(r["durum"])
    if not (a.taslak and a.cikti):
        ap.error("--yerlestir için --taslak ve --cikti gerekir")
    try:
        kod, s = yerlestir(a.taslak, a.cikti, a.kok, a.azami_kelime, a.ek_kaynak)
    except Exception as e:
        kod, s = 3, {"neden": "beklenmeyen hata (%s: %s)" % (type(e).__name__, e),
                     "hatalar": [], "isaret": 0, "kurulan": 0, "cikti": None}
    if a.json:
        print(json.dumps(s, ensure_ascii=False, indent=2))
    else:
        print(_yerlestir_raporu(kod, s), file=sys.stderr)
    return kod


if __name__ == "__main__":
    sys.exit(main())
