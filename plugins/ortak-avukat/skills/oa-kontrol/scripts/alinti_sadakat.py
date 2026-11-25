#!/usr/bin/env python3
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
oa-kontrol — alinti_sadakat.py  (2026-11-24, sürümsüz — ALINTI SADAKATİ DENETİMİ)

NEDEN VAR (anayasa m.4 "olguda doğaçlama yok" + m.5 "doğrulama mimarisi"):
taslakta tırnak içinde verilen alıntının (karar gerekçesi, kanun metni,
doktrin, evrak beyanı) dava kökündeki DİSKE İNMİŞ kaynak metinde BİREBİR geçip
geçmediğini hiçbir kapı denetlemiyordu: `dilekce_denetim.py` [Y] yalnız
tırnağın kapanışına bakar, `kunye_teyit.py` künyenin izini arar. Yanlış
aktarılmış bir karar alıntısı, uydurma künyeden daha tehlikelidir: künye
doğru, söz uydurma olur. Bu motor HÜKÜM VERMEZ; alıntıyı kaynağıyla
karşılaştırır ve sonucu avukata gösterir (model kurar / script denetler).
Bağımsız motordur: kendiliğinden hiçbir zincire ya da kancaya bağlanmaz.

KAYNAK EVRENİ (kendi kendini teyit deliği kapalı — `kunye_teyit.py` ile aynı kural):
  • `<kök>/_oa/teyit/dokum/`  resmî kaynaktan çekilmiş tam metin dökümleri;
  • `<kök>/_oa/metin/` ve `<kök>/_oa/metin-onbakis/`  oa-ingest'in evrak başına
    ürettiği Markdown (`00-INDEX*.md` dizindir, künye/harita JSON'u yan üründür —
    kaynak sayılmaz). Ingest metni OCR çıktısı olabilir: eşleşme buradaysa
    satıra "orijinalden teyit" notu düşer;
  • verilen her `--kaynak` dosyası / dizini (dizin özyinelemeli gezilir).
  Taslağın KENDİSİ (yol ya da birebir kopya), `_oa/cikti/` altı ve `_oa/` altındaki
  diğer çalışma evrakı (devir, oturum, defter, dosya özeti…) ASLA kaynak değildir:
  bunları model yazar; alıntıyı onlarla teyit etmek, modelin sözünü modelin
  sözüyle doğrulamaktır. `_oa/` altında yalnız döküm (`teyit/dokum`, açıkça
  verilirse `teyit/ham`) ve ingest dizinleri kaynak olabilir. İkili evrak
  (pdf, udf, docx, görüntü…) ve okunamayan dosya atlanır ama SAYILIR ve raporda
  adıyla görünür — metne çevrilmemiş evrakla alıntı teyit edilemez.

ALINTI ÇIKARIMI: düz çift tırnak "…", kıvrık “…”, «…» ve „…“ / „…” çiftleri.
Alıntı satır aşabilir ama paragrafı aşamaz (.md/.txt: boş satır; .udf: her satır
bir paragraftır). Paragraf sonunda kapanmayan tırnak ve açılışı olmayan kapanış
tırnağı ayrı bulgudur (alıntının sınırı bilinmeden söz denetlenemez).
`--en-az-kelime` altındaki tırnak "terim tırnağı"dır: denetlenmez, SAYILIR.

EŞLEŞTİRME (iki tarafta AYNI normalizasyon): Unicode NFC · Türkçe-bilinçli küçük
harf (İ→i, I→ı) · boşluk dizisi tek boşluk · satır sonu tirelemesi, yumuşak tire
(U+00AD) ve sıfır genişlikli karakter silinir · tırnak/apostrof türevleri tek
işarete, tire türevleri tek tireye iner · sözün parçası OLMAYAN biçim imleri
silinir: HTML yorumu (oa-ingest sayfa ayracı `<!-- --- sayfa N --- -->`),
`**kalın**`/`*italik*` yıldızı, `<u>…</u>` (oa-ingest UDF vurgusu), satır başı `>`.
ŞAPKA (â, î, û) DÜZLEŞTİRİLMEZ: birebir alıntıda şapka korunur; fark, farktır.
Eşleşme SÖZCÜK SINIRINA oturmalıdır (Türkçe sondan eklemelidir: "gerekir" ≠
"gerekirken" — sözcüğü ortasından kesen alıntı birebir değildir).
KESİK ALINTI: `...`, `…`, `(...)`, `[...]` alıntıyı parçalara böler; bütün
parçalar AYNI kaynak dosyada ve SIRAYLA geçmelidir (kısa ara parça da aranır).

HÜKÜM (alıntı başına): BIREBIR (hangi dosyada, hangi sınıfta) · KAYNAKTA-YOK
(en yakın kaynak + alıntının kaynakta bulunan en uzun ön eki + ayrıştığı ilk ~60
karakter; TEŞHİS içindir — benzerlik puanı ÜRETİLMEZ).

SINIR (yanlış alarm üretebilir; hüküm avukatındır): tırnak içinde verilen kitap/
makale adı, kanun adı ya da kendi cümlemiz "alıntı" sayılır; aynı türden iç içe
tırnak alıntıyı böler; sayfa kırığında araya giren üstbilgi/altbilgi, OCR hatası,
HTML etiketi ya da noktalama farkı eşleşmeyi bozar; tırnaksız `>` blok alıntı
DENETLENMEZ. BIREBIR, sözün kaynakta geçtiğini söyler — bağlamı, kararın davaya
uygunluğunu ve kaynağın sahihliğini SÖYLEMEZ.

Kullanım:
    python alinti_sadakat.py --taslak <dosya> [--kok <dava kökü>] \\
        [--kaynak <dosya|dizin> ...] [--en-az-kelime N] [--json]
  Taslak .md/.txt okunur; .udf ise arşivdeki content.xml'in
  `<content><![CDATA[...]]></content>` gövdesi okunur (yalnız stdlib).

Çıkış kodu:
  0 = denetlenen bütün alıntılar BIREBIR — ya da denetlenecek alıntı YOK
      (o durumda çıktı "✓" DEMEZ: "DENETLENECEK ALINTI YOK (N terim tırnağı atlandı)")
  1 = en az bir KAYNAKTA-YOK ya da kapanmamış/eşleşmeyen tırnak
  2 = argüman hatası (argparse)
  3 = DENETLENEMEZ: taslak okunamadı/boş, kök yok ya da denetlenecek alıntı VAR
      ama okunabilir kaynak YOK. Boş/eksik girdi asla "temiz" diye raporlanmaz.

Yan etki YOK: hiçbir dosyaya yazmaz, ağ ve alt süreç kullanmaz, `sys.path`'e
dokunmaz. Her kaynak dosya BİR KEZ okunup normalize edilir (yalnız KAYNAKTA-YOK
teşhisinde en yakın kaynak, sözü özgün harfleriyle göstermek için bir kez daha
okunur); tek dosya okuma tavanı yoktur (uzun karar metni kırpılırsa kapı kör olur).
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
import unicodedata

ARAC = "alinti_sadakat"
SURUM = 1   # --json şeması; alanların anlamı ya da biçimi değişirse artırılır
VARSAYILAN_EN_AZ_KELIME = 6

# Kaynak dizinleri TAHMİN DEĞİL — üreten motorların sabitleriyle aynı (test kilitli):
# döküm: kunye_teyit.VARSAYILAN_DOKUM / oa_hafiza `yol("teyit", "dokum")`;
# ingest: oa_ingest `os.path.join(a.klasor, "_oa", "metin")` + ONBAKIS_DIZIN.
DOKUM_DIZIN = ("_oa", "teyit", "dokum")
INGEST_DIZINLER = (("_oa", "metin"), ("_oa", "metin-onbakis"))
_HAM_ALT = ("teyit", "ham")   # kütüğün bağladığı ham dökümler — yalnız açıkça verilirse

SINIF_DOKUM, SINIF_VERILEN, SINIF_INGEST = "dokum", "kaynak", "ingest"
# Arama sırası = güven sırası: aynı söz dökümde de ingest'te de varsa döküm raporlanır.
_SINIF_SIRASI = {SINIF_DOKUM: 0, SINIF_VERILEN: 1, SINIF_INGEST: 2}
_SINIF_ETIKET = {SINIF_DOKUM: "resmî kaynak dökümü", SINIF_VERILEN: "--kaynak",
                 SINIF_INGEST: "ingest çıktısı"}
INGEST_NOTU = "ingest metni OCR çıktısı olabilir — orijinalden teyit edin"

HUKUM_BIREBIR, HUKUM_YOK, HUKUM_DENETLENEMEDI = "BIREBIR", "KAYNAKTA-YOK", "DENETLENEMEDI"
SONUC_TEMIZ, SONUC_IHLAL, SONUC_ALINTI_YOK, SONUC_DENETLENEMEZ = (
    "TEMIZ", "IHLAL", "ALINTI-YOK", "DENETLENEMEZ")

# Düz metin OLMAYAN evrak: kaynak olarak okunmaz (sayılır, raporda görünür).
IKILI_UZANTILAR = frozenset({
    ".pdf", ".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".gif", ".webp", ".heic",
    ".zip", ".rar", ".7z", ".gz", ".tar", ".udf", ".eyp", ".docx", ".doc", ".rtf", ".odt",
    ".xls", ".xlsx", ".ods", ".ppt", ".pptx", ".msg", ".eml", ".exe", ".dll", ".pyc",
    ".db", ".sqlite", ".mp3", ".mp4", ".wav", ".avi", ".mov"})
_UDF_AZAMI_GOVDE = 64 * 1024 * 1024   # taslak content.xml (açılmış) — zip bombasına karşı
_TESHIS_UZUNLUK = 60
_ALINTI_ON_IZLEME = 80
_RAPOR_ATLANAN_AZAMI = 15

# Sözün parçası olmayan karakterler silinir; tırnak ve tire türevleri teke iner.
# Tek sınıf tırnak: iç alıntının "…" yerine '…' ile aktarılması söz farkı değildir.
_SIL = "\u00ad\u200b\u200c\u200d\u2060\ufeff*"
_TIRNAK_TUREVLERI = "\"'`\u00b4\u2018\u2019\u201a\u201b\u201c\u201d\u201e\u201f\u00ab\u00bb\u2032\u2033\u02bc"
_TIRE_TUREVLERI = "\u2010\u2011\u2012\u2013\u2014\u2015\u2212"
# (karakter, karşılığı) çiftleri `str.translate` sözlüğüyle DEĞİL zincirleme `replace` ile
# uygulanır. Ölçüm (2026-11-24, Python 3.14.8, aynı makine, arka arkaya, çıktı bayt-aynı):
# 20 KB'lık Türkçe metinde translate 462 µs → `in` + `replace` 46 µs; 3021 dosyalı / 68 MB'lık
# kurgusal kökte uçtan uca 6,9–7,5 sn → 3,2–3,8 sn. `translate`'e geri dönmeyin.
_KARAKTER_CIFTLERI = tuple([(c, "") for c in _SIL]
                           + [(c, "'") for c in _TIRNAK_TUREVLERI if c != "'"]
                           + [(c, "-") for c in _TIRE_TUREVLERI])

_HTML_YORUM_RE = re.compile(r"<!--.*?-->", re.S)
_ALTI_CIZILI_RE = re.compile(r"</?u>", re.I)
_BLOK_ALINTI_RE = re.compile(r"^[ \t]*(?:>[ \t]*)+", re.M)
# Desen düz '-' ile başlar ki motor önce tireyi arasın (uzun metinde hızlı yol).
_SATIR_SONU_TIRE_RE = re.compile(r"-[ \t]*[\r\n]\s*(?=[^\W\d_])")
_KESIK_RE = re.compile(r"\(\s*(?:\.{3,}|\u2026)\s*\)|\[\s*(?:\.{3,}|\u2026)\s*\]|\.{3,}|\u2026")

# açan tırnak → kabul edilen kapanışlar; farklı türden iç tırnak alıntıyı BÖLMEZ.
_ACAN_TIRNAK = {'"': '"', "\u201c": "\u201d", "\u201e": "\u201c\u201d", "\u00ab": "\u00bb"}
_YETIM_KAPANIS = "\u201d\u00bb"


class GirdiHatasi(Exception):
    """Taslak okunamıyor — denetim yapılamaz (çıkış 3)."""


# ───────────────────────── okuma ─────────────────────────

def _bayt_oku(yol):
    """Diskten TEK okuma noktası: bir kaynak dosya denetim boyunca bir kez okunur
    (test bu işlevi sayar). Okuma tavanı YOK — kırpılmış karar metni kapıyı kör eder."""
    with open(yol, "rb") as f:
        return f.read()


def _metin_coz(ham):
    """bayt → (metin | None, neden). Kodlama YEREL kod sayfasına bırakılmaz (cp1254
    konsol dersi): utf-8 (BOM'lu/BOM'suz) → utf-16 (BOM'lu) → cp1254 (Windows ANSI).
    `errors="replace"` KULLANILMAZ: bozuk çözülen harf sahte KAYNAKTA-YOK üretir."""
    if ham.startswith((b"\xff\xfe", b"\xfe\xff")):
        try:
            return ham.decode("utf-16"), None
        except UnicodeDecodeError:
            return None, "okunamadi"
    if ham.startswith((b"PK\x03\x04", b"%PDF")) or b"\x00" in ham:
        return None, "ikili"
    for kodlama in ("utf-8-sig", "cp1254"):
        try:
            return ham.decode(kodlama), None
        except UnicodeDecodeError:
            continue
    return None, "okunamadi"


def _json_dizeleri(metin):
    """JSON dökümde söz kaçışlı durur (\\n, \\", \\uXXXX): dize değerleri çözülüp
    belge sırasıyla birleştirilir. JSON değilse metin olduğu gibi döner."""
    try:
        veri = json.loads(metin)
    except (ValueError, RecursionError):
        return metin
    cikan, yigin = [], [veri]
    while yigin:
        d = yigin.pop()
        if isinstance(d, str):
            cikan.append(d)
        elif isinstance(d, dict):
            yigin.extend(reversed(list(d.values())))
        elif isinstance(d, list):
            yigin.extend(reversed(d))
    return "\n".join(cikan)


def _kaynak_metni(yol, uzanti):
    """(metin | None, neden) — yükleme ve teşhis gösterimi AYNI yoldan okusun diye tek yer."""
    try:
        ham = _bayt_oku(yol)
    except OSError:
        return None, "okunamadi"
    metin, neden = _metin_coz(ham)
    if metin is not None and uzanti == ".json":
        metin = _json_dizeleri(metin)
    return metin, neden


def _udf_govdesi(yol):
    """UDF (zip) → content.xml'in `<content><![CDATA[...]]></content>` gövdesi.
    `]]>` içeren metin art arda CDATA bölümlerine bölünmüş olabilir; hepsi birleştirilir."""
    import zipfile   # yalnız .udf taslakta gerekir — modül yüklemesini ağırlaştırmasın
    try:
        with zipfile.ZipFile(yol) as z:
            ad = next((n for n in z.namelist() if n.lower().endswith("content.xml")), None)
            if ad is None:
                raise GirdiHatasi("UDF arşivinde content.xml yok: %s" % yol)
            if z.getinfo(ad).file_size > _UDF_AZAMI_GOVDE:
                raise GirdiHatasi("UDF content.xml olağan dışı büyük (> %d bayt): %s"
                                  % (_UDF_AZAMI_GOVDE, yol))
            xml = z.read(ad).decode("utf-8", errors="replace")
    except (zipfile.BadZipFile, OSError, RuntimeError, NotImplementedError) as e:
        raise GirdiHatasi("UDF açılamadı (%s): %s" % (type(e).__name__, yol))
    m = re.search(r"<content>\s*((?:<!\[CDATA\[.*?\]\]>\s*)+)</content>", xml, re.S)
    if not m:
        raise GirdiHatasi("UDF content.xml içinde <content><![CDATA[...]]></content> "
                          "gövdesi yok: %s" % yol)
    return "".join(re.findall(r"<!\[CDATA\[(.*?)\]\]>", m.group(1), re.S))


def taslak_oku(yol):
    """→ (metin, satir_paragraftir). UDF gövdesinde her satır bir paragraftır."""
    if not os.path.isfile(yol):
        raise GirdiHatasi("taslak dosyası yok: %s" % yol)
    uzanti = os.path.splitext(yol)[1].lower()
    if uzanti == ".udf":
        metin, udf = _udf_govdesi(yol), True
    elif uzanti in IKILI_UZANTILAR:
        raise GirdiHatasi("taslak ikili evrak (%s) — .md/.txt ya da .udf verin: %s" % (uzanti, yol))
    else:
        try:
            cozulen, neden = _metin_coz(_bayt_oku(yol))
        except OSError as e:
            raise GirdiHatasi("taslak okunamadı (%s): %s" % (type(e).__name__, yol))
        if cozulen is None:
            raise GirdiHatasi("taslak metin olarak okunamadı (%s): %s" % (neden, yol))
        metin, udf = cozulen, False
    return metin.replace("\r\n", "\n").replace("\r", "\n"), udf


# ───────────────────────── normalizasyon ─────────────────────────

def _tire_birlestir(m):
    """Satır sonu tirelemesi yalnız HARF-tire-satırsonu-HARF ise heceleme sayılır;
    'kusur -\\nihmal' gibi boşluklu tire noktalamadır, dokunulmaz."""
    i = m.start()
    return "" if i > 0 and m.string[i - 1].isalpha() else m.group(0)


def _bicim_norm(metin):
    """Büyük-küçük harf DIŞINDAKİ bütün normalizasyon. Ayrı tutulur ki teşhis satırı
    avukata küçük harfe çevrilmemiş metni gösterebilsin (uzunluk `_kucuk` ile aynı kalır)."""
    s = metin if unicodedata.is_normalized("NFC", metin) else unicodedata.normalize("NFC", metin)
    if "<" in s:
        s = _ALTI_CIZILI_RE.sub("", _HTML_YORUM_RE.sub(" ", s))
    if ">" in s:
        s = _BLOK_ALINTI_RE.sub("", s)
    for ch, karsilik in _KARAKTER_CIFTLERI:
        if ch in s:
            s = s.replace(ch, karsilik)
    if "-" in s:
        s = _SATIR_SONU_TIRE_RE.sub(_tire_birlestir, s)
    if "\u0307" in s:   # 'i' + birleşen nokta (bozuk küçük harf dönüşümü artığı) → 'i'
        s = s.replace("i\u0307", "i")
    return " ".join(s.split())


def _kucuk(metin):
    """Türkçe-bilinçli küçük harf. `str.lower()` tek başına I→i ve İ→i+U+0307 yapar;
    önce İ→i, I→ı eşlenir; böylece uzunluk korunur (teşhis konumları buna dayanır,
    yine de `_teshis` uzunluğu ayrıca denetler)."""
    return metin.replace("İ", "i").replace("I", "ı").lower()


def normalize(metin):
    """Eşleştirme biçimi — taslak ve kaynak için AYNI işlev (tek tanım, iki kullanan)."""
    return _kucuk(_bicim_norm(metin or ""))


def parcala(norm):
    """Kesik işaretlerinden böler; sözcük taşımayan (boş / yalnız noktalama) parça düşer."""
    return [p for p in (x.strip() for x in _KESIK_RE.split(norm))
            if any(c.isalnum() for c in p)]


def _kelime_say(metin):
    return sum(1 for t in metin.split() if any(c.isalnum() for c in t))


# ───────────────────────── alıntı çıkarımı ─────────────────────────

def _taslak_maskele(metin):
    """HTML yorumu (ör. kaynaklar bloğu) ve satır başı '>' imi AYNI UZUNLUKTA boşlukla
    örtülür: tırnak sayılmazlar ama satır numarası ve konumlar kaymaz."""
    metin = _HTML_YORUM_RE.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), metin)
    return _BLOK_ALINTI_RE.sub(lambda m: " " * len(m.group(0)), metin)


def _on_izleme(metin, uzunluk=_ALINTI_ON_IZLEME):
    return " ".join(metin.split())[:uzunluk]


def alintilari_cikar(metin, satir_paragraftir=False):
    """→ (alintilar, sorunlar). alıntı: {"satir", "ham"}; sorun: {"satir", "tur", "metin"}.
    Paragraf sonu açık tırnağı KESER — kapanmayan tek tırnak sonraki paragrafların
    alıntı / alıntı-dışı ayrımını ters çevirmesin (asla fırlatmaz)."""
    alintilar, sorunlar = [], []
    acik = None   # (mutlak konum, satır no, kabul edilen kapanışlar)
    konum = 0
    for no, satir in enumerate(metin.split("\n"), 1):
        if acik is not None and (satir_paragraftir or not satir.strip()):
            sorunlar.append({"satir": acik[1], "tur": "kapanmamis",
                             "metin": _on_izleme(metin[acik[0]:konum])})
            acik = None
        for k, ch in enumerate(satir):
            if acik is None:
                if ch in _ACAN_TIRNAK:
                    acik = (konum + k, no, _ACAN_TIRNAK[ch])
                elif ch in _YETIM_KAPANIS:
                    sorunlar.append({"satir": no, "tur": "acilissiz",
                                     "metin": _on_izleme(satir[max(0, k - _ALINTI_ON_IZLEME + 1):k + 1])})
            elif ch in acik[2]:
                alintilar.append({"satir": acik[1], "ham": metin[acik[0] + 1:konum + k]})
                acik = None
        konum += len(satir) + 1
    if acik is not None:
        sorunlar.append({"satir": acik[1], "tur": "kapanmamis",
                         "metin": _on_izleme(metin[acik[0]:])})
    return alintilar, sorunlar


# ───────────────────────── kaynak evreni ─────────────────────────

class _Kaynak:
    __slots__ = ("yol", "goreli", "sinif", "uzanti", "norm")

    def __init__(self, yol, goreli, sinif, uzanti, norm):
        self.yol, self.goreli, self.sinif, self.uzanti, self.norm = yol, goreli, sinif, uzanti, norm


def _kimlik(yol):
    return os.path.normcase(os.path.realpath(yol))


def _goreli(gercek, kok_gercek):
    """Dava köküne göreli, '/' ayraçlı; kök dışındaysa tam yol (görelisi yanıltır)."""
    try:
        g = os.path.relpath(gercek, kok_gercek)
    except ValueError:   # Windows: farklı sürücü
        g = gercek
    if g == os.pardir or g.startswith(os.pardir + os.sep):
        g = gercek
    return g.replace(os.sep, "/")


def _oa_konumu(goreli):
    """`_oa/` altındaki dosyanın kaynak sınıfı KONUMUNDAN gelir (nasıl verildiğinden değil):
    None = `_oa` altında değil · sınıf adı · "" = çalışma evrakı (ASLA kaynak değil).
    Yolda birden çok `_oa` varsa HEPSİ izinli olmalı (`_oa/cikti/_oa/metin` kaynak olamaz).
    Kök içindeki dosyada KÖKE GÖRELİ yola bakılır: kökün kendisi `_oa` adlı bir klasörün
    altındaysa bütün evrak çalışma evrakı sanılmasın."""
    parcalar = [p.lower() for p in re.split(r"[\\/]+", goreli) if p]
    ingest_adlari = {d[-1] for d in INGEST_DIZINLER}
    sinif = None
    for i, p in enumerate(parcalar):
        if p != DOKUM_DIZIN[0]:
            continue
        alt = tuple(parcalar[i + 1:])
        if alt[:2] == DOKUM_DIZIN[1:]:
            sinif = SINIF_DOKUM
        elif alt[:2] == _HAM_ALT:
            sinif = SINIF_VERILEN
        elif alt[:1] and alt[0] in ingest_adlari:
            sinif = SINIF_INGEST
        else:
            return ""
    return sinif


def _dosyalari_gez(yol):
    """Dosya ise kendisi; dizin ise özyinelemeli ve SIRALI (deterministik rapor).
    Noktayla başlayan ad (önbellek, `.git`) ve `__pycache__` aday bile değildir."""
    if os.path.isfile(yol):
        yield yol
        return
    for dizin, altlar, dosyalar in os.walk(yol):
        altlar[:] = sorted(a for a in altlar if not a.startswith(".") and a != "__pycache__")
        for ad in sorted(dosyalar):
            if not ad.startswith("."):
                yield os.path.join(dizin, ad)


def kaynaklari_yukle(kok, ek_kaynaklar, taslak_yolu, taslak_norm):
    """→ (kaynaklar, atlananlar, dizinler). Her dosya gerçek yoluyla BİR KEZ ele alınır
    (döküm dizini ayrıca `--kaynak <kök>` ile de görülse çift sayılmaz)."""
    kok_gercek = os.path.realpath(kok)
    taslak_kimlik = _kimlik(taslak_yolu)
    kaynaklar, atlananlar, gorulen = [], [], set()

    def ekle(yol, varsayilan_sinif):
        gercek = os.path.realpath(yol)
        kimlik = os.path.normcase(gercek)
        if kimlik in gorulen:
            return
        gorulen.add(kimlik)
        goreli = _goreli(gercek, kok_gercek)
        if kimlik == taslak_kimlik:
            atlananlar.append({"yol": goreli, "neden": "taslak"})
            return
        konum = _oa_konumu(goreli)
        if konum == "":
            atlananlar.append({"yol": goreli, "neden": "calisma-evraki"})
            return
        sinif = konum or varsayilan_sinif
        uzanti = os.path.splitext(gercek)[1].lower()
        if sinif == SINIF_INGEST and (
                uzanti != ".md" or os.path.basename(gercek).lower().startswith("00-index")):
            return   # ingest yan ürünü (künye/harita JSON'u, görsel, dizin) — aday değil
        if uzanti in IKILI_UZANTILAR:
            atlananlar.append({"yol": goreli, "neden": "ikili"})
            return
        metin, neden = _kaynak_metni(gercek, uzanti)
        if metin is None:
            atlananlar.append({"yol": goreli, "neden": neden})
            return
        norm = normalize(metin)
        if not norm:
            atlananlar.append({"yol": goreli, "neden": "bos"})
        elif norm == taslak_norm:
            atlananlar.append({"yol": goreli, "neden": "taslak-kopyasi"})
        else:
            kaynaklar.append(_Kaynak(gercek, goreli, sinif, uzanti, norm))

    dizinler = []
    for parcalar, sinif in [(DOKUM_DIZIN, SINIF_DOKUM)] + [(d, SINIF_INGEST) for d in INGEST_DIZINLER]:
        dizin = os.path.join(kok, *parcalar)
        var = os.path.isdir(dizin)
        dizinler.append({"yol": "/".join(parcalar), "sinif": sinif, "var": var})
        if var:
            for dosya in _dosyalari_gez(dizin):
                ekle(dosya, sinif)
    for verilen in ek_kaynaklar:
        if not os.path.exists(verilen):
            atlananlar.append({"yol": str(verilen).replace(os.sep, "/"), "neden": "yok"})
            continue
        for dosya in _dosyalari_gez(verilen):
            ekle(dosya, SINIF_VERILEN)
    kaynaklar.sort(key=lambda k: (_SINIF_SIRASI[k.sinif], k.goreli))
    return kaynaklar, atlananlar, dizinler


# ───────────────────────── eşleştirme + teşhis ─────────────────────────

def _sinirda_ara(metin, igne, bas=0):
    """`igne`nin `metin[bas:]` içinde SÖZCÜK SINIRINA oturan ilk yeri; yoksa -1."""
    n = len(igne)
    if not n:
        return -1
    on, son = igne[0].isalnum(), igne[-1].isalnum()
    i = metin.find(igne, bas)
    while i != -1:
        j = i + n
        if not (on and i > 0 and metin[i - 1].isalnum()) and not (
                son and j < len(metin) and metin[j].isalnum()):
            return i
        i = metin.find(igne, i + 1)
    return -1


def _sirayla_gecen(parcalar, norm):
    """Baştan kaç parça SIRAYLA geçiyor → (adet, son eşleşmenin bitişi). En erken
    eşleşmeyi seçmek yeterlidir: sıralı bir yerleşim varsa en erkeni de vardır."""
    konum = adet = 0
    for p in parcalar:
        i = _sinirda_ara(norm, p, konum)
        if i < 0:
            break
        konum, adet = i + len(p), adet + 1
    return adet, konum


def _en_uzun_on_ek(metin, igne, bas=0):
    """`igne`nin `metin[bas:]` içinde geçen EN UZUN ön eki → (uzunluk, yer). Ön ekin
    geçmesi tekdüzedir (kısası da geçer) — ikili arama yeter; puan/ölçü üretilmez."""
    alt, ust, yer = 0, len(igne), -1
    while alt < ust:
        orta = (alt + ust + 1) // 2
        k = metin.find(igne[:orta], bas)
        if k != -1:
            alt, yer = orta, k
        else:
            ust = orta - 1
    return alt, yer


# Şapka düzleştirme YALNIZ teşhis içindir; eşleştirmede şapka korunur (birebir alıntıda
# şapka farkı bir farktır). Eşleştirme metni küçük harfe çevrilmiş olduğundan küçük
# harfler yeter; büyükler yalnız emniyet içindir.
_SAPKA_DUZ = {ord("â"): "a", ord("î"): "i", ord("û"): "u",
              ord("Â"): "a", ord("Î"): "i", ord("Û"): "u"}
_SAPKALILAR = "âîû"


def _sapka_farki_kaynagi(parcalar, kaynaklar):
    """KAYNAKTA-YOK alıntı, şapkalı harfler (â, î, û) iki tarafta düzleştirilince bir
    kaynakta SIRAYLA geçiyor mu? Geçiyorsa o kaynak, yoksa None.

    NEDEN VAR: büro yazımında dilekçede şapkalı harf kullanılmaz, ama birebir alıntı
    MUAFTIR — alıntıyı değiştirmek tahriftir (oa-dilekce/SKILL.md «Şapkalı harf yok»).
    Şapka kuralını uygulayan yazarın alıntı içindeki şapkayı da düşürmesi en sık
    yapılan değişikliktir. Hükmü DEĞİŞTİRMEZ (alıntı yine birebir değildir); yalnız
    farkın şapkadan ibaret olduğunu adıyla söyler ki avukat nedeni aramak zorunda
    kalmasın."""
    duz = [p.translate(_SAPKA_DUZ) for p in parcalar]
    alintida_sapka = duz != parcalar
    for k in kaynaklar:
        if not alintida_sapka and not any(c in k.norm for c in _SAPKALILAR):
            continue   # iki tarafta da şapka yok: düzleştirmek sonucu değiştiremez
        if _sirayla_gecen(duz, k.norm.translate(_SAPKA_DUZ))[0] == len(duz):
            return k
    return None


def _teshis(parcalar, goster_parcalar, kaynaklar):
    """Ayrışma teşhisi + şapka farkı bayrağı. Fark yalnız şapkaysa açıklama bunu söyler
    ve kaynağın adı verilir; başka dosyaya ait ön ek / devam satırları gösterilmez."""
    t = _teshis_ayrisma(parcalar, goster_parcalar, kaynaklar)
    sk = _sapka_farki_kaynagi(parcalar, kaynaklar)
    t["sapka_farki"] = sk is not None
    if sk is not None:
        if t["en_yakin_kaynak"] != sk.goreli:
            t["bulunan_on_ek"] = t["kaynak_devami"] = ""
        t["en_yakin_kaynak"], t["kaynak_sinifi"] = sk.goreli, sk.sinif
        t["aciklama"] = ("ŞAPKA FARKI: alıntı, şapkalı harfler (â, î, û) dışında bu kaynakta "
                         "birebir geçiyor — dilekçedeki şapkasız yazım kuralı alıntıyı "
                         "KAPSAMAZ; alıntıyı kaynaktaki yazımıyla düzeltin")
    return t


def _teshis_ayrisma(parcalar, goster_parcalar, kaynaklar):
    """KAYNAKTA-YOK alıntı için en yakın kaynak ve ilk ayrışma noktası. TEŞHİSTİR:
    'ne kadar benziyor' demez, 'nerede ayrışıyor' der."""
    en_iyi = None
    for k in kaynaklar:
        adet, konum = _sirayla_gecen(parcalar, k.norm)
        uzunluk, yer = _en_uzun_on_ek(k.norm, parcalar[adet], konum)
        if en_iyi is None or (adet, uzunluk) > en_iyi[:2]:
            en_iyi = (adet, uzunluk, yer, konum, k)
    adet, uzunluk, yer, konum, k = en_iyi
    p = parcalar[adet]
    gp = goster_parcalar[adet] if len(goster_parcalar[adet]) == len(p) else p
    sozcuk_basi = p.rfind(" ", 0, uzunluk) + 1   # ayrışan SÖZCÜĞÜN başı (harf ortası değil)
    t = {"parca": adet + 1, "parca_sayisi": len(parcalar), "en_yakin_kaynak": None,
         "kaynak_sinifi": None, "bulunan_on_ek": "",
         "alinti_ayrisma": gp[sozcuk_basi:sozcuk_basi + _TESHIS_UZUNLUK].strip(),
         "kaynak_devami": "", "aciklama": ""}
    if adet == 0 and uzunluk < len(p) and _kelime_say(p[:sozcuk_basi]) < 3:
        # Tek-iki sözcüklük ön ek onlarca dosyada geçer; birini "en yakın" diye
        # göstermek doğrulanmamış bir yönlendirme olur.
        t["alinti_ayrisma"] = gp[:_TESHIS_UZUNLUK].strip()
        t["aciklama"] = ("alıntının ilk sözcükleri hiçbir kaynakta art arda geçmiyor — "
                         "en yakın kaynak belirlenemedi")
        return t
    t["en_yakin_kaynak"], t["kaynak_sinifi"] = k.goreli, k.sinif
    t["bulunan_on_ek"] = gp[max(0, sozcuk_basi - _TESHIS_UZUNLUK):sozcuk_basi].strip()
    if uzunluk and (sozcuk_basi or uzunluk == len(p)):
        metin, _neden = _kaynak_metni(k.yol, k.uzanti)
        goster = _bicim_norm(metin) if metin is not None else k.norm
        if len(goster) != len(k.norm):
            goster = k.norm
        bas = goster.rfind(" ", 0, yer + sozcuk_basi) + 1
        t["kaynak_devami"] = goster[bas:bas + _TESHIS_UZUNLUK].strip()
    if uzunluk == len(p):
        t["aciklama"] = ("söz kaynakta yalnız SÖZCÜK ORTASINDA başlıyor/bitiyor — sözcüğü "
                         "kesen alıntı birebir sayılmaz")
    elif adet and _sinirda_ara(k.norm, p, 0) != -1:
        t["aciklama"] = ("%d. parça bu kaynakta VAR ama önceki parçadan ÖNCE geçiyor — "
                         "SIRA DIŞI (kesik alıntının parçaları kaynaktaki sırayla verilmelidir)"
                         % (adet + 1))
    elif adet:
        baska = next((x.goreli for x in kaynaklar
                      if x is not k and _sinirda_ara(x.norm, p, 0) != -1), None)
        t["aciklama"] = (
            "%d. parça BAŞKA dosyada geçiyor: %s — kesik alıntının bütün parçaları AYNI "
            "dosyada ve sırayla geçmelidir" % (adet + 1, baska) if baska else
            "%d. parça bu kaynakta önceki parçadan sonra geçmiyor" % (adet + 1))
    else:
        t["aciklama"] = "alıntı bu noktada kaynaktan ayrışıyor"
    return t


# ───────────────────────── denetim ─────────────────────────

def _bos_sonuc(taslak_yolu, kok, en_az_kelime):
    return {
        "arac": ARAC, "surum": SURUM, "taslak": str(taslak_yolu), "kok": str(kok),
        "en_az_kelime": en_az_kelime, "sonuc": None, "cikis_kodu": None, "neden": None,
        "kaynak_tarandi": False,
        "sayimlar": {"tirnak": 0, "denetlenecek": 0, "birebir": 0, "kaynakta_yok": 0,
                     "denetlenemedi": 0, "terim_tirnagi": 0, "kapanmamis_tirnak": 0,
                     "kaynak_dosya": 0, "kaynak_dokum": 0, "kaynak_verilen": 0,
                     "kaynak_ingest": 0, "atlanan_ikili": 0, "atlanan_okunamayan": 0,
                     "atlanan_bos": 0, "atlanan_yok": 0, "kaynak_sayilmayan": 0},
        "alintilar": [], "sorunlar": [], "kaynak_dizinleri": [], "atlanan_kaynaklar": []}


def _denetlenemez(sonuc, neden):
    sonuc["sonuc"], sonuc["cikis_kodu"], sonuc["neden"] = SONUC_DENETLENEMEZ, 3, neden
    return sonuc


def denetle(taslak_yolu, kok=".", kaynaklar=(), en_az_kelime=VARSAYILAN_EN_AZ_KELIME):
    """Taslaktaki alıntıları kaynak evreniyle karşılaştırır → sonuç sözlüğü (`--json` şeması).
    Hiçbir dosyaya YAZMAZ. Çıkış kodu `sonuc["cikis_kodu"]`dadır."""
    if en_az_kelime < 1:
        raise ValueError("en_az_kelime en az 1 olmalı")
    sonuc = _bos_sonuc(taslak_yolu, kok, en_az_kelime)
    s = sonuc["sayimlar"]
    try:
        metin, udf = taslak_oku(str(taslak_yolu))
    except GirdiHatasi as e:
        return _denetlenemez(sonuc, str(e))
    if not metin.strip():
        return _denetlenemez(sonuc, "taslak BOŞ: %s" % taslak_yolu)
    if not os.path.isdir(kok):
        return _denetlenemez(sonuc, "dava kökü dizin değil: %s" % kok)

    hamlar, sorunlar = alintilari_cikar(_taslak_maskele(metin), satir_paragraftir=udf)
    # alinti_kur.py işaretleri ({{ALINTI …}}) alıntıya çevrilmeden kalmışsa taslak yarımdır:
    # işaret dış metne çıkmasın diye bulgu sayılır (çıkış 1).
    for no, satir in enumerate(metin.split("\n"), 1):
        if _ALINTI_ISARETI_RE.search(satir):
            sorunlar.append({"satir": no, "tur": "yerlestirilmemis", "metin": _on_izleme(satir)})
    sonuc["sorunlar"] = sorunlar
    s["tirnak"], s["kapanmamis_tirnak"] = len(hamlar), len(sorunlar)
    adaylar = []
    for h in hamlar:
        goster_parcalar = parcala(_bicim_norm(h["ham"]))
        parcalar = [_kucuk(p) for p in goster_parcalar]
        kelime = sum(_kelime_say(p) for p in parcalar)
        if kelime < en_az_kelime:
            s["terim_tirnagi"] += 1
            continue
        kayit = {"satir": h["satir"], "metin": _on_izleme(h["ham"]), "kelime": kelime,
                 "hukum": None, "kaynak": None, "kaynak_sinifi": None, "not": None,
                 "teshis": None}
        sonuc["alintilar"].append(kayit)
        adaylar.append((kayit, parcalar, goster_parcalar))
    s["denetlenecek"] = len(adaylar)

    if adaylar:   # denetlenecek alıntı yokken büyük kökü taramak boşa iştir
        liste, atlananlar, dizinler = kaynaklari_yukle(kok, kaynaklar, taslak_yolu, normalize(metin))
        sonuc["kaynak_tarandi"] = True
        sonuc["kaynak_dizinleri"], sonuc["atlanan_kaynaklar"] = dizinler, atlananlar
        s["kaynak_dosya"] = len(liste)
        for sinif, anahtar in ((SINIF_DOKUM, "kaynak_dokum"), (SINIF_VERILEN, "kaynak_verilen"),
                               (SINIF_INGEST, "kaynak_ingest")):
            s[anahtar] = sum(1 for k in liste if k.sinif == sinif)
        for neden, anahtar in (("ikili", "atlanan_ikili"), ("okunamadi", "atlanan_okunamayan"),
                               ("bos", "atlanan_bos"), ("yok", "atlanan_yok")):
            s[anahtar] = sum(1 for a in atlananlar if a["neden"] == neden)
        s["kaynak_sayilmayan"] = sum(
            1 for a in atlananlar if a["neden"] in ("taslak", "taslak-kopyasi", "calisma-evraki"))
        for kayit, parcalar, goster_parcalar in adaylar:
            if not liste:
                kayit["hukum"] = HUKUM_DENETLENEMEDI
                s["denetlenemedi"] += 1
                continue
            bulunan = next((k for k in liste
                            if _sirayla_gecen(parcalar, k.norm)[0] == len(parcalar)), None)
            if bulunan is not None:
                kayit["hukum"], kayit["kaynak"] = HUKUM_BIREBIR, bulunan.goreli
                kayit["kaynak_sinifi"] = bulunan.sinif
                if bulunan.sinif == SINIF_INGEST:
                    kayit["not"] = INGEST_NOTU
                s["birebir"] += 1
            else:
                kayit["hukum"] = HUKUM_YOK
                kayit["teshis"] = _teshis(parcalar, goster_parcalar, liste)
                s["kaynakta_yok"] += 1

    if s["denetlenemedi"]:
        return _denetlenemez(sonuc, "denetlenecek %d alıntı VAR ama okunabilir kaynak YOK "
                                    "(döküm / ingest dizini boş ya da yok; --kaynak verilmedi "
                                    "ya da sayılmadı)" % s["denetlenemedi"])
    if s["kaynakta_yok"] or s["kapanmamis_tirnak"]:
        sonuc["sonuc"], sonuc["cikis_kodu"] = SONUC_IHLAL, 1
    elif not s["denetlenecek"]:
        sonuc["sonuc"], sonuc["cikis_kodu"] = SONUC_ALINTI_YOK, 0
    else:
        sonuc["sonuc"], sonuc["cikis_kodu"] = SONUC_TEMIZ, 0
    return sonuc


# ───────────────────────── rapor ─────────────────────────

_ATLANAN_ETIKET = {
    "ikili": "[ATLANDI] ikili evrak (metne çevrilmemiş)",
    "okunamadi": "[ATLANDI] okunamadı (kodlama/erişim)",
    "bos": "[ATLANDI] boş dosya",
    "yok": "[BULUNAMADI] --kaynak yolu yok",
    "taslak": "[SAYILMADI] taslağın kendisi",
    "taslak-kopyasi": "[SAYILMADI] taslağın birebir kopyası",
    "calisma-evraki": "[SAYILMADI] _oa çalışma evrakı (model çıktısı olabilir)",
}
_ALINTI_ISARETI_RE = re.compile(r"\{\{\s*[Aa][Ll][İIıi][Nn][Tt][İIıi]\b")   # alinti_kur.py işaretiyle aynı ön ek

_SORUN_ETIKET = {"kapanmamis": "KAPANMAMIŞ TIRNAK (paragraf sonunda kapanmıyor)",
                 "acilissiz": "AÇILIŞI OLMAYAN KAPANIŞ TIRNAĞI",
                 "yerlestirilmemis": "YERLEŞTİRİLMEMİŞ ALINTI İŞARETİ (alinti_kur.py --yerlestir "
                                     "koşulmamış; işaretli taslak teslim edilemez)"}


def rapor(sonuc):
    """İnsan çıktısı (Türkçe, satır no'lu). SAYIM / KAYNAK satırları `--json` sayımlarıyla aynıdır."""
    s = sonuc["sayimlar"]
    L = ["ALINTI SADAKAT DENETİMİ — tırnak içi alıntı ↔ diske inmiş kaynak (oa-kontrol · "
         "alinti_sadakat.py; hüküm vermez, karşılaştırır)",
         "Taslak : %s" % sonuc["taslak"],
         "Kök    : %s" % sonuc["kok"],
         "Eşik   : %d kelime (altındaki tırnak 'terim tırnağı'dır: denetlenmez, sayılır)"
         % sonuc["en_az_kelime"]]
    if sonuc["sonuc"] == SONUC_DENETLENEMEZ and not sonuc["kaynak_tarandi"] and not s["tirnak"] \
            and not s["kapanmamis_tirnak"]:
        L += ["", "SONUÇ: DENETLENEMEZ — %s (çıkış 3). Bu bir 'temiz' hükmü DEĞİLDİR."
              % sonuc["neden"]]
        return "\n".join(L)
    L.append("SAYIM  : tırnak %d · denetlenecek %d · BIREBIR %d · KAYNAKTA-YOK %d · "
             "denetlenemedi %d · terim tırnağı %d · kapanmamış/eşleşmeyen tırnak %d"
             % (s["tirnak"], s["denetlenecek"], s["birebir"], s["kaynakta_yok"],
                s["denetlenemedi"], s["terim_tirnagi"], s["kapanmamis_tirnak"]))
    if sonuc["kaynak_tarandi"]:
        L.append("KAYNAK : okunabilir %d (döküm %d · --kaynak %d · ingest %d) · atlanan → "
                 "ikili %d · okunamayan %d · boş %d · bulunamayan %d · kaynak sayılmayan %d"
                 % (s["kaynak_dosya"], s["kaynak_dokum"], s["kaynak_verilen"], s["kaynak_ingest"],
                    s["atlanan_ikili"], s["atlanan_okunamayan"], s["atlanan_bos"],
                    s["atlanan_yok"], s["kaynak_sayilmayan"]))
        L.append("         dizinler: " + " · ".join(
            "%s %s" % (d["yol"], "VAR" if d["var"] else "YOK") for d in sonuc["kaynak_dizinleri"]))
        atlanan = sonuc["atlanan_kaynaklar"]
        for a in atlanan[:_RAPOR_ATLANAN_AZAMI]:
            L.append("         %s: %s" % (_ATLANAN_ETIKET.get(a["neden"], a["neden"]), a["yol"]))
        if len(atlanan) > _RAPOR_ATLANAN_AZAMI:   # sessiz kırpma yok: kaç kalem kaldığı söylenir
            L.append("         (+%d kalem daha — tamamı --json çıktısında)"
                     % (len(atlanan) - _RAPOR_ATLANAN_AZAMI))
    else:
        L.append("KAYNAK : taranmadı (denetlenecek alıntı yok)")
    L.append("")
    for i, a in enumerate(sonuc["alintilar"], 1):
        hukum = "DENETLENEMEDİ (okunabilir kaynak yok)" if a["hukum"] == HUKUM_DENETLENEMEDI else a["hukum"]
        L.append("[%d] satır %d — %s" % (i, a["satir"], hukum))
        L.append("      alıntı : «%s»%s" % (a["metin"], " (%d kelime)" % a["kelime"]))
        if a["hukum"] == HUKUM_BIREBIR:
            L.append("      kaynak : %s (%s)%s" % (
                a["kaynak"], _SINIF_ETIKET[a["kaynak_sinifi"]],
                " — " + a["not"] if a["not"] else ""))
        elif a["hukum"] == HUKUM_YOK:
            t = a["teshis"]
            if t["parca_sayisi"] > 1:
                L.append("      kesik alıntı: %d parçadan %d.si eşleşmedi"
                         % (t["parca_sayisi"], t["parca"]))
            if t["en_yakin_kaynak"]:
                L.append("      en yakın kaynak         : %s (%s)"
                         % (t["en_yakin_kaynak"], _SINIF_ETIKET[t["kaynak_sinifi"]]))
                if t["bulunan_on_ek"]:
                    L.append("      kaynakta bulunan ön ek  : «…%s»" % t["bulunan_on_ek"])
                L.append("      alıntı burada ayrışıyor : «%s»" % t["alinti_ayrisma"])
            else:
                L.append("      alıntının başı          : «%s»" % t["alinti_ayrisma"])
            if t["kaynak_devami"]:
                L.append("      kaynakta devamı         : «%s»" % t["kaynak_devami"])
            L.append("      → %s" % t["aciklama"])
    for x in sonuc["sorunlar"]:
        L.append("[!] satır %d — %s: «%s»" % (x["satir"], _SORUN_ETIKET[x["tur"]], x["metin"]))
    if sonuc["alintilar"] or sonuc["sorunlar"]:
        L.append("")
    if sonuc["sonuc"] == SONUC_DENETLENEMEZ:
        L.append("SONUÇ: DENETLENEMEZ — %s (çıkış 3). Bu bir 'temiz' hükmü DEĞİLDİR."
                 % sonuc["neden"])
    elif sonuc["sonuc"] == SONUC_IHLAL:
        L.append("SONUÇ: ✗ %d alıntı KAYNAKTA-YOK · %d kapanmamış/eşleşmeyen tırnak (çıkış 1) — "
                 "alıntıyı kaynağından düzeltin ya da tırnağı kaldırıp dolaylı aktarın; hüküm "
                 "avukatındır." % (s["kaynakta_yok"], s["kapanmamis_tirnak"]))
    elif sonuc["sonuc"] == SONUC_ALINTI_YOK:
        L.append("SONUÇ: DENETLENECEK ALINTI YOK (%d terim tırnağı atlandı) — bu bir 'temiz' "
                 "hükmü değildir (çıkış 0)." % s["terim_tirnagi"])
    else:
        L.append("SONUÇ: ✓ denetlenen %d alıntının tamamı kaynakta BIREBIR (çıkış 0). Kapı yalnız "
                 "SÖZÜ karşılaştırır; bağlam ve kararın davaya uygunluğu avukatın takdiridir."
                 % s["denetlenecek"])
        ingestte = sum(1 for a in sonuc["alintilar"] if a["kaynak_sinifi"] == SINIF_INGEST)
        if ingestte:
            L.append("       %d alıntı yalnız ingest metninde bulundu — %s." % (ingestte, INGEST_NOTU))
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="alinti_sadakat.py",
        description="ALINTI SADAKATİ DENETİMİ — taslaktaki tırnak içi alıntının dava kökündeki "
                    "kaynak metinde BİREBİR geçip geçmediğini denetler (hüküm vermez). Çıkış: "
                    "0 temiz ya da alıntı yok · 1 KAYNAKTA-YOK / kapanmamış tırnak · "
                    "3 DENETLENEMEZ · 2 argüman hatası. Dosya yazmaz.")
    ap.add_argument("--taslak", required=True, metavar="DOSYA",
                    help="denetlenecek taslak (.md/.txt; .udf ise content.xml gövdesi okunur)")
    ap.add_argument("--kok", default=".", metavar="DİZİN",
                    help="dava kökü (varsayılan: .) — <kök>/_oa/teyit/dokum ve <kök>/_oa/metin "
                         "kaynak evrenidir; rapordaki yollar buna görelidir")
    ap.add_argument("--kaynak", action="append", nargs="+", default=[], metavar="YOL",
                    help="ek kaynak dosyası ya da dizini (yinelenebilir). Taslağın kendisi ve "
                         "_oa altındaki çalışma evrakı verilse bile kaynak SAYILMAZ")
    ap.add_argument("--en-az-kelime", type=int, default=VARSAYILAN_EN_AZ_KELIME, metavar="N",
                    help="bu sayıdan az kelimeli tırnak 'terim tırnağı'dır: denetlenmez, sayılır "
                         "(varsayılan: %d)" % VARSAYILAN_EN_AZ_KELIME)
    ap.add_argument("--json", action="store_true", help="sonucu makine okur JSON olarak bas")
    a = ap.parse_args(argv)
    if a.en_az_kelime < 1:
        ap.error("--en-az-kelime en az 1 olmalı")
    ek = [yol for grup in a.kaynak for yol in grup]
    try:
        sonuc = denetle(a.taslak, a.kok, ek, a.en_az_kelime)
    except Exception as e:   # çöken kapı 1 ("ihlal") döndürmesin: denetim YAPILAMADI demektir
        sonuc = _denetlenemez(_bos_sonuc(a.taslak, a.kok, a.en_az_kelime),
                              "beklenmeyen hata (%s: %s)" % (type(e).__name__, e))
    print(json.dumps(sonuc, ensure_ascii=False, indent=2) if a.json else rapor(sonuc))
    return sonuc["cikis_kodu"]


if __name__ == "__main__":
    sys.exit(main())
