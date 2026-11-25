#!/usr/bin/env python3
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
oa-gizlilik — maske_harita.py  (Layer 0'ın İKİNCİ katmanı: TARAF VERİSİ TANIMA +
GERİ DÖNÜŞLÜ MASKELEME)

NEDEN VAR (anayasa m.10; Av.K. m.36; KVKK): bir sorgu dış araca (web araması, resmî
portal sorgusu) çıkmadan önce `gizlilik_tara.py` taranır; ama o süzgeç ad-soyad, adres
ve e-posta desenini tanımaz ve maskelemesi tek yönlüdür (numarasız etiket, eşleme
tablosu yok — metin yerelde eski hâline döndürülemez). Avukat içtihat ararken olayı
anlatmak zorundadır; kişi adlarını elle silmek zahmetli ve hataya açıktır. Bu motor
taraf verisini yer tutucuya çevirir ("[KİŞİ-1] ile [KURUM-1] arasındaki kira
sözleşmesi…"), haritayı YALNIZ yerelde tutar ve dönen cevabı yerelde geri açar.

MASKELEME ENGELİN YERİNE GEÇMEZ. Süzgecin yanında ikinci katmandır: maskeli metin
süreç içinde `gizlilik_tara.tara()`dan (strict) geçirilir; süzgeç hâlâ bulgu görüyorsa
"MASKEDEN SONRA KALAN BULGU: n" yazılır, çıkış 1 olur ve METİN YAZILMAZ (yalnız
`--yine-de-yaz` ile) — maske sahte güven vermesin. Motor DENETLER ve DÖNÜŞTÜRÜR; "bu
metin gönderilebilir" hükmü kurmaz. Hüküm avukatındır.

SINIFLAR ve yer tutucular (Türk yargı yazımına göre; liste örneklemdir, anayasa m.3):
  KİŞİ    (a) "Ad İkinciad SOYAD": 1–3 baş harfi büyük sözcük + 1–2 tamamı büyük sözcük;
          (b) unvan önekinden sonra gelen ad (Av., Dr., Prof. Dr., Doç. Dr., Uzm., Hâkim,
              Bilirkişi …) — unvan adın parçası değildir, yerinde kalır;
          (c) taraf bloğu etiketinden sonra gelen ad (DAVACI, DAVALI, VEKİLİ, MÜDAFİİ,
              SANIK, ŞÜPHELİ, MÜŞTEKİ, KATILAN, MAĞDUR, ALACAKLI, BORÇLU, TANIK, İHBAR
              OLUNAN, FERİ MÜDAHİL … + ":");
          (d) `--ad` ile verilen ve haritada kayıtlı adlar metnin HER yerinde: yazım
              farkıyla ve kesme işaretli ekle ("SOYAD'ın" → "[KİŞİ-1]'ın"); yalnız soyadı
              geçen yer — TAMAMI BÜYÜK yazılmışsa, kesmeli ek almışsa ya da önünde rol
              sözcüğü varsa — soyadı haritada tek kişiye aitse o kişiye bağlanır (birden çok
              kişiye aitse çıplak soyadı KENDİ yer tutucusunu alır: yanlış kişi açılmasın);
          (e) rol sözcüğü ardında tamamı büyük 2–4 sözcük ("sanık AD SOYAD'ın") ve rol /
              etiket ardında baş harfli ad ("A. SOYAD").
          GÜÇLÜ BAĞLAM: etiket, unvan kısaltması ya da rol sözcüğü ardındaki adda KİŞİ FRENİ
          UYGULANMAZ (soyadı "ALICI", "SAYIN", "PAZAR" olan taraf sızmasın); yalnız kurum /
          mahkeme / kanun adı, işlev sözcüğü ve çekimli eylem freni kalır.
          İKİ KANIT KADEMESİ: (d) bağlaması yalnız "güçlü" kayda tanınır. Yalnız BİÇİMDEN
          tanınan ad ("Senet SAHTEDİR" de bu biçimdedir) geçtiği yerde maskelenir ama
          soyadı tek başına / küçük harfli yazımı bağlanmaz: tek yanlış alarm bütün metne
          ve sonraki koşulara yayılmasın. İpucu görüldüğü an kayıt kalıcı olarak güçlenir.
  KURUM   "… A.Ş. / Anonim Şirketi / Ltd. Şti. / Limited Şirketi / Kooperatifi / Vakfı /
          Derneği" ile biten unvan. Kamu kurumları ve mahkemeler MASKELENMEZ.
  ADRES   "Adres:" etiketli satırın tamamı; etiketsiz parçada Mah., Sk./Sok., Cad., Blv.,
          No:, Kat:, Daire:/D:, "İlçe/İL" kalıplarından en az İKİ ayrı tür.
  TEL · EPOSTA · KEP (…kep.tr) · UETS (5-5-5 hane) · MERSİS (etiketli 16 hane) ·
  PLAKA (il kodu 01–81)
  IBAN    TR + 24 hane. mod-97 sağlaması TUTMAYAN biçim de maskelenir (OCR ile bozulmuş
          gerçek hesap boru hattından çıkmasın) ve raporda "sağlamasız" diye sayılır.
  TCKN    11 hane + sağlama (boşlukla bölünmüş yazım dahil); ETİKETLİ 11 hane sağlamasız da.
  VKN     10 hane + sağlama; ETİKETLİ ("Vergi No / VKN") 10 hane sağlama tutmasa da.
  DOSYA   yalnız ETİKETLİ kendi dosya numarası ("Dosya No:", "Esas No:", "Soruşturma No:",
          "Takip No:", "Değişik İş No:" … satırındaki yyyy/n).
  KİMLİK  nüfus bilgisi: ana / baba adı, doğum tarihi ve yeri, cilt / aile sıra / sıra no
          (etiketli ve "…'dan olma, … doğumlu, cilt …" anlatımı).
  SİCİL   etiketli sicil numarası ("Baro Sicil No:", "… sicil sayılı").
  TAPU    ada / parsel ("1234 ada 56 parsel", "Ada: … Parsel: …").
EMSAL KÜNYESİ MASKELENMEZ: "merci + E./K." atfı kamuya açıktır ve aramanın anahtarıdır;
karar başlığı biçimi (üst üç satırda YARGITAY / DANIŞTAY …, altında "ESAS NO :") dahil.
Girdide zaten bulunan yer tutuculara dokunulmaz; bu haritada OLMAYAN yer tutucunun numarası
yeni kayda verilmez (aynı yer tutucu iki ayrı değeri göstermesin).
TANIMA NORMALLEŞTİRİLMİŞ KOPYADA yapılır (NFC; bölünemez boşluk → boşluk; sıfır genişlikli
karakter silinir): gözle görünmeyen bu farklar deseni kırıp veriyi kaçırmasın. Çıktıda
maskelenmeyen metin BAYT BAYT aynı kalır.

CLI
    python maske_harita.py --maskele --girdi <dosya | -> [--cikti <dosya>] [--kok <kök>]
                           [--harita <yol>] [--ad "Ad SOYAD"]… [--yine-de-yaz] [--json]
    python maske_harita.py --geri-al --girdi <dosya | -> (--sorgu <maskeli sorgu dosyası> |
                           --tumunu-ac) [--cikti <dosya>] [--kok <kök>] [--harita <yol>] [--json]
    python maske_harita.py --tani    --girdi <dosya | -> [--kok <kök>] [--harita <yol>]
                           [--ad "Ad SOYAD"]… [--json]
  • Metin stdout'a (ya da `--cikti`ye), rapor stderr'e — stdout bir araca boru hattıyla
    verilebilsin. `--json` raporu JSON'a çevirir (maskele / geri-al: stderr; tani: stdout).
  • KALAN BULGU VARKEN METİN YAZILMAZ (ne stdout ne `--cikti`; harita da büyütülmez): hedef
    ortamda (PowerShell) boru hattı çıkış kodunu denetlemez. Kararı üstlenen `--yine-de-yaz`.
  • `--geri-al` YALNIZ GÖNDERİLEN SORGUDA geçen yer tutucuları açar (`--sorgu`): dönen metne
    eklenmiş başka bir yer tutucu, haritadaki başka kişinin verisini açtırmasın. Sorguda
    olmayan yer tutucu AYNEN kalır, "BEKLENMEYEN YER TUTUCU" diye sayılır (çıkış 1).
    Sorgusuz açmak yalnız `--tumunu-ac` ile ve raporda uyarıyla.
  • Harita: varsayılan `<kök>/_oa/gizlilik/maske-haritasi.json`. `<kök>/_oa` YOKSA
    oluşturulmaz (dava kökü değildir → çıkış 3); `--harita` açıkça verilirse oraya yazılır.
    Harita KALICIDIR: aynı kişi sonraki koşuda aynı yer tutucuyu alır. Yazım atomiktir.
  • Harita müvekkil verisidir: içeriği hiçbir çıktıya basılmaz (`--tani` yalnız "ilk 2
    karakter + …" gösterir); `--json`da asıl değer YER ALMAZ.
  • Çıkış: 0 = maskelendi / geri alındı, kalan bulgu yok (tani: bulgu yok) · 1 = kalan
    bulgu, çözülemeyen ya da beklenmeyen yer tutucu (tani: bulgu var) · 2 = argparse ·
    3 = denetlenemedi (girdi / sorgu okunamadı ya da boş, harita yeri yok, harita bozuk,
    süzgeç yüklenemedi). BOZUK HARİTANIN ÜZERİNE YAZILMAZ.

BİLİNEN SINIRLAR her raporda sayılır (bkz. KACABILIR_UYARISI). Aynı kişinin yazım farkı
(küçük harf, yalnız soyadı, satır sonuyla bölünmüş ad, görünmez karakter) aynı yer tutucuya
bağlandığı için geri açılışta haritadaki KAYITLI yazım döner; bayt bayt gidiş-dönüş kayıtlı
yazımla geçen yerde sağlanır ve fark raporda sayılır. Harita yazımı atomiktir ama dosya
kilidi yoktur: yazımdan hemen önce disk okunan baytlarla karşılaştırılır (eşzamanlı iki koşu
aynı numarayı dağıtmasın); bu pencereyi daraltır, kapatmaz.

Yalnız stdlib; ağ yok, alt süreç yok. `gizlilik_tara.py`ye dokunmaz, yalnız yükler.
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import argparse
import bisect
import importlib.util
import json
import os
import re
import sys
import tempfile
import unicodedata

SEMA = 1
SINIFLAR = ("KİŞİ", "KURUM", "ADRES", "TEL", "EPOSTA", "KEP", "UETS", "IBAN", "TCKN",
            "VKN", "MERSİS", "PLAKA", "DOSYA", "KİMLİK", "SİCİL", "TAPU")
UYARI_CUMLESI = "Ad tanıma eksiksiz değildir; dışarı göndermeden önce maskeli metni okuyun."
# Tanınamayan yazımlar "bilinen sınır" diye belgede kalmasın: HER raporda sayılır.
KACABILIR_UYARISI = (
    "KAÇABİLİR (motor tanımaz; elle bakın ya da adı --ad ile verin): yalnız baş harfleri büyük, "
    "unvansız ve etiketsiz \"Ad Soyad\"; \"Ad Bey / Hanım\" ve tek başına ön ad; eki (A.Ş., "
    "Ltd. Şti. …) olmayan ya da kısaltılmış şirket adı; web sitesi, alan adı ve sosyal medya "
    "hesabı; Latin dışı yazıyla yazılmış ad; başında 0 olmayan telefon; etiketsiz kendi dosya "
    "numarası; alt satıra taşan adres; nüfusa kayıtlı olunan yer; kart ve banka hesap numarası; "
    "tamamı büyük yazımda soyadı eylem gibi biten ad.")
HARITA_GORELI = ("_oa", "gizlilik", "maske-haritasi.json")
ARAC = "maske_harita.py"
CIZGI = "=" * 66

# ── Harf altyapısı ───────────────────────────────────────────────────────────
# NEDEN VAR: `str.upper()/lower()` i/İ/ı/I çiftini Türkçe kuralla çevirmez ("I".lower()
# "i" verir; "İ".lower() birleşik noktalı iki karakter üretir). Soyadı eşlemesi bu dört
# harfte sessizce kaçarsa aynı kişi iki ayrı yer tutucu alır. Harf sınıfları Latin
# yazısının tamamını kapsar: Türkçe dışı harfli ad ("…é", "…Í") desenden kaçmasın.


def _latin_harfler(olcut):
    return "".join(chr(k) for aralik in (range(0xC0, 0x250), range(0x1E00, 0x1F00))
                   for k in aralik if olcut(chr(k)))


_B = "A-Z" + _latin_harfler(str.isupper)
_K = "a-z" + _latin_harfler(str.islower)
_H = _B + _K
_KATLA = str.maketrans({"â": "a", "î": "i", "û": "u", "ı": "i"})
_ASCII = str.maketrans("ÇĞİÖŞÜÂÎÛ", "CGIOSUAIU")
# Göz ASCII karşılığından ayıramaz; kaynağa HAM yazılmaz (yazım aracı kaçışı bozabiliyor).
_KESME = "'" + chr(0x2019)                                   # düz ve tipografik kesme işareti
_TIRELER = "".join(chr(k) for k in (0x2010, 0x2011, 0x2012, 0x2013))
_UC_NOKTA = chr(0x2026)


def _tr_kucuk(s):
    return s.replace("İ", "i").replace("I", "ı").lower()


def _tr_buyuk(s):
    return s.replace("i", "İ").replace("ı", "I").upper()


def _anahtar(s):
    """Kişi kimliği anahtarı: yazım farkı (büyük/küçük, şapka, ı/i, boşluk) aynı kişiyi bölmesin."""
    return " ".join(_tr_kucuk(s).translate(_KATLA).split())


def _katli(s):
    """`_ad_deseni` ile AYNI katlama (harf sayısı korunur): hızlı ön eleme için."""
    return _tr_kucuk(s).translate(_KATLA)


def _buyuk_mu(s):
    """Tamamı büyük harfli sözcük (yargı yazımında soyadı biçimi)."""
    return len(s) >= 2 and s == _tr_buyuk(s) and any(c.isalpha() for c in s)


def _buyuk_basli(s):
    return all(t[0].isalpha() and t[0] == _tr_buyuk(t[0]) for t in s.split())


def _sesli_var(b):
    """Sesli harf taşıyor mu (aksanlı harf tabanına indirgenir)?"""
    for ch in b:
        if unicodedata.normalize("NFD", ch)[0] in "AEIOUaeiouıØøÆæŒœ":
            return True
    return False


# ── EŞLEŞTİRME KOPYASI ───────────────────────────────────────────────────────
# NEDEN VAR (karşı görüş turu 2026-11-24): "Ad" + bölünemez boşluk + "SOYAD", ayrışık (NFD)
# yazılmış "Ö", içine sıfır genişlikli boşluk girmiş kimlik numarası gözle normal görünür
# ama deseni kırar — veri ÇIKIŞ 0 ile kaçıyordu. Tanıma bu kopyada yapılır; her kopya
# karakteri özgün metindeki yerine geri eşlenir, çıktı özgün metinden kurulur.

def _ozel_karakter_deseni():
    araliklar = ((0xA0, 0xA0), (0xAD, 0xAD), (0x307, 0x307), (0x600, 0x605), (0x61C, 0x61C),
                 (0x6DD, 0x6DD), (0x70F, 0x70F), (0x1680, 0x1680), (0x180E, 0x180E),
                 (0x2000, 0x200F), (0x202A, 0x202F), (0x205F, 0x2064), (0x2066, 0x206F),
                 (0x3000, 0x3000), (0xFEFF, 0xFEFF), (0xFFF9, 0xFFFB))
    return re.compile("[" + "".join("%s-%s" % (chr(a), chr(b)) for a, b in araliklar) + "]")


_OZEL_KARAKTER = _ozel_karakter_deseni()


class _Metin:
    """Özgün metin + tanıma kopyası + kopyadan özgüne konum eşlemesi."""

    def __init__(self, ozgun):
        self.ozgun = ozgun
        self._bas_idx = self._son_idx = None
        if ozgun.isascii() or (unicodedata.is_normalized("NFC", ozgun)
                               and not _OZEL_KARAKTER.search(ozgun)):
            self.n = ozgun                      # olağan durum: kopya özgünün kendisidir
        else:
            self.n = self._kopya_kur(ozgun)
        self._katli = None
        self._satir_baslari = None

    def _kopya_kur(self, ozgun):
        kopya, bas_idx, son_idx = [], [], []
        i, uzunluk = 0, len(ozgun)
        while i < uzunluk:
            ch = ozgun[i]
            j = i + 1
            while j < uzunluk and unicodedata.combining(ozgun[j]):
                j += 1
            if j == i + 1:
                kategori = unicodedata.category(ch) if ord(ch) > 0x7F else ""
                if kategori == "Cf":
                    i = j                       # sıfır genişlikli / yön denetimi: kopyada yok
                    continue
                parca = " " if kategori == "Zs" else (
                    unicodedata.normalize("NFC", ch) if kategori else ch)
            else:
                parca = unicodedata.normalize("NFC", ozgun[i:j])
                if parca == "i" + chr(0x307):   # "İ".lower() artığı
                    parca = "i"
            for c in parca:
                kopya.append(c)
                bas_idx.append(i)
                son_idx.append(j)
            i = j
        self._bas_idx, self._son_idx = bas_idx, son_idx
        return "".join(kopya)

    def obas(self, i):
        return i if self._bas_idx is None else self._bas_idx[i]

    def oson(self, i):
        """Kopyadaki [.., i) aralığının özgün metindeki bitişi."""
        return i if self._son_idx is None else self._son_idx[i - 1]

    @property
    def katli(self):
        if self._katli is None:
            self._katli = _katli(self.n)
        return self._katli

    def satir(self, ozgun_konum):
        """1 tabanlı satır numarası. Satır başları BİR KEZ çıkarılır: her bulgu için metni
        baştan saymak büyük girdide karesel maliyetti (ölçüm: 740 KB girdi 46 sn)."""
        if self._satir_baslari is None:
            self._satir_baslari = [m.end() for m in re.finditer("\n", self.ozgun)]
        return bisect.bisect_right(self._satir_baslari, ozgun_konum) + 1


# ── YANLIŞ ALARM FRENİ ───────────────────────────────────────────────────────
# NEDEN VAR: "Ad SOYAD" biçimi (baş harfi büyük sözcük + tamamı büyük sözcük) Türk hukuk
# metninde yalnız kişi adında görülmez: "Türk Borçlar KANUNU", "Asliye Hukuk MAHKEMESİ",
# "Davalı KESİNLİKLE…". Fren olmadan harita çöp kayıtla dolar ve o çöp sonraki her koşuda
# metnin her yerinde aranır. Listeler ÖRNEKLEMDİR (anayasa m.3).
#
# İKİ AYRI FREN (karşı görüş turu): KATI fren ad OLAMAYACAK sözcüktür (kurum / mahkeme /
# kanun / belge adı, kanun kısaltması, işlev sözcüğü, iyelik ekli rol, çekimli eylem) ve her
# bağlamda geçerlidir. KİŞİ freni ise ad DA olabilen sözcüktür (ALICI, SAYIN, YALNIZ, PAZAR,
# Hakim): yalnız bağlamsız "Ad SOYAD" biçiminde uygulanır; etiket, unvan kısaltması ya da rol
# sözcüğü ardında UYGULANMAZ — uygulanınca taraf adı çıkış 0 ile maskesiz kalıyordu.
_FREN_KURUMSAL = frozenset("""
MAHKEME MAHKEMESİ MAHKEMESİNE MAHKEMESİNİN MAHKEMESİNDE MAHKEMELERİ MAHKEMECE MAHKEMENİZCE
DAİRE DAİRESİ DAİRESİNE DAİRESİNİN DAİRESİNDE KURUL KURULU KURULUNA KURULUNUN HEYET HEYETİ
BAŞKANLIĞI BAŞKANLIĞINA BAŞSAVCILIĞI BAŞSAVCILIĞINA SAVCILIĞI SAVCILIĞINA MÜDÜRLÜĞÜ MÜDÜRLÜĞÜNE
MÜDÜRLÜK BAKANLIĞI BAKANLIĞINA KURUM KURUMU KURUMUNA BELEDİYE BELEDİYESİ BÜYÜKŞEHİR VALİLİĞİ
KAYMAKAMLIĞI ÜNİVERSİTESİ FAKÜLTESİ REKTÖRLÜĞÜ DEKANLIĞI BARO BAROSU BAROLAR ODASI BİRLİĞİ
SENDİKASI HÂKİMLİĞİ HAKİMLİĞİ NOTERLİĞİ KOMİSYON KOMİSYONU NÖBETÇİ
İCRA İFLAS ADLİYE ADLİYESİ ASLİYE SULH AĞIR HUKUK CEZA TİCARET İŞ AİLE TÜKETİCİ KADASTRO İDARE
İDARİ VERGİ BÖLGE İSTİNAF TEMYİZ YARGITAY DANIŞTAY SAYIŞTAY ANAYASA CUMHURİYET
CUMHURİYETİ TÜRKİYE DEVLETİ HAZİNE HAZİNESİ MALİYE SOSYAL GÜVENLİK KAMU GENEL
KANUN KANUNU KANUNUN KANUNUNUN YÖNETMELİK YÖNETMELİĞİ TÜZÜK TÜZÜĞÜ TEBLİĞ TEBLİĞİ GENELGE
GENELGESİ SÖZLEŞME SÖZLEŞMESİ DİLEKÇE DİLEKÇESİ DAVA DAVASI KARAR KARARI HÜKÜM RAPOR RAPORU
TUTANAK TUTANAĞI BEYAN BEYANI İFADE İFADESİ MADDE MADDESİ FIKRA BENT ŞUBE ŞUBESİ MERKEZ MERKEZİ
HASTANE HASTANESİ OKUL OKULU LİSESİ BANKA BANKASI SİGORTA HOLDİNG ŞİRKET ŞİRKETİ
MAHALLE MAHALLESİ SOKAK SOKAĞI CADDE CADDESİ BULVAR BULVARI APARTMANI SİTESİ İLİ İLÇE İLÇESİ KÖYÜ
ÜCRET ÜCRETİ TARİFE TARİFESİ ASGARİ VEKÂLET VEKALET VEKÂLETNAME VEKALETNAME
PLAN PLANI LİSTE LİSTESİ TABLO TABLOSU ÇİZELGE ÇİZELGESİ FORM FORMU ŞABLON ŞABLONU KAYIT KAYDI
BELGE BELGESİ EVRAK EVRAKI YAZI YAZISI TESPİT TESPİTİ İNCELEME İNCELEMESİ SORGU SORGUSU
""".split())

# Kanun ve yüksek mahkeme kısaltmaları (sesli harfi olmayanlar ayrıca yapıdan frenlenir).
_FREN_KISALTMA = frozenset("""
HMK TBK CMK İİK TCK TMK TTK İYUK HUMK BK MK AYM AİHM AİHS HGK CGK İBK BAM BİM KVKK SGK UYAP
UETS KEP TCKN VKN IBAN KDV TL HD CD KHK OHAL TÜFE ÜFE TBMM HSK
""".split())

# İşlev sözcükleri (bağlaç, zarf, edat, yüklem): hiçbir bağlamda ad olamaz.
_FREN_ISLEV = frozenset("""
VE VEYA İLE İÇİN AMA ANCAK FAKAT AYRICA ZİRA ÇÜNKÜ BU ŞU BİR HER HİÇ HİÇBİR ASLA KESİNLİKLE
AÇIKÇA MUTLAKA DERHAL ÖZELLİKLE DEĞİL DEĞİLDİR YOKTUR VARDIR OLARAK EVET HAYIR YALNIZCA SADECE
TAMAMEN ZORUNLUDUR YASAKTIR ŞARTTIR GEREKİR DAİMA KESİNDİR AYNEN BİZZAT RESEN KISMEN
GEÇERSİZDİR AÇIKTIR ÖNEMLE AYKIRIDIR ASIL HAKKINDA GÖRE KADAR DAHİ BİLE GİBİ ÜZERE DOLAYI RAĞMEN
""".split())

# İyelik / hâl eki almış rol sözcükleri: adın ÖNÜNDE durur ("eşi …", "vekili Av. …") ama
# kendisi ad olamaz.
_FREN_IYELIK = frozenset("""
VEKİLİ VEKİLLERİ MÜDAFİİ HÂKİMİ HAKİMİ SAVCISI KÂTİBİ BAŞKANI ÜYESİ MÜDÜRÜ YETKİLİSİ TEMSİLCİSİ
ORTAĞI SAHİBİ MALİKİ ZİLYEDİ SÜRÜCÜSÜ İŞLETENİ ÇALIŞANI MEMURU GÖREVLİSİ MİRASÇISI KİRACISI
ALACAKLISI BORÇLUSU AVUKATI DOKTORU EŞİ OĞLU KIZI BABASI ANNESİ KARDEŞİ DAVACININ DAVACIYA
DAVALININ DAVALIYA SANIĞIN ŞÜPHELİNİN MÜVEKKİLİM MÜVEKKİLİMİZ MÜVEKKİLE MÜVEKKİLİN ŞİRKETİN
DAVACILAR DAVALILAR SANIKLAR TARAFLAR
""".split())

_FREN_ROL = _FREN_IYELIK | frozenset("""
DAVACI DAVALI VEKİL MÜDAFİ SANIK ŞÜPHELİ MÜŞTEKİ KATILAN MAĞDUR ALACAKLI BORÇLU TANIK İHBAR
OLUNAN FERİ MÜDAHİL MÜVEKKİL KARŞI TARAF HÂKİM HAKİM SAVCI BİLİRKİŞİ KÂTİP KATİP AVUKAT NOTER
ARABULUCU BAŞKAN ÜYE BEY HANIM SAYIN KİRACI KİRALAYAN İŞÇİ İŞVEREN SATICI ALICI YÜKLENİCİ
SİGORTACI SİGORTALI MURİS MİRASÇI VASİ KEFİL ŞİKAYETÇİ ŞİKÂYETÇİ BAŞVURUCU DIŞI MERHUM
MÜTEVEFFA BAY BAYAN
""".split())

# Rol sözcüğü olduğu hâlde ad ya da soyadı da olabilenler: soyadı konumunda fren sayılmaz;
# önünde BAŞKA bir rol sözcüğü varsa ön ad sayılır ("Davacı Hakim SOYAD").
_ROL_AD_OLABILEN = frozenset(("BAŞKAN", "BAY", "BEY", "SAVCI", "TANIK", "HAKİM", "HÂKİM", "İŞÇİ"))

# Hemen ardından TAMAMI BÜYÜK ad gelebilen rol sözcükleri ("sanık AD SOYAD'ın", tutanakta
# "DAVALI AD SOYAD GELMEDİ"). Dar tutulur: tamamı büyük başlıklar ad sanılmasın.
_ROL_TETIK = frozenset("""
DAVACI DAVALI SANIK ŞÜPHELİ MÜŞTEKİ KATILAN MAĞDUR ALACAKLI BORÇLU TANIK MÜVEKKİL MÜDAHİL
KİRACI KİRALAYAN İŞÇİ İŞVEREN SATICI ALICI MURİS MİRASÇI VASİ KEFİL ŞİKAYETÇİ ŞİKÂYETÇİ
BAŞVURUCU BİLİRKİŞİ VEKİLİ MÜDAFİİ HÂKİM HAKİM SAVCI SAVCISI EŞİ OĞLU KIZI BABASI ANNESİ
KARDEŞİ MERHUM MÜTEVEFFA YETKİLİSİ MÜDÜRÜ TEMSİLCİSİ ORTAĞI SAHİBİ MALİKİ SÜRÜCÜSÜ
""".split())

# Kişi freni: başlık / vurgu / takvim sözcükleri. Bir kısmı soyadı da olabilir (PAZAR, YALNIZ,
# KESİN …) — bu yüzden KATI değildir. Frende BİLEREK bulunmayanlar: kişi adı da olan ay ve gün
# adları (Ocak, Nisan, Eylül, Kasım, Cuma) ile sık soyadları (Türk, Özel, Açık, Doğru, Tek,
# Gün, Ay, Yüksek …); takvim / sıfat kullanımı çoğu zaman yanındaki sözcükle frenlenir
# ("Kasım AYI", "Cuma GÜNÜ").
_FREN_SOZ = frozenset("""
AÇIKLAMA AÇIKLAMALAR SONUÇ İSTEM TALEP TALEBİ TALEPLER NETİCE HUKUKİ HUKUKÎ NEDEN NEDENLER
SEBEP SEBEPLER DELİL DELİLLER KONU KONUSU OLAY OLAYLAR ÖZET ÖZETİ EK EKLER EKİ GEREKÇE
GEREKÇELİ İDDİA SAVUNMA CEVAP CEVAPLAR İTİRAZ İTİRAZLAR BAŞVURU DEĞERİ ESAS DOSYA TARİH TARİHİ
TARİHLİ NO SAYI SAYILI KABUL RET REDDİ İPTAL İPTALİ TEDBİR İHTİYATİ ACELE SÜRELİ DURUŞMA
DURUŞMALI TUTUKLU GİZLİ ÖNEMLİ DİKKAT NOT UYARI ÖNCE SONRA YALNIZ TAMAMI HEPSİ ZORUNLU YASAK
ŞART GEREKLİ KESİN ALEYHE LEHE KISMİ TAM EKSİK HATALI YANLIŞ GEÇERLİ GEÇERSİZ AYKIRI
AYI AYINDA AYLIK GÜNÜ GÜNÜNDE GÜNLÜK YIL YILI YILINDA HAFTA SAAT
ŞUBAT MART MAYIS HAZİRAN TEMMUZ AĞUSTOS EKİM ARALIK
PAZARTESİ SALI ÇARŞAMBA PERŞEMBE CUMARTESİ PAZAR
""".split())

# Yalnız baş harfi büyük yazımda fren: cümle başı sözcükleri. Tamamı büyük yazımı soyadı
# olabilenler (ör. TÜRK) bu yüzden ayrı tutulur.
_FREN_YALNIZ_ILK = frozenset("""
TÜRK DÜN BUGÜN YARIN SONRA ÖNCE DAHA SOMUT YUKARIDA AŞAĞIDA NİTEKİM OYSA OYSAKİ HALBUKİ YİNE
HATTA DOLAYISIYLA BÖYLECE BÖYLE ÖYLE AYNI DİĞER İLGİLİ ANILAN SÖZ İŞBU BUNA BUNUN BUNDAN BUNLAR
ŞÖYLE ZATEN EĞER ŞAYET KALDI NASIL KİM HANGİ TÜM BÜTÜN BAZI İLK SON BİRİNCİ İKİNCİ ÜÇÜNCÜ
TARAFIMIZCA TARAFIMIZA DOSYADA DOSYAYI DOSYAYA OLAYDA SONUÇTA ÖZETLE KISACA DAVADA DAVAYA
KARARDA KARARIN KARARA EKTE EKLİ YAPILAN ALINAN VERİLEN SUNULAN ÖTE BUNUNLA BÖYLELİKLE
ÖNCELİKLE GERÇEKTEN KEZA ÜSTELİK DAHASI BİLİNDİĞİ GÖRÜLDÜĞÜ ANLAŞILDIĞI BELİRTMEK HERHANGİ
BİRÇOK ÇOĞU LAKİN HEM ARTIK HENÜZ HALEN HÂLEN ŞİMDİ GEÇEN GELECEK İŞTE ELBETTE
KUŞKUSUZ ŞÜPHESİZ MUHTEMELEN BELKİ
""".split())

# Cümle başında kısaltmanın önüne gelen sıfatlar ("Yeni …", "Mülga …"): yalnız KİŞİ taramasında
# fren. Kurum unvanında ve mahalle adında sözcüğün kendisi adın parçası olabilir ("Yeni Mah.").
_FREN_SIFAT_ILK = frozenset("YENİ ESKİ MÜLGA MEVCUT GÜNCEL BÜYÜK KÜÇÜK RESMİ RESMÎ".split())

_EKLI_RE = re.compile(r"(?:n[ıiuü]n|[ıiuü]z[ıiuü]n)$")
# Çekimli eylem sonu taşıyan büyük sözcük ("ÖDENMİŞTİR", "YAPILMAKTADIR") soyadı olamaz: katı fren.
_EYLEM_SON = re.compile(r"(?:M[Iİ]ŞT[Iİ]R|M[UÜ]ŞT[UÜ]R|MAKTADIR|MEKTED[İI]R|ACAKTIR|ECEKT[İI]R|"
                        r"MALIDIR|MEL[İI]D[İI]R)$")
# Koşaç (-DIR / -TIR) vurgulu yüklemin de sonudur ("SAHTEDİR", "HAKSIZDIR") ama soyadı da böyle
# bitebilir: fren DEĞİL; yalnız "özel ad gibi kullanılmış" ipucunu geçersiz kılar.
_KOSAC_SON = re.compile(r"(?:D[Iİ]R|D[UÜ]R|T[Iİ]R|T[UÜ]R)$")
# Tutanak eylemi ("GELDİ", "GELMEDİ", "DİNLENDİ", "SORULDU"): tamamı büyük satırda adın bittiği yer.
_EYLEM_GIBI_RE = re.compile(r"(?:M[AE]D[Iİ]|ND[Iİ]|ND[UÜ]|LD[Iİ]|LD[UÜ]|TT[Iİ]|TT[UÜ]|[AE]D[Iİ]|"
                            r"M[Iİ]Ş|M[UÜ]Ş|[Iİ]YOR|[UÜ]YOR|ACAK|ECEK)$")
# Çekim eki almış tamamı büyük cins ad ("BEYANINDA", "SAVUNMASININ", "RAPORUNA", "CEVAPLARI").
_EKLI_BUYUK_RE = re.compile(r"(?:[IİUÜ]N[IİUÜ]N|[AE]N[Iİ]N|L[AE]R[Iİ]N|M[AE]S[Iİ]|L[AE]R[Iİ]|"
                            r"[IİUÜ]N[AE]|[IİUÜ]ND[AE]|[IİUÜ]ND[AE]N|[IİUÜ]M[IİUÜ]Z)$")


def _ekli_mi(sozcuk):
    """Tamlayan eki almış baş harfi büyük sözcük ("Davalının", "Mahkemenizin") ad değildir."""
    return len(sozcuk) >= 6 and not _buyuk_mu(sozcuk) and bool(_EKLI_RE.search(sozcuk))


def _eylem_gibi(sozcuk):
    return len(sozcuk) >= 5 and bool(_EYLEM_GIBI_RE.search(sozcuk) or _EYLEM_SON.search(sozcuk))


def _ekli_buyuk(sozcuk):
    return len(sozcuk) >= 7 and bool(_EKLI_BUYUK_RE.search(sozcuk))


def _kurumsal_mi(sozcuk):
    return _tr_buyuk(sozcuk) in _FREN_KURUMSAL


def _kati_fren(sozcuk):
    """Ad OLAMAYACAK sözcük: her bağlamda geçerlidir (güçlü bağlam dahil)."""
    b = _tr_buyuk(sozcuk)
    if b in _FREN_KURUMSAL or b in _FREN_KISALTMA or b in _FREN_ISLEV or b in _FREN_IYELIK:
        return True
    if sozcuk != b:
        return False
    # Sesli harfi olmayan büyük sözcük kısaltmadır (HMK, TBK, HGK…): soyadı sessiz dizisi olmaz.
    return not _sesli_var(b) or bool(_EYLEM_SON.search(b))


def _kisi_freni(sozcuk, soyad_konumu=False):
    """Ad DA olabilen ama çoğu zaman olmayan sözcük: güçlü bağlamda UYGULANMAZ."""
    b = _tr_buyuk(sozcuk)
    if b in _FREN_SOZ:
        return True
    if b in _FREN_ROL:
        return not (soyad_konumu and b in _ROL_AD_OLABILEN)
    if sozcuk != b:
        return b in _FREN_YALNIZ_ILK or b in _FREN_SIFAT_ILK or _ekli_mi(sozcuk)
    return False


def _fren_mi(sozcuk, soyad_konumu=False):
    return _kati_fren(sozcuk) or _kisi_freni(sozcuk, soyad_konumu)


def _sifat_mi(sozcuk):
    """Kurum unvanının / adres adının önünde durup ONA AİT OLMAYAN sözcük ("Davalı", "Ancak")."""
    b = _tr_buyuk(sozcuk)
    return (b in _FREN_ROL or b in _FREN_ISLEV or b in _FREN_YALNIZ_ILK or _ekli_mi(sozcuk))


# ── HARİTA ───────────────────────────────────────────────────────────────────

class HaritaHatasi(Exception):
    """Harita okunamıyor ya da sözleşmeye uymuyor — üzerine YAZILMAZ (veri kaybı yasağı)."""


class SuzgecYok(Exception):
    """`gizlilik_tara.py` yüklenemedi: kimlik sağlaması ve öz denetim yapılamaz (fail-closed)."""


class _Denetlenemedi(Exception):
    """Çıkış 3: iş yapılamadı; hiçbir metin basılmaz."""


class Harita:
    """Yer tutucu ↔ asıl değer eşlemesi (bellekte). Kalıcılık `oku` / `json_bayt` iledir."""

    def __init__(self):
        self.kayitlar = []
        self._anahtar_dizini = {}
        self._no_dizini = {}
        self._sinif_dizini = {}   # sınıf → kayıtlar (kişi taraması her eşleşmede bütün haritayı gezmesin)
        self._son_no = {}
        self.yeni = 0             # bu koşuda eklenen kayıt
        self.degisti = False      # mevcut kayıt güncellendi (kanıt yükseldi) — diske yazılmalı
        self.surum = 0            # her ekleme / güncellemede artar (geçiş döngüleri izler)

    @staticmethod
    def _sinif_anahtari(sinif, deger):
        if sinif == "KİŞİ":
            return _anahtar(deger)
        if sinif == "KURUM":
            # "A.Ş." / "A.Ş" / "AŞ" aynı kurumdur: nokta ve boşluk kimliği bölmesin.
            return _anahtar(deger).replace(" ", "").replace(".", "")
        # Diğer sınıflarda anahtar yazımın KENDİSİDİR: bayt bayt geri açılış korunur.
        return deger

    def _kaydet(self, kayit):
        self.kayitlar.append(kayit)
        self._anahtar_dizini[(kayit["sinif"], self._sinif_anahtari(kayit["sinif"], kayit["deger"]))] = kayit
        self._no_dizini[(kayit["sinif"], kayit["no"])] = kayit
        self._sinif_dizini.setdefault(kayit["sinif"], []).append(kayit)
        self._son_no[kayit["sinif"]] = max(self._son_no.get(kayit["sinif"], 0), kayit["no"])

    def bul(self, sinif, deger):
        return self._anahtar_dizini.get((sinif, self._sinif_anahtari(sinif, deger)))

    def coz(self, sinif, no):
        return self._no_dizini.get((sinif, no))

    def sinif_kayitlari(self, sinif):
        return list(self._sinif_dizini.get(sinif, ()))

    def ekle(self, sinif, deger, **ek):
        """Bul ya da ekle: aynı değer aynı yer tutucuyu alır, yenisi sıradaki numarayı."""
        kayit = self.bul(sinif, deger)
        if kayit is not None:
            return kayit
        no = self._son_no.get(sinif, 0) + 1
        kayit = {"sinif": sinif, "no": no, "yer_tutucu": "[%s-%d]" % (sinif, no), "deger": deger}
        kayit.update(ek)
        self._kaydet(kayit)
        self.yeni += 1
        self.surum += 1
        return kayit

    def numara_ayir(self, sinif, no):
        """Girdide, bu haritada OLMAYAN bir yer tutucu var (başka kökün haritasıyla maskelenmiş
        metin): o numara yeni kayda verilmez. Verilirse aynı yer tutucu iki ayrı değeri
        gösterir ve geri açılış yabancı yer tutucuya da bizim değeri yazar."""
        self._son_no[sinif] = max(self._son_no.get(sinif, 0), no)

    def guclendir(self, kayit, acik=False):
        """Biçimden tanınan kişi için bağımsız ipucu görüldü: kayıt "güçlü" olur (kalıcı)."""
        if kayit.get("kanit") != "guclu":
            kayit["kanit"] = "guclu"
            self.degisti = True
            self.surum += 1
        if acik and not kayit.get("acik"):
            kayit["acik"] = True
            self.degisti = True
            self.surum += 1

    @classmethod
    def oku(cls, yol):
        """(Harita, ham_bayt). Her sapma HaritaHatasi'dir: yarım okunan harita "boş" sayılırsa
        numaralar baştan dağıtılır ve aynı yer tutucu iki ayrı kişiyi gösterir."""
        try:
            with open(yol, "rb") as f:
                ham = f.read()
        except OSError as e:
            raise HaritaHatasi("harita okunamadı (%s)" % type(e).__name__)
        try:
            veri = json.loads(ham.decode("utf-8"))
        except (UnicodeDecodeError, ValueError):
            raise HaritaHatasi("harita JSON olarak çözülemedi")
        if not isinstance(veri, dict) or veri.get("sema") != SEMA or not isinstance(veri.get("kayitlar"), list):
            raise HaritaHatasi("harita şeması tanınmıyor (beklenen sema=%d)" % SEMA)
        h = cls()
        for k in veri["kayitlar"]:
            if not isinstance(k, dict):
                raise HaritaHatasi("harita kaydı sözlük değil")
            sinif, no, deger = k.get("sinif"), k.get("no"), k.get("deger")
            if (sinif not in SINIFLAR or type(no) is not int or no < 1
                    or not isinstance(deger, str) or not deger.strip()):
                raise HaritaHatasi("harita kaydı eksik ya da geçersiz")
            yer_tutucu = "[%s-%d]" % (sinif, no)
            if k.get("yer_tutucu", yer_tutucu) != yer_tutucu:
                raise HaritaHatasi("harita kaydında yer tutucu ile sınıf/numara tutarsız")
            if h.coz(sinif, no) is not None or h.bul(sinif, deger) is not None:
                raise HaritaHatasi("haritada yinelenen kayıt")
            kayit = {"sinif": sinif, "no": no, "yer_tutucu": yer_tutucu, "deger": deger}
            if sinif == "KİŞİ":
                soyad = k.get("soyad")
                kayit["soyad"] = soyad if isinstance(soyad, str) else _soyad_cikar(deger)
                # Alan yoksa "güçlü" sayılır: belirsizlikte daha çok maskeleyen yön.
                kayit["kanit"] = "bicim" if k.get("kanit") == "bicim" else "guclu"
                if k.get("acik") is True:
                    kayit["acik"] = True
            h._kaydet(kayit)
        return h, ham

    def json_bayt(self):
        veri = {
            "sema": SEMA,
            "uyari": "Bu dosya müvekkil verisidir (Av.K. m.36, KVKK): yerelde kalır, dış araca "
                     "gönderilmez, depoya girmez. Elle düzenlemeyin; silinirse maskeli metinler "
                     "geri açılamaz.",
            "kayitlar": self.kayitlar,
        }
        return (json.dumps(veri, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


_HER_HALDE = object()


def atomik_yaz(yol, veri, beklenen_ham=_HER_HALDE):
    """Aynı dizinde geçici dosya + `os.replace`. `beklenen_ham` verilirse (None = "dosya
    yok") diskteki baytlar onunla AYNI değilse YAZMAZ ve False döner.

    NEDEN VAR: iki koşu aynı haritayı okuyup ikisi de "sıradaki numarayı" dağıtırsa, sonra
    yazan öncekinin kaydını siler ve aynı yer tutucu iki ayrı kişiyi gösterir — yanlış ad
    geri açılır. Karşılaştırma ile `replace` arasında küçük bir yarış penceresi KALIR
    (dosya kilidi değildir); pencereyi kapatmaz, daraltır."""
    if beklenen_ham is not _HER_HALDE:
        try:
            with open(yol, "rb") as f:
                mevcut = f.read()
        except FileNotFoundError:
            mevcut = None
        if mevcut != beklenen_ham:
            return False
    dizin = os.path.dirname(os.path.abspath(yol))
    fd, gecici = tempfile.mkstemp(prefix=".maske-", suffix=".tmp", dir=dizin)
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(veri)
            f.flush()
            os.fsync(f.fileno())
        os.replace(gecici, yol)
    except BaseException:
        try:
            os.unlink(gecici)
        except OSError:
            pass
        raise
    return True


# ── SÜZGEÇ (gizlilik_tara.py) — süreç içi, benzersiz adla ────────────────────
_GIZ = None


def _gizlilik_modulu():
    """Kardeş `gizlilik_tara.py`: TCKN / IBAN sağlaması ve öz denetim ORADAN gelir (tek kaynak;
    algoritma kopyalanmaz). Yüklenemezse SuzgecYok — maskeleme yarım yapılmaz."""
    global _GIZ
    if _GIZ is not None:
        return _GIZ
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gizlilik_tara.py")
    try:
        spec = importlib.util.spec_from_file_location("_oa_maske_harita_gizlilik", yol)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except Exception as e:
        raise SuzgecYok("gizlilik_tara.py yüklenemedi (%s)" % type(e).__name__)
    for ad in ("tara", "tckn_gecerli", "iban_gecerli"):
        if not callable(getattr(mod, ad, None)):
            raise SuzgecYok("gizlilik_tara.py beklenen işlevi taşımıyor (%s)" % ad)
    _GIZ = mod
    return mod


def vkn_gecerli(s):
    """Vergi kimlik numarası (10 hane) sağlaması.

    Algoritma: ilk 9 hanenin her biri için t = (hane + 9 - i) mod 10 (i: 0..8);
    v = (t * 2^(9-i)) mod 9, t sıfır değilken v = 0 çıkarsa v = 9; toplam = v'lerin toplamı;
    10. hane = (10 - toplam mod 10) mod 10.

    KAYNAK ve SINIR: Gelir İdaresi'nin algoritmayı açıklayan yayımlanmış resmî metni bu
    çalışmada BULUNAMADI. Formül, yaygın açık kaynak uygulamalarda aynen geçen biçimdir ve
    kamuya açık dört örnek numarayla çapraz sınandı (2026-11-24; dördü de tuttu, rastgele
    dizide geçme oranı ~%10). Bu yüzden motor ETİKETLİ ("Vergi No / VKN") 10 haneyi sağlama
    tutmasa da maskeler; sağlama yalnız ETİKETSİZ 10 haneyi sınıflamak için kullanılır."""
    s = str(s)
    if len(s) != 10 or any(c not in "0123456789" for c in s):
        return False
    toplam = 0
    for i in range(9):
        t = (int(s[i]) + 9 - i) % 10
        v = (t * (2 ** (9 - i))) % 9
        if t != 0 and v == 0:
            v = 9
        toplam += v
    return (10 - toplam % 10) % 10 == int(s[9])


# ── TANIYICI DESENLERİ ───────────────────────────────────────────────────────
_D = {"B": _B, "K": _K, "H": _H, "KS": _KESME, "T": r"\-" + _TIRELER}

# Yer tutucu: geri alırken dış aracın bozduğu yazım ([Kişi-1], [KISI-1], [kişi - 1]) da tanınır.
_YT_RE = re.compile(r"\[([%(H)s]{2,7})[ \t]?[%(T)s][ \t]?(\d{1,6})\]" % _D)


def _sinif_katla(s):
    return _tr_buyuk(s).translate(_ASCII)


_SINIF_COZ = {_sinif_katla(s): s for s in SINIFLAR}
TUMUNU_AC = "tumunu-ac"       # geri_al_metin kapsamı: haritadaki her yer tutucu (avukat kararı)


def _yer_tutuculari(metin):
    """Metindeki BİZE AİT yer tutucular: [(sınıf, no, bas, son)]. "[EK-1]" gibi sınıfı bize ait
    olmayan köşeli ifade yer tutucu değildir."""
    bulunan = []
    for m in _YT_RE.finditer(metin):
        sinif = _SINIF_COZ.get(_sinif_katla(m.group(1)))
        if sinif is not None:
            bulunan.append((sinif, int(m.group(2)), m.start(), m.end()))
    return bulunan


def yer_tutucu_kumesi(metin):
    """Gönderilen (maskeli) sorguda geçen yer tutucular: {(sınıf, no)} — geri almanın kapsamı."""
    return {(sinif, no) for sinif, no, _bas, _son in _yer_tutuculari(metin)}


_SATIR = re.compile(r"[^\r\n]+")
_AD_TEK = r"[%(B)s][%(H)s]+" % _D
_TARIH = r"(?:\d{1,2}[./\-]\d{1,2}[./\-](?:19|20)\d{2}|(?:19|20)\d{2})"

# Son etiket yalnız harf: "paket@1.2.3" gibi sürüm yazımı e-posta sanılmasın.
_EPOSTA = re.compile(r"(?<![\w.+\-])[\w.+\-]+@[\w\-]+(?:\.[\w\-]+)*\.[^\W\d_]{2,}(?![\w\-])")
_IBAN = re.compile(r"(?<![\w])[Tt][Rr][ \t]?\d{2}(?:[ \t.\-]?\d{4}){5}[ \t.\-]?\d{2}(?!\d)")
_UETS = re.compile(r"(?<![\w\-])\d{5}-\d{5}-\d{5}(?![\w\-])")
_MERSIS = re.compile(
    r"(?<![\w])(?i:MERS[İIiı]S)(?:[ \t]+(?i:NO|NUMARAS[Iıİi]))?\.?[ \t]*[:.]?[ \t]*"
    r"(\d{4}[ \t\-]?\d{4}[ \t\-]?\d{4}[ \t\-]?\d{4})(?!\d)")
# TCKN: bitişik ya da boşlukla bölünmüş 11 hane ("100 000 001 46"); yalnız sağlaması tutan.
_TCKN = re.compile(r"(?<![\w])[1-9](?:[ ]?\d){10}(?![ ]?\d)(?![\w])")
_TCKN_ETIKETLI = re.compile(
    r"(?<![\w])(?i:T\.?[ \t]?C\.?[ \t]*(?:K[İIiı]ML[İIiı]K[ \t]*)?(?:NO|NUMARAS[Iıİi])|"
    r"T\.?[ \t]?C\.?[ \t]?K\.?[ \t]?N|"
    r"K[İIiı]ML[İIiı]K[ \t]+(?:NO|NUMARAS[Iıİi]))\.?[ \t]*[:.]?[ \t]*(\d(?:[ ]?\d){10})(?![ ]?\d)")
_ALAN = r"(?:5\d{2}|[2348]\d{2})"
_TEL = re.compile(
    r"(?<![\w+])(?:(?:\+|00)90[ \t.\-]?\(?0?|\(?0[ \t]?\(?)" + _ALAN +
    r"\)?[ \t.\-]?\d{3}[ \t.\-]?\d{2}[ \t.\-]?\d{2}(?!\d)")
_VKN_ETIKETLI = re.compile(
    r"(?<![\w])(?i:VERG[İIiı][ \t]+(?:K[İIiı]ML[İIiı]K[ \t]+|S[İIiı]C[İIiı]L[ \t]+)?"
    r"(?:NO|NUMARAS[Iıİi])|VKN|V\.[ \t]?K\.[ \t]?N\.?)\.?[ \t]*[:.]?[ \t]*(\d{10})(?!\d)")
_VKN_CIPLAK = re.compile(r"(?<![\w])\d{10}(?![\w])")
# DOSYA: yalnız ETİKET + ":" + yyyy/n. "E. 2099/1", "2099/1 Esas" gibi künye yazımı bu
# desene bilerek GİRMEZ (emsal atfı korunur).
_DOSYA = re.compile(
    r"(?<![\w])(?i:(?:[İIiı]CRA[ \t]+)?(?:DOSYA|ESAS|KARAR|SORU[ŞS]TURMA|KOVU[ŞS]TURMA|TAK[İIiı]P|"
    r"[İIiı]DD[İIiı]ANAME|DE[ĞG][İIiı][ŞS][İIiı]K[ \t]+[İIiı][ŞS]|D\.[ \t]?[İIiı][ŞS])[ \t]*"
    r"(?:NO|NUMARAS[Iıİi]|SAYIS[Iıİi]))\.?[ \t]*:[ \t]*((?:19|20)\d{2}[ \t]?/[ \t]?\d{1,7})(?![\w/])")
# Merci ile etiket arasına ilk derece mahkemesi / savcılık / müdürlük girmişse numara emsal
# değil, müvekkilin kendi dosyasıdır (temyiz dilekçesi başlığı).
_ILK_DERECE = re.compile(r"(?i:mahkemes|savc[ıi]l[ıi][ğg]|m[üu]d[üu]rl[üu][ğg])")
_KUNYE_SATIR_PENCERESI = 3
# Karar başlığı kısa satırlardan oluşur ("YARGITAY", "3. Hukuk Dairesi"). Üstteki satır uzunsa
# anlatımdır: içinde "Yargıtay" geçmesi alttaki etiketli numarayı emsal yapmaz.
_BASLIK_SATIRI_AZAMI = 60
_PLAKA = re.compile(
    r"(?<![\w/.\-])(?:0[1-9]|[1-7]\d|8[01])[ \t]?"
    r"(?:([A-PR-VYZ])[ \t]?\d{4,5}|([A-PR-VYZ]{2})[ \t]?\d{3,4}|([A-PR-VYZ]{3})[ \t]?\d{2,3})(?![\w/\-])")
# Plaka biçimine uyan ama plaka olmayan harf öbekleri: daire / kanun / para / ölçü kısaltmaları.
_PLAKA_HARF_FREN = frozenset("""
HD CD TL KM CM MM KG LT ML GR SK MD NO EK VE BK MK YTL KDV TCK TMK TTK TBK HMK CMK VUK SGK HGK
CGK BAM AYM USD EUR GBP KHK
""".split())

# KİMLİK (nüfus bilgisi): etiketli alanlar. (etiket deseni, değer deseni)
_KIMLIK_ETIKETLI = tuple(
    re.compile(r"(?<![\w])%s[ \t]*:[ \t]*(%s)(?![\w])" % (etiket, deger)) for etiket, deger in (
        (r"(?i:AN(?:A|NE)[ \t]+ADI|BABA[ \t]+ADI)", r"%s(?:[ \t]+%s){0,2}" % (_AD_TEK, _AD_TEK)),
        (r"(?i:DO[ĞG]UM[ \t]+TAR[İIiı]H[İIiı])", _TARIH),
        (r"(?i:DO[ĞG]UM[ \t]+YER[İIiı])",
         r"%s(?:[ \t]*/[ \t]*%s|[ \t]+%s){0,2}" % (_AD_TEK, _AD_TEK, _AD_TEK)),
        (r"(?i:A[İIiı]LE[ \t]+S[Iıİi]RA[ \t]*(?:NO|NUMARAS[Iıİi])?)", r"\d{1,6}"),
    ))
_KIMLIK_YER_TARIH = re.compile(
    r"(?<![\w])(?i:DO[ĞG]UM[ \t]+YER[İIiı][ \t]+VE[ \t]+TAR[İIiı]H[İIiı])[ \t]*:[ \t]*"
    r"(%s)[ \t,/\-]*(%s)?(?![\w])" % (_AD_TEK, _TARIH))
# Anlatım biçimi (iddianame / tutanak): "A ve B'den olma", "A oğlu", "01.02.2099 X doğumlu".
_KIMLIK_OLMA = re.compile(
    r"(?<![\w])(%s)(?:[ \t]+ve[ \t]+(%s))?[%s][dt][ae]n[ \t]+(?:olma|doğma)(?![\w])"
    % (_AD_TEK, _AD_TEK, _KESME))
_KIMLIK_OGLU = re.compile(r"(?<![\w])(%s)[ \t]+(?:oğlu|kızı)(?![\w])" % _AD_TEK)
_KIMLIK_DOGUMLU = re.compile(
    r"(?<![\w])(?:(%s)(?:[ \t]+(?:tarihinde[ \t]+)?(%s))?|(%s),?[ \t]+(%s))[ \t]+doğumlu(?![\w])"
    % (_TARIH, _AD_TEK, _AD_TEK, _TARIH))
# Nüfus kütüğü: "aile sıra" her zaman; "cilt" ve yalın "sıra" yalnız aile sıra yakınındaysa
# ("Cilt 12, Sayı 3" dergi atfı ve "Sıra No: 6" delil listesi maskelenmesin).
_KIMLIK_AILE = re.compile(
    r"(?<![\w])(?i:a[İIiı]le[ \t]+s[Iıİi]ra)[ \t]*(?i:no)?[ \t]*[:.]?[ \t]*(\d{1,6})(?![\w])")
_KIMLIK_CILT = re.compile(
    r"(?<![\w])(?i:c[İIiı]lt)[ \t]*(?i:no)?[ \t]*[:.]?[ \t]*(\d{1,6})(?![\w])")
_KIMLIK_SIRA = re.compile(
    r"(?<![\w])(?i:s[Iıİi]ra)[ \t]*(?i:no)?[ \t]*[:.]?[ \t]*(\d{1,6})(?![\w])")
_KIMLIK_YAKINLIK = 100
_SICIL_ETIKETLI = re.compile(
    r"(?<![\w])(?i:(?:baro[ \t]+)?s[İIiı]c[İIiı]l[ \t]*(?:no|numaras[Iıİi])?)[ \t]*[:.][ \t]*"
    r"(\d{2,8})(?![\w])")
_SICIL_ANLATIM = re.compile(
    r"(?<![\w/.])(\d{2,8})[ \t]+(?i:s[İIiı]c[İIiı]l)[ \t]+(?i:say[ıi]l[ıi]|numaral[ıi]|nolu|no)(?![\w])")
_TAPU_ANLATIM = re.compile(
    r"(?<![\w/.])\d{1,6}[ \t]+(?i:ada)[ \t,]+\d{1,6}[ \t]+(?i:parsel)(?![\w])")
_TAPU_ETIKETLI = re.compile(
    r"(?<![\w])(?i:ada)[ \t]*(?i:no)?[ \t]*[:.]?[ \t]*(\d{1,6})[ \t,;/\-]*"
    r"(?i:parsel)[ \t]*(?i:no)?[ \t]*[:.]?[ \t]*(\d{1,6})(?![\w])")

_KURUM_SON = re.compile(
    r"(?<![\w])(?:A\.[ \t]?Ş\.?|AŞ|Anonim[ \t]+Şirketi|ANONİM[ \t]+ŞİRKETİ|"
    r"(?:Ltd|LTD|Koll|KOLL|Kom|KOM)\.?[ \t]?(?:Şti|ŞTİ)\.?|Limited[ \t]+Şirketi|LİMİTED[ \t]+ŞİRKETİ|"
    r"Kooperatifi|KOOPERATİFİ|Vakfı|VAKFI|Derneği|DERNEĞİ)(?![\w])")
_KURUM_PARCA = re.compile(
    r"(?<![\w.&])((?:[%(B)s]\.){1,4}|[%(B)s][%(H)s]+\.?|\d{1,4}|&|ve|VE)[ \t]+$" % _D)
_KURUM_AZAMI_SOZCUK = 12

_ADRES_ETIKET = re.compile(
    r"(?<![\w])(?i:ADRES(?:[İIiı]|LER[İIiı])?|[İIiı]KAMETG[AÂaâ]H[Iıİi]?)[ \t]*:[ \t]*"
    r"([^\r\n]*[^\s])")
_ADRES_DEGIL = re.compile(r"(?i:e-?posta|e-?mail|mail|kep|uets|web|internet|ip|url|site)[ \t]*$")
_ADRES_ISARET = (
    ("MAH", re.compile(r"(?<![\w])(?:Mah\.|MAH\.|Mahallesi|MAHALLESİ)")),
    ("SOK", re.compile(r"(?<![\w])(?:Sk\.|SK\.|Sok\.|SOK\.|Sokak|SOKAK|Sokağı|SOKAĞI)(?![\w])")),
    ("CAD", re.compile(r"(?<![\w])(?:Cad\.|CAD\.|Caddesi|CADDESİ)")),
    ("BLV", re.compile(r"(?<![\w])(?:Blv\.|BLV\.|Bulv\.|BULV\.|Bulvarı|BULVARI)")),
    ("NO", re.compile(r"(?<![\w])(?:No|NO)[ \t]*[:.][ \t]*(\d+)(?:[ \t]*/[ \t]*\d+)?[A-Za-z]?(?![\w])")),
    ("KAT", re.compile(r"(?<![\w])(?:Kat|KAT)[ \t]*[:.][ \t]*\d+(?![\w])")),
    ("DAI", re.compile(r"(?<![\w])(?:(?:Daire|DAİRE)[ \t]*[:.]|D[ \t]*:)[ \t]*\d+(?![\w])")),
    ("ILC", re.compile(r"(?<![\w])[%(B)s][%(H)s]+[ \t]*/[ \t]*[%(B)s][%(H)s]+(?![\w])" % _D)),
)
_ADRES_ARALIK = 60          # iki kalıp arasındaki en çok karakter (aynı adresin parçası sayılır)
_ADRES_ONCEKI = re.compile(r"(?<![\w.])((?:[%(B)s][%(H)s]*|\d+)\.?)[ \t]+$" % _D)
_NO_ONCEKI = re.compile(r"([%(H)s]+)[ \t.]*$" % _D)
# Adresin hemen önünde durup mahalle / sokak adına AİT OLMAYAN sözcükler ("Tebligat … Mah.").
_ADRES_ONCESI = frozenset("""
TEBLİGAT ADRES ADRESİ İKAMET İKAMETGAH İKAMETGÂH MERNİS YERLEŞİM YERİ İŞYERİ TAŞINMAZ KİRALANAN
MECUR
""".split())
# "X No:" kalıbında X bunlardan biriyse "No:" kapı numarası DEĞİL, belge numarasıdır.
_NO_ETIKET_FREN = frozenset("""
DOSYA ESAS KARAR SORUŞTURMA KOVUŞTURMA TAKİP İŞ SİCİL VERGİ EVRAK BELGE BARKOD TEBLİGAT KİMLİK
SERİ SIRA YEVMİYE FATURA POLİÇE HESAP ABONE MÜŞTERİ TELEFON SAYFA ADA PARSEL CİLT HANE SÖZLEŞME
MAKBUZ DEKONT KAYIT MERSİS PLAKA ŞASİ MOTOR RUHSAT İDDİANAME MADDE FIKRA SAYI İLAM TALİMAT TEVZİ
HARÇ EK BAŞVURU REFERANS SİPARİŞ İRSALİYE
""".split())

# KİŞİ (a): 1–3 baş harfi büyük sözcük + 1–2 tamamı büyük sözcük, tek satırda.
_AD_A = re.compile(
    r"(?<![\w.%(KS)s\-])((?:[%(B)s][%(K)s]+[ \t]+){1,3})"
    r"([%(B)s]{2,}(?:-[%(B)s]{2,})?(?:[ \t]+[%(B)s]{2,}(?:-[%(B)s]{2,})?)?)(?![\w\-])" % _D)
_AD_SOZ = r"[%(B)s][%(H)s]+(?:-[%(B)s][%(H)s]+)?" % _D
_UNVAN_KISA = (r"(?:Prof|PROF|Doç|DOÇ|Dr|DR|Av|AV|Uzm|UZM|Op|OP|Yrd|YRD|Öğr|ÖĞR|Stj|STJ|Arş|ARŞ|"
               r"Gör|GÖR|Dt|DT|Ecz|ECZ|Arb|ARB)\.")
# Sözcük unvanlar cins addır ("Bilirkişi Raporu", "Hâkim Bey"): ardındaki dizi ancak iki
# sözcükse aday olur ve soyadı büyük yazılmamışsa "biçimden tanınan" kademede kalır.
# Avukat / Doktor / Noter bilerek YOK: kısaltmaları (Av., Dr.) zaten unvandır, sözcük hâlleri
# ise başlıklarda sıradan addır ("NOTER … TUTANAĞI").
_UNVAN_SOZ = (r"(?:Hâkimi|Hakimi|Hâkim|Hakim|HÂKİM|HAKİM|Bilirkişi|BİLİRKİŞİ|Savcısı|SAVCISI|Savcı|"
              r"SAVCI|Arabulucu|ARABULUCU|Üyesi|ÜYESİ|Başkanı|BAŞKANI)")
_UNVAN_KISA_RE = re.compile(_UNVAN_KISA)
# KİŞİ (b): unvan zinciri + 1–4 ad sözcüğü. Önünde tire olan kısaltma unvan değildir ("…-OP.").
_AD_B = re.compile(
    r"(?<![\w.\-])(?P<unvan>(?:%s[ \t]*|%s[ \t]+)+)(?P<ad>%s(?:[ \t]+%s){0,3})(?![\w\-])"
    % (_UNVAN_KISA, _UNVAN_SOZ, _AD_SOZ, _AD_SOZ))
_AD_DIZI = re.compile(r"%s(?:[ \t]+%s){0,4}(?![\w\-])" % (_AD_SOZ, _AD_SOZ))
_SIRA_ATLA = re.compile(r"[ \t(]*(?:\d{1,2}[\-.)][ \t]*)?(?:%s[ \t]*)*" % _UNVAN_KISA)
_UNVAN_SOZ_ATLA = re.compile(r"(?:%s[ \t]+)+" % _UNVAN_SOZ)
_UNVAN_ONDE = re.compile(r"(?<![\w.\-])%s[ \t]*$" % _UNVAN_KISA)
_IKI_NOKTA = re.compile(r"[ \t]*:")
_SOZCUK = re.compile(r"\S+")
# KİŞİ (e): baş harfli ad ("A. SOYAD", "A. B. SOYAD") — yalnız rol sözcüğü / etiket ardında.
_AD_BASHARF = re.compile(
    r"(?<![\w.])((?:[%(B)s]\.[ \t]?){1,3})([%(B)s]{2,}(?:-[%(B)s]{2,})?|[%(B)s][%(K)s]+)(?![\w\-])" % _D)
# KİŞİ (e): tamamı büyük sözcük koşusu (içinde / önünde rol sözcüğü aranır).
_BUYUK_KOSU = re.compile(
    r"(?<![\w.%(KS)s\-])[%(B)s]{2,}(?:-[%(B)s]{2,})?(?:[ \t]+[%(B)s]{2,}(?:-[%(B)s]{2,})?){0,11}"
    r"(?![\w\-])" % _D)

_ETIKET_KOKLERI = (
    "DAVACILAR", "DAVACI", "DAVALILAR", "DAVALI", "VEKİLLERİ", "VEKİLİ", "MÜDAFİLERİ", "MÜDAFİİ",
    "SANIKLAR", "SANIK", "ŞÜPHELİLER", "ŞÜPHELİ", "MÜŞTEKİLER", "MÜŞTEKİ", "KATILANLAR", "KATILAN",
    "MAĞDURLAR", "MAĞDUR", "ALACAKLILAR", "ALACAKLI", "BORÇLULAR", "BORÇLU", "TANIKLAR", "TANIK",
    "İHBAR OLUNAN", "FERİ MÜDAHİL", "FER'İ MÜDAHİL", "MÜDAHİL", "MÜVEKKİL", "KARŞI TARAF",
    "ŞİKAYETÇİ", "ŞİKÂYETÇİ", "BAŞVURUCU", "BAŞVURAN", "İTİRAZ EDEN", "İSTİNAF EDEN",
    "TEMYİZ EDEN", "SUÇA SÜRÜKLENEN ÇOCUK", "MALEN SORUMLU", "KEFİL", "KİRACI", "KİRAYA VEREN",
    "İŞÇİ", "İŞVEREN", "MURİS", "MİRASBIRAKAN", "VASİ", "KAYYIM", "BAŞKAN", "ÜYE", "HÂKİM",
    "HAKİM", "KÂTİP", "KATİP", "BİLİRKİŞİ", "ADI SOYADI", "ADI VE SOYADI", "AD SOYAD",
)


def _etiket_deseni():
    """Etiketin üç yazımı: TAMAMI BÜYÜK · Her Sözcük Baş Harfi Büyük · Yalnız ilk sözcük büyük."""
    bicimler = set()
    for kok in _ETIKET_KOKLERI:
        sozcukler = kok.split()
        baslik = [s[0] + _tr_kucuk(s[1:]) for s in sozcukler]
        bicimler.add(kok)
        bicimler.add(" ".join(baslik))
        bicimler.add(" ".join([baslik[0]] + [_tr_kucuk(s) for s in sozcukler[1:]]))
    govde = "|".join(r"[ \t]+".join(re.escape(s) for s in b.split())
                     for b in sorted(bicimler, key=lambda b: (-len(b), b)))
    return re.compile(
        r"(?<![\w])(?P<etiket>%s)(?:[ \t]+(?:VEKİLİ|Vekili|VEKİLLERİ|Vekilleri|MÜDAFİİ|Müdafii|ASİL|Asil))?"
        r"[ \t]*:[ \t]*" % govde)


# KİŞİ (c): taraf bloğu etiketi + ":".
_ETIKET_RE = _etiket_deseni()
# Değeri çoğu zaman kişi adı DEĞİL meslek / sıfat olan etiketler ("Bilirkişi: İnşaat Mühendisi"):
# ardındaki dizi tamamı büyük bir sözcük taşımıyorsa "biçimden tanınan" kademede kalır.
_ETIKET_ZAYIF = frozenset(("BAŞKAN", "ÜYE", "HÂKİM", "HAKİM", "KÂTİP", "KATİP", "BİLİRKİŞİ", "İŞÇİ",
                           "İŞVEREN", "KİRACI", "KİRAYA VEREN", "KEFİL", "VASİ", "KAYYIM"))
# Etiket değerinde yeni bir adın başlayabileceği yerler: "ve" bağlacı ve sıra numarası ("2-").
_ETIKET_CAPA = re.compile(r"(?:(?<![\w])(?:ve|VE)(?![\w])|(?<![\w/.])\d{1,2}[\-.)])[ \t]*")

_SOL_SOZ = re.compile(r"(?<![\w.%(KS)s\-/])([%(B)s][%(H)s]+)[ \t]+$" % _D)
_SAG_SOZ = re.compile(r"[ \t]+([%(B)s]{2,}(?:-[%(B)s]{2,})?)(?![\w\-])" % _D)
_DEVAM = re.compile(r"[ \t]+(?:(\d+\.)|([%(H)s]+))" % _D)
_ONCEKI_SOZ = re.compile(r"([%(H)s]+)[ \t]+$" % _D)
# Kayıtlı adın sözcükleri arasında boşluk ya da TEK satır sonu (sarılmış metin) olabilir.
_ARA = r"(?:[ \t]+|[ \t]*\r?\n[ \t]*)"
_AD_DESEN_ONBELLEK = {}


def _harf_deseni(ch):
    k = _tr_kucuk(ch).translate(_KATLA)
    if k == "i":
        return "[iİıIîÎ]"
    if k == "a":
        return "[aAâÂ]"
    if k == "u":
        return "[uUûÛ]"
    if k.isalpha():
        b = _tr_buyuk(k)
        return "[%s%s]" % (k, b) if b != k else re.escape(k)
    return re.escape(ch)


def _ad_deseni(deger):
    """Kayıtlı adı metnin her yerinde, yazım farkıyla (büyük/küçük, ı/i, şapka) bulan desen.
    Ek, kesme işaretinden sonra geldiği için eşleşmenin DIŞINDA kalır."""
    d = _AD_DESEN_ONBELLEK.get(deger)
    if d is None:
        govde = _ARA.join("".join(_harf_deseni(c) for c in parca) for parca in deger.split())
        d = re.compile(r"(?<![\w])" + govde + r"(?![\w])(?!-[%(H)s])" % _D)
        _AD_DESEN_ONBELLEK[deger] = d
    return d


def _metinde_olabilir(mt, deger):
    """Hızlı ön eleme: adın ilk sözcüğü (katlanmış) metinde hiç geçmiyorsa desen koşturulmaz.
    Katlama `_ad_deseni` ile aynıdır; eleme hiçbir gerçek eşleşmeyi düşürmez."""
    return _katli(deger.split()[0]) in mt.katli


def _satir_basi(metin, i):
    # "\r" yalnız BULUNAN satırın içinde aranır: bütün ön eki taramak, "\r" hiç geçmeyen
    # büyük metinde her çağrıyı metin boyu kadar pahalı yapıyordu (karesel süre).
    j = metin.rfind("\n", 0, i)
    return max(j, metin.rfind("\r", j + 1, i)) + 1


def _satir_sonu(metin, i):
    son = metin.find("\n", i)
    if son == -1:
        son = len(metin)
    j = metin.find("\r", i, son)
    return son if j == -1 else j


def _sozcukler(metin, bas, son):
    return [(m.group(), m.start(), m.end()) for m in _SOZCUK.finditer(metin, bas, son)]


def _kesme_ardinda(n, son):
    """Hemen ardında kesme işaretli ek ("…'nın") var mı?"""
    return n[son:son + 1] in _KESME and n[son:son + 1] != "" and n[son + 1:son + 2].islower()


class _Kabul:
    """Kabul edilmiş, birbiriyle ÇAKIŞMAYAN aralıklar; önce gelen sınıf kazanır.

    Başlangıca göre sıralı tutulur ve çakışma ikili aramayla sorulur: aralıklar çakışmadığı
    için yalnız "başlangıcı sorulan bitişten önce olan son aralık" belirleyicidir. (İlk sürüm
    her soruda bütün listeyi geziyordu; 740 KB girdide süre karesel büyüyordu.)"""

    def __init__(self):
        self._bas = []
        self._girdi = []          # [bas, son, kayit, ek] — _bas ile aynı sırada

    def cakisir(self, bas, son, haric=None):
        i = bisect.bisect_left(self._bas, son) - 1
        while i >= 0:
            g = self._girdi[i]
            if g is not haric:
                return g[1] > bas
            i -= 1
        return False

    def ekle(self, bas, son, kayit, **ek):
        if self.cakisir(bas, son):
            # Çakışan iki aralık çıktıyı bozar; sessiz bozulma yerine çıkış 3.
            raise ValueError("cakisan aralik")
        girdi = [bas, son, kayit, ek]
        i = bisect.bisect_left(self._bas, bas)
        self._bas.insert(i, bas)
        self._girdi.insert(i, girdi)
        return girdi

    def basi_cek(self, girdi, yeni_bas):
        """Aralığın başını sola çeker (adres çekirdeğine mahalle adı eklenir); sıra değişmez."""
        i = bisect.bisect_left(self._bas, girdi[0])
        while self._girdi[i] is not girdi:
            i += 1
        self._bas[i] = girdi[0] = yeni_bas

    def sirali(self):
        return self._girdi


# ── KİŞİ ─────────────────────────────────────────────────────────────────────

def _soyad_cikar(deger):
    """Kayıtlı addan soyadı: sondaki tamamı büyük sözcük(ler); yoksa son sözcük; tek sözcükte ''."""
    sozcukler = deger.split()
    if len(sozcukler) < 2:
        return ""
    kuyruk = []
    for s in reversed(sozcukler):
        if _buyuk_mu(s) and len(kuyruk) < 2:
            kuyruk.insert(0, s)
        else:
            break
    if kuyruk and len(kuyruk) < len(sozcukler):
        return " ".join(kuyruk)
    return sozcukler[-1]


def _soyad_sahipleri(harita, soyad):
    hedef = _anahtar(soyad)
    return [k for k in harita.sinif_kayitlari("KİŞİ")
            if len(k["deger"].split()) > 1 and k.get("soyad") and _anahtar(k["soyad"]) == hedef]


def _guclu(kayit):
    return kayit.get("kanit", "guclu") == "guclu"


def _kisi_bul_ekle(harita, deger, guclu, acik=False):
    """Kişiyi bulur ya da kaydeder. `guclu`: adın kişi olduğuna dair BİÇİM DIŞI ipucu var
    (etiket, unvan, rol sözcüğü, kesme işaretli ek, `--ad`).

    NEDEN İKİ KADEME: yalnız biçimden ("Sözcük SÖZCÜK") tanınan ad yanlış alarm olabilir
    ("Senet SAHTEDİR"). Tek geçişte fazladan maske zararsızdır; ama o kayıt yalnız soyadıyla
    ve küçük harfle de aranırsa tek yanlış alarm metnin her yerine ve SONRAKİ HER KOŞUYA
    yayılır (ölçüm 2026-11-24: eklentinin kendi belgelerinde 1.584 kişi bulgusunun çoğu
    "soyadı" sanılan tek sözcüktü). Bu yüzden yalnız soyadı ve küçük harf bağlaması yalnız
    "güçlü" kayda tanınır; biçimden tanınan kayıt ipucu görüldüğü an güçlenir."""
    kayit = harita.bul("KİŞİ", deger)
    if kayit is None and len(deger.split()) == 1:
        # Tek sözcük ("Av. SOYAD"): soyadı tek kişiye aitse o kişidir.
        sahipler = _soyad_sahipleri(harita, deger)
        if len(sahipler) == 1:
            kayit = sahipler[0]
    if kayit is None:
        soyad = _soyad_cikar(deger)
        if not guclu and soyad and any(_guclu(k) for k in _soyad_sahipleri(harita, soyad)):
            guclu = True          # güçlü bir kişinin soyadını taşıyan yeni ad (aile bireyi)
        ek = {"soyad": soyad, "kanit": "guclu" if guclu else "bicim"}
        if acik:
            ek["acik"] = True     # avukat --ad ile kendisi verdi: tek sözcük de her yerde aranır
        return harita.ekle("KİŞİ", deger, **ek)
    if guclu:
        harita.guclendir(kayit, acik=acik)
    return kayit


def _karisik_bicim(s):
    """Yargı yazımındaki ad biçimi: en az bir baş harfi büyük sözcük + en az bir tamamı büyük
    sözcük. Tamamı büyük ya da tamamı baş harfi büyük dizi başlık / tamlama da olabilir."""
    buyukler = [_buyuk_mu(t) for t in s.split()]
    return any(buyukler) and not all(buyukler)


def _onceki_sozcuk(n, bas):
    m = _ONCEKI_SOZ.search(n, _satir_basi(n, bas), bas)
    return _tr_buyuk(m.group(1)) if m else ""


def _rol_onde(n, bas):
    """Hemen önünde rol sözcüğü ("davalı", "Müvekkil", "eşi" …) var mı?"""
    return _onceki_sozcuk(n, bas) in _FREN_ROL


def _kisi_baglami(n, bas, son):
    """Ad + SOYAD dizisinin kişi adı olduğuna dair biçimden BAĞIMSIZ ipucu — metnin kendisi
    diziyi özel ad gibi kullanıyor mu: (1) hemen önünde rol sözcüğü; (2) hemen ardında kesme
    işaretli ek ("…'nın"); (3) cümle ORTASINDA büyük harfle başlıyor (önünde küçük harfli
    sözcük ya da virgül). Cümle başındaki "Senet SAHTEDİR" bunların hiçbirini taşımaz.
    Yalnız yargı yazımı biçimindeki (Ad SOYAD) dizi için geçerlidir: tamamı büyük ya da
    tamamı baş harfi büyük dizi rol sözcüğünden sonra da başlık olabilir."""
    if not _karisik_bicim(n[bas:son]):
        return False
    if _kesme_ardinda(n, son) or _rol_onde(n, bas):
        return True
    if _KOSAC_SON.search(n[bas:son]):
        return False              # "…, Senet SAHTEDİR": vurgulu yüklem, özel ad kullanımı değil
    onceki = n[_satir_basi(n, bas):bas].rstrip(" \t")
    return bool(onceki) and (onceki[-1].islower() or onceki[-1] in ",(")


def _ad_gibi(sozcuk):
    if _fren_mi(sozcuk):
        return False
    return _buyuk_mu(sozcuk) or sozcuk[1:] == _tr_kucuk(sozcuk[1:])


def _ad_kirp(sozcukler, asgari):
    """SÖZCÜK unvanı ("Hâkim", "Bilirkişi") ardındaki diziden adı ayırır: ilk fren sözcüğünde
    keser; tamamı büyük soyadı koşusu bittiyse orada keser; biçim ipucu yoksa en çok 3 sözcük."""
    kalan = []
    for s in sozcukler:
        if _fren_mi(s[0]):
            break
        kalan.append(s)
    gorulen_buyuk, hepsi_buyuk, kes = False, True, None
    for i, s in enumerate(kalan):
        if _buyuk_mu(s[0]):
            gorulen_buyuk = True
        else:
            hepsi_buyuk = False
            if gorulen_buyuk:
                kes = i
                break
    if kes is not None:
        kalan = kalan[:kes]
    elif not gorulen_buyuk:
        kalan = kalan[:3]
    elif hepsi_buyuk:
        kalan = kalan[:4]
    return kalan if len(kalan) >= asgari else None


def _baglam_adi(n, sozcukler, asgari):
    """GÜÇLÜ BAĞLAM (etiket + ":" ya da unvan kısaltması) ardındaki diziden adı ayırır:
    (sözcükler, kişi_frenli_mi) ya da None.

    NEDEN VAR (karşı görüş turu, BLOKLAYICI): burada kişi freni ad sözcüklerini ELEMEZ —
    "DAVALI : Ad ALICI", "Av. Ad SAYIN" çıkış 0 ile maskesiz kalıyordu. Yalnız katı fren
    (kurum / mahkeme / kanun, işlev sözcüğü, çekimli eylem) eler. Kişi freni yalnız adın
    nerede BİTTİĞİNE (üçüncü–dördüncü sözcük) ve baş harfli yazımda kademeye karar verir."""
    for i, s in enumerate(sozcukler):
        if _IKI_NOKTA.match(n, s[2]):       # ardından ":" gelen sözcük yeni bir etikettir
            sozcukler = sozcukler[:i]
            break
    if not sozcukler:
        return None
    buyukler = [_buyuk_mu(s[0]) for s in sozcukler]
    tamami_buyuk = False
    if not any(buyukler[:4]):
        # Yalnız baş harfi büyük ("Ad Soyad"): kamu kurumu adı da böyle yazılır.
        if any(_kurumsal_mi(s[0]) for s in sozcukler):
            return None
        cekirdek, ek = sozcukler[:2], sozcukler[2:3]
    elif buyukler[0]:
        kosu = 1
        while kosu < len(sozcukler) and buyukler[kosu]:
            kosu += 1
        tamami_buyuk = True
        cekirdek, ek = sozcukler[:min(kosu, 2)], sozcukler[2:min(kosu, 4)]
    else:
        ilk_buyuk = buyukler.index(True)
        cekirdek = sozcukler[:ilk_buyuk + 1]
        ek = sozcukler[ilk_buyuk + 1:ilk_buyuk + 2] if buyukler[ilk_buyuk + 1:ilk_buyuk + 2] == [True] else []
    if any(_kati_fren(s[0]) for s in cekirdek):
        return None
    if tamami_buyuk and len(cekirdek) > 1 and _eylem_gibi(cekirdek[1][0]):
        return None                         # "ASİL GELMEDİ": ikinci sözcük eylemdir, soyadı değil
    kalan = list(cekirdek)
    for s in ek:
        if _fren_mi(s[0]) or (_buyuk_mu(s[0]) and (_eylem_gibi(s[0]) or _ekli_buyuk(s[0]))):
            break
        kalan.append(s)
    if len(kalan) < asgari:
        return None
    frenler = [_kisi_freni(s[0], soyad_konumu=(i == len(kalan) - 1 and i > 0))
               for i, s in enumerate(kalan)]
    if all(frenler):
        return None                         # "Zorunlu Müdafi": dizinin tamamı sıfat / rol
    return kalan, any(frenler)


def _bas_harfli_gecerli(m):
    """"A. SOYAD" adayı: "T.C." öneki ve katı / kişi frenli "soyadı" ad değildir."""
    if m.group(1).replace(" ", "").replace("\t", "") == "T.C.":
        return False
    soyad = m.group(2)
    if _kati_fren(soyad):
        return False
    return _buyuk_mu(soyad) or not _kisi_freni(soyad)


def _etiket_adi(n, capa, deger_son):
    """Etiket değerinde `capa` konumundan başlayan ad: (bas, son, büyük_var, frenli) ya da None."""
    j = _SIRA_ATLA.match(n, capa, deger_son).end()
    mb = _AD_BASHARF.match(n, j, deger_son)
    if mb and _bas_harfli_gecerli(mb):
        return mb.start(), mb.end(), True, False
    baslangiclar = [j]
    ms = _UNVAN_SOZ_ATLA.match(n, j, deger_son)
    if ms:
        # Sözcük unvanı ("Hâkim") ad da olabilir: atlanınca en az iki sözcük kalıyorsa unvandır.
        baslangiclar.insert(0, ms.end())
    for k in baslangiclar:
        d = _AD_DIZI.match(n, k, deger_son)
        if not d:
            continue
        soz = _sozcukler(n, d.start(), d.end())
        if k != j and len(soz) < 2:
            continue
        sonuc = _baglam_adi(n, soz, 2)
        if sonuc:
            kalan, frenli = sonuc
            return kalan[0][1], kalan[-1][2], any(_buyuk_mu(s[0]) for s in kalan), frenli
    return None


def _rol_buyuk_adaylari(n):
    """(e) Rol sözcüğü ardında TAMAMI BÜYÜK ad: "sanık AD SOYAD'ın", "DAVALI AD SOYAD GELMEDİ".

    Tamamı büyük satırlar başlık ve tutanak kalıbıyla doludur ("TANIK BEYANLARININ
    DEĞERLENDİRİLMESİ", "DAVACI VEKİLİ GELDİ"); bu yüzden: tetik dar bir rol kümesidir, ilk iki
    sözcük katı frenli / çekim ekli / eylem gibi olamaz, ikisi birden kişi frenli olamaz ve
    aday — ardında kesmeli ek yoksa — "biçim" kademesinde kalır (yalnız geçtiği yerde maske)."""
    adaylar = []
    for m in _BUYUK_KOSU.finditer(n):
        soz = _sozcukler(n, m.start(), m.end())
        baslangiclar = []
        if _onceki_sozcuk(n, m.start()) in _ROL_TETIK:
            baslangiclar.append(0)
        baslangiclar.extend(i + 1 for i, s in enumerate(soz[:-1]) if s[0] in _ROL_TETIK)
        son_alinan = -1
        for j in baslangiclar:
            # Ardışık rol sözcükleri ("DAVACI VEKİLİ …") atlanır; ad da olabilenler (HAKİM) atlanmaz.
            while j < len(soz) and soz[j][0] in _FREN_ROL and soz[j][0] not in _ROL_AD_OLABILEN:
                j += 1
            if j <= son_alinan or j + 1 >= len(soz):
                continue
            ilk, ikinci = soz[j][0], soz[j + 1][0]
            if (_kati_fren(ilk) or _kati_fren(ikinci) or _eylem_gibi(ikinci)
                    or _ekli_buyuk(ilk) or _ekli_buyuk(ikinci)):
                continue
            frenli_ilk, frenli_ikinci = _kisi_freni(ilk), _kisi_freni(ikinci, soyad_konumu=True)
            if frenli_ilk and frenli_ikinci:
                continue
            son_i = j + 1
            while (son_i + 1 < len(soz) and son_i - j < 3 and not _fren_mi(soz[son_i + 1][0])
                   and not _eylem_gibi(soz[son_i + 1][0]) and not _ekli_buyuk(soz[son_i + 1][0])):
                son_i += 1
            bas, son = soz[j][1], soz[son_i][2]
            guclu = _kesme_ardinda(n, son) and not (frenli_ilk or frenli_ikinci)
            adaylar.append((3, bas, son, guclu))
            son_alinan = son_i
    return adaylar


def _yeni_adaylar(n, kabul):
    """(c) taraf etiketi, (b) unvan, (a) "Ad SOYAD" biçimi, (e) baş harfli ve tamamı büyük ad
    → çakışmasız [(bas, son, güçlü)], metin sırasıyla. Güçlü ipucu önce yerleşir:
    etiket > unvan / baş harf > biçim > tamamı büyük."""
    adaylar = []
    for m in _ETIKET_RE.finditer(n):
        deger_son = _satir_sonu(n, m.end())
        capalar = [m.end()] + [c.end() for c in _ETIKET_CAPA.finditer(n, m.end(), deger_son)]
        zayif_etiket = " ".join(_tr_buyuk(m.group("etiket")).split()) in _ETIKET_ZAYIF
        for sira, capa in enumerate(capalar):
            aday = _etiket_adi(n, capa, deger_son)
            if aday:
                bas, son, buyuk_var, frenli = aday
                # Etiketin HEMEN ardındaki ad güçlüdür. "ve" / sıra numarası ardındaki dizi,
                # meslek taşıyabilen etiketin değeri ve fren sözcüğü içeren baş harfli dizi,
                # büyük harfli soyadı yoksa biçim kademesinde kalır.
                adaylar.append((0, bas, son,
                                buyuk_var or (sira == 0 and not zayif_etiket and not frenli)))
    for m in _AD_B.finditer(n):
        soz = _sozcukler(n, m.start("ad"), m.end("ad"))
        if _UNVAN_KISA_RE.search(m.group("unvan")):
            sonuc = _baglam_adi(n, soz, 1)
            if sonuc:
                kalan, frenli = sonuc
                adaylar.append((1, kalan[0][1], kalan[-1][2],
                                any(_buyuk_mu(s[0]) for s in kalan) or not frenli))
        else:
            kalan = _ad_kirp(soz, 2)
            if kalan:
                bas, son = kalan[0][1], kalan[-1][2]
                adaylar.append((1, bas, son, _karisik_bicim(n[bas:son])))
    for m in _AD_BASHARF.finditer(n):
        if ((_rol_onde(n, m.start()) or _UNVAN_ONDE.search(n, _satir_basi(n, m.start()), m.start()))
                and _bas_harfli_gecerli(m)):
            adaylar.append((1, m.start(), m.end(), True))
    for m in _AD_A.finditer(n):
        bas_soz = _sozcukler(n, m.start(1), m.end(1))
        buy_soz = _sozcukler(n, m.start(2), m.end(2))
        if _kati_fren(buy_soz[0][0]):
            continue
        if len(buy_soz) == 2 and _fren_mi(buy_soz[1][0]):
            buy_soz = buy_soz[:1]
        son_fren = -1
        for i, s in enumerate(bas_soz):
            if _fren_mi(s[0]):
                son_fren = i
        ad_bas = son_fren + 1
        if ad_bas == len(bas_soz):
            # Baş harfi büyük sözcüklerin hepsi frenli. Önünde BAŞKA bir rol sözcüğü olan ve ad
            # da olabilen son sözcük ön addır ("Davacı Hakim SOYAD"); değilse ad yoktur.
            ad_bas -= 1
            if _tr_buyuk(bas_soz[ad_bas][0]) not in _ROL_AD_OLABILEN:
                continue
        onceki = _tr_buyuk(bas_soz[ad_bas - 1][0]) if ad_bas else _onceki_sozcuk(n, m.start())
        rol_var = onceki in _FREN_ROL
        if ad_bas <= son_fren and not rol_var:
            continue              # "Sayın HÂKİM": önünde rol sözcüğü yok, ad değil unvan
        soyad_frenli = _kisi_freni(buy_soz[0][0], soyad_konumu=True)
        if soyad_frenli and not rol_var:
            continue              # bağlamsız "Ad SOYAD": kişi freni geçerlidir
        ad_soz = bas_soz[ad_bas:]
        if any(_kati_fren(s[0]) for s in ad_soz):
            continue
        if soyad_frenli and all(_kisi_freni(s[0]) for s in ad_soz):
            continue              # "Davalı Bu …": dizinin tamamı frenli, ad değil
        bas, son = ad_soz[0][1], buy_soz[-1][2]
        adaylar.append((2, bas, son, rol_var or _kisi_baglami(n, bas, son)))
    adaylar.extend(_rol_buyuk_adaylari(n))
    secim, secilen = _Kabul(), []
    for _oncelik, bas, son, guclu in sorted(adaylar):
        if kabul.cakisir(bas, son) or secim.cakisir(bas, son):
            continue
        secim.ekle(bas, son, None)
        secilen.append((bas, son, guclu))
    return sorted(secilen)


def _yer_adi_devami(n, son):
    """Soyadı il / ilçe adıyla çakışıyorsa ("… 2. Asliye Hukuk Mahkemesi", "… Barosu")
    mahkeme ve kurum adı bozulmasın."""
    m = _DEVAM.match(n, son)
    return bool(m and (m.group(1) or _kurumsal_mi(m.group(2))))


def _soyad_yazimi_uygun(n, bas, son):
    """Yalnız soyadı (tek sözcük) hangi yazımda kişiye bağlanır: TAMAMI BÜYÜK, kesmeli ek
    almış ya da önünde rol sözcüğü var.

    NEDEN VAR (karşı görüş turu): taraf «… TÜRK» / «… ÖZEL» iken baş harfi büyük sıradan
    yazım da bağlanınca "Türk Borçlar Kanunu" → "[KİŞİ-1] Borçlar Kanunu" oluyordu."""
    return (all(_buyuk_mu(t) for t in n[bas:son].split()) or _kesme_ardinda(n, son)
            or _rol_onde(n, bas))


def _genislet(n, bas, son, kabul, sag):
    """Bilinen adın hemen yanındaki ad gibi sözcükleri eşleşmeye katar.

    NEDEN VAR: haritada «Ad SOYAD» varken metinde «Önad Ad SOYAD» (baba–oğul, aynı soyadlı
    eş) geçerse kısa adın yer tutucusu «Önad [KİŞİ-1]» üretir: hem ön ad sızar hem geri
    açılış YANLIŞ kişiyi yazar. Genişleyen dizi ayrı kişi olarak kaydedilir."""
    gbas, gson = bas, son
    ilk = n[bas]
    if ilk.isalpha() and ilk == _tr_buyuk(ilk):
        satir_bas = _satir_basi(n, bas)
        for _ in range(3):
            m = _SOL_SOZ.search(n, satir_bas, gbas)
            if not m or not _ad_gibi(m.group(1)) or kabul.cakisir(m.start(1), m.end(1)):
                break
            gbas = m.start(1)
    if sag and _buyuk_mu(n[bas:son].split()[-1]):
        m = _SAG_SOZ.match(n, son)
        if m and _ad_gibi(m.group(1)) and not kabul.cakisir(m.start(1), m.end(1)):
            gson = m.end(1)
    return gbas, gson


def _tam_ad_gecisi(mt, harita, kabul):
    """Kayıtlı adlar metnin her yerinde (uzun ad önce: kısa ad uzunun içinde eşleşmesin).
    Güçlü kayıt her yazımda; biçimden tanınan kayıt yalnız büyük harfle başlayan yazımda."""
    n = mt.n
    for _tur in range(6):
        surum = harita.surum
        kisiler = sorted(harita.sinif_kayitlari("KİŞİ"),
                         key=lambda k: (-len(k["deger"].split()), k["no"]))
        for k in kisiler:
            if not _metinde_olabilir(mt, k["deger"]):
                continue
            cok = len(k["deger"].split()) > 1
            if not cok and len(_soyad_sahipleri(harita, k["deger"])) == 1:
                continue          # çıplak soyadı tek sahibine soyadı geçişi bağlar
            for m in _ad_deseni(k["deger"]).finditer(n):
                bas, son = m.span()
                if kabul.cakisir(bas, son):
                    continue
                if not _buyuk_basli(m.group()) and not (cok and _guclu(k)):
                    continue
                if not cok and (_yer_adi_devami(n, son) or not (
                        k.get("acik") or _soyad_yazimi_uygun(n, bas, son))):
                    continue
                gbas, gson = _genislet(n, bas, son, kabul, sag=cok)
                if (gbas, gson) != (bas, son):
                    kabul.ekle(gbas, gson, _kisi_bul_ekle(
                        harita, n[gbas:gson], _guclu(k) or _kisi_baglami(n, gbas, gson)))
                else:
                    if not _guclu(k) and _kisi_baglami(n, bas, son):
                        harita.guclendir(k)
                    kabul.ekle(bas, son, k)
        if harita.surum == surum:
            return


def _soyad_gecisi(mt, harita, kabul):
    """Yalnız soyadı geçen yerler. True = harita değişti (tam ad geçişi yinelenmeli)."""
    n = mt.n
    surum = harita.surum
    soyadlar = {}
    for k in harita.sinif_kayitlari("KİŞİ"):
        if len(k["deger"].split()) > 1 and k.get("soyad"):
            soyadlar.setdefault(_anahtar(k["soyad"]), k["soyad"])
    for _anh, soyad in sorted(soyadlar.items()):
        if not _metinde_olabilir(mt, soyad):
            continue
        for m in _ad_deseni(soyad).finditer(n):
            bas, son = m.span()
            if kabul.cakisir(bas, son) or not _buyuk_basli(m.group()) or _yer_adi_devami(n, son):
                continue
            sahipler = _soyad_sahipleri(harita, soyad)
            guclu = any(_guclu(k) for k in sahipler)
            gbas, gson = _genislet(n, bas, son, kabul, sag=False)
            if gbas != bas:
                # Bilinen soyadının önünde ad gibi sözcük: aynı soyadlı BAŞKA kişidir. Baş harfi
                # büyük sıradan yazımda ("Çağdaş Türk hukuku") ipucu da aranır.
                if not (all(_buyuk_mu(t) for t in n[bas:son].split()) or _kesme_ardinda(n, son)
                        or _rol_onde(n, gbas)):
                    continue
                kayit = _kisi_bul_ekle(harita, n[gbas:gson], guclu or _kisi_baglami(n, gbas, gson))
            elif not _soyad_yazimi_uygun(n, bas, son):
                continue
            elif not (guclu or _rol_onde(n, bas)):
                # Biçimden tanınan adın "soyadı" tek başına geçiyor ve önünde rol sözcüğü yok:
                # bağlanmaz. Kesme işaretli ek burada ipucu SAYILMAZ — kısaltmalar da kesme
                # alır ("…'nin") ve tek yanlış alarm bütün metne yayılır.
                continue
            elif len(sahipler) == 1:
                kayit = sahipler[0]
                harita.guclendir(kayit)
            else:
                # Soyadı birden çok kişiye ait: birine bağlamak yanlış kişiyi geri açar,
                # maskesiz bırakmak sızıntıdır → çıplak soyadı kendi yer tutucusunu alır.
                kayit = _kisi_bul_ekle(harita, " ".join(m.group().split()), True)
            kabul.ekle(gbas, gson, kayit)
    return harita.surum != surum


def _kisileri_bul(mt, harita, kabul, adlar):
    for ad in adlar:
        _kisi_bul_ekle(harita, " ".join(ad.split()), True, acik=True)
    _tam_ad_gecisi(mt, harita, kabul)
    for bas, son, guclu in _yeni_adaylar(mt.n, kabul):
        if not kabul.cakisir(bas, son):
            kabul.ekle(bas, son, _kisi_bul_ekle(harita, mt.n[bas:son], guclu))
    for _tur in range(4):
        _tam_ad_gecisi(mt, harita, kabul)
        if not _soyad_gecisi(mt, harita, kabul):
            break


# ── KURUM, ADRES, KİMLİK ─────────────────────────────────────────────────────

def _kurum_basi(n, satir_bas, ek_bas, kabul):
    """Şirket / vakıf / dernek ekinden GERİYE doğru unvanın başını bulur; sıfat sözcüğünde
    ("Davalı", "Müvekkil") ve küçük harfli sözcükte durur. Ad yoksa None."""
    i, bas = ek_bas, None
    for _ in range(_KURUM_AZAMI_SOZCUK):
        m = _KURUM_PARCA.search(n, satir_bas, i)
        if not m or kabul.cakisir(m.start(1), m.end(1)):
            break
        soz = m.group(1)
        if soz in ("ve", "VE", "&"):
            if bas is None:
                break
        elif soz.isdigit():
            if bas is None:
                break
            bas = m.start(1)
        else:
            if _sifat_mi(soz.rstrip(".")):
                break
            bas = m.start(1)
        i = m.start(1)
    return bas


def _kurumlari_bul(mt, harita, kabul):
    n = mt.n
    for m in _KURUM_SON.finditer(n):
        if kabul.cakisir(m.start(), m.end()):
            continue
        bas = _kurum_basi(n, _satir_basi(n, m.start()), m.start(), kabul)
        if bas is None or kabul.cakisir(bas, m.end()):
            continue
        kabul.ekle(bas, m.end(), harita.ekle("KURUM", n[bas:m.end()]))
    for k in harita.sinif_kayitlari("KURUM"):
        if not _metinde_olabilir(mt, k["deger"]):
            continue
        for m in _ad_deseni(k["deger"]).finditer(n):
            if not kabul.cakisir(m.start(), m.end()):
                kabul.ekle(m.start(), m.end(), k)


def _no_adres_degil(n, satir_bas, m):
    """Belge numarası ("Dosya No: 2099/5") kapı numarası değildir: önündeki etiket sözcüğü ya
    da yyyy/ biçimi eler — yoksa künye satırı adres kalıbı sayılıp emsal atfı maskelenir."""
    if re.match(r"(?:19|20)\d{2}$", m.group(1)) and "/" in m.group(0):
        return True
    onceki = _NO_ONCEKI.search(n, satir_bas, m.start())
    return bool(onceki and _tr_buyuk(onceki.group(1)) in _NO_ETIKET_FREN)


def _adres_cekirdekleri(n, kabul):
    """Etiketsiz adres: aynı satırda birbirine yakın, en az İKİ ayrı türden kalıp. Çekirdek
    (ilk kalıptan son kalıba) kişi taramasından ÖNCE ayrılır ki sokak adındaki kişi adı ayrı
    yer tutucu olup adresi bölmesin; mahalle adı (çekirdeğin solu) kişilerden SONRA eklenir."""
    cekirdekler = []
    for sm in _SATIR.finditer(n):
        sb, ss = sm.span()
        isaretler = []
        for tur, desen in _ADRES_ISARET:
            for m in desen.finditer(n, sb, ss):
                if tur == "NO" and _no_adres_degil(n, sb, m):
                    continue
                if not kabul.cakisir(m.start(), m.end()):
                    isaretler.append((m.start(), m.end(), tur))
        if len(isaretler) < 2:
            continue
        isaretler.sort()
        kume = []
        for isaret in isaretler + [None]:
            if isaret is not None and (not kume or isaret[0] - max(k[1] for k in kume) <= _ADRES_ARALIK):
                kume.append(isaret)
                continue
            if len({k[2] for k in kume}) >= 2:
                bas, son = kume[0][0], max(k[1] for k in kume)
                if not kabul.cakisir(bas, son):
                    cekirdekler.append(kabul.ekle(bas, son, None, adres=True,
                                                  ad_onde=kume[0][2] in ("MAH", "SOK", "CAD", "BLV")))
            kume = [isaret] if isaret is not None else []
    return cekirdekler


def _adres_tamamla(n, harita, kabul, cekirdekler):
    for girdi in cekirdekler:
        bas = girdi[0]
        if girdi[3].get("ad_onde"):
            satir_bas = _satir_basi(n, bas)
            for _ in range(3):
                m = _ADRES_ONCEKI.search(n, satir_bas, bas)
                if (not m or _sifat_mi(m.group(1).rstrip("."))
                        or _tr_buyuk(m.group(1).rstrip(".")) in _ADRES_ONCESI
                        or kabul.cakisir(m.start(1), m.end(1), haric=girdi)):
                    break
                bas = m.start(1)
        if bas != girdi[0]:
            kabul.basi_cek(girdi, bas)
        girdi[2] = harita.ekle("ADRES", n[bas:girdi[1]])


def _kimlik_araliklari(n):
    """Nüfus bilgisi, sicil numarası ve tapu kaydı: [(bas, son, sınıf)] metin sırasıyla.

    NEDEN VAR (karşı görüş turu): ad maskelenip "… ve …'dan olma, … doğumlu, cilt …, aile
    sıra …", baro sicil numarası ya da ada / parsel kalırsa kişi ve taşınmaz yine tekil
    olarak belli olur. Değerler geçtiği yerde maskelenir, metnin başka yerinde ARANMAZ."""
    bulunan = []

    def ekle(m, grup, sinif="KİMLİK"):
        if m.group(grup):
            bulunan.append((m.start(grup), m.end(grup), sinif))

    for desen in _KIMLIK_ETIKETLI:
        for m in desen.finditer(n):
            ekle(m, 1)
    for m in _KIMLIK_YER_TARIH.finditer(n):
        ekle(m, 1)
        ekle(m, 2)
    for m in _KIMLIK_OLMA.finditer(n):
        ekle(m, 1)
        ekle(m, 2)
    for m in _KIMLIK_OGLU.finditer(n):
        if not _fren_mi(m.group(1)):
            ekle(m, 1)
    for m in _KIMLIK_DOGUMLU.finditer(n):
        for grup in (1, 2, 3, 4):
            ekle(m, grup)
    aile = [m for m in _KIMLIK_AILE.finditer(n)]
    for m in aile:
        ekle(m, 1)
    aile_konum = [m.start() for m in aile]

    def aile_yakininda(konum):
        i = bisect.bisect_left(aile_konum, konum - _KIMLIK_YAKINLIK)
        return i < len(aile_konum) and aile_konum[i] <= konum + _KIMLIK_YAKINLIK

    for desen in (_KIMLIK_CILT, _KIMLIK_SIRA):
        for m in desen.finditer(n):
            if aile_yakininda(m.start()):
                ekle(m, 1)
    for m in _SICIL_ETIKETLI.finditer(n):
        ekle(m, 1, "SİCİL")
    for m in _SICIL_ANLATIM.finditer(n):
        ekle(m, 1, "SİCİL")
    for m in _TAPU_ANLATIM.finditer(n):
        bulunan.append((m.start(), m.end(), "TAPU"))
    for m in _TAPU_ETIKETLI.finditer(n):
        ekle(m, 1, "TAPU")
        ekle(m, 2, "TAPU")
    return sorted(set(bulunan))


def _emsal_kunyesi_mi(n, m, merci):
    """Etiketli numara bir EMSAL atfı mı: etiketten önce — aynı satırda ya da üstteki üç
    satırda (karar başlığı) — yerleşik içtihat mercii var ve araya ilk derece mahkemesi /
    savcılık / müdürlük girmemiş."""
    if merci is None:
        return False
    bas = _satir_basi(n, m.start())
    for _ in range(_KUNYE_SATIR_PENCERESI):
        if bas == 0:
            break
        onceki_son = bas - 1                # satır sonu: "\n" ya da "\r\n"
        if onceki_son > 0 and n[onceki_son - 1] == "\r":
            onceki_son -= 1
        onceki_bas = _satir_basi(n, onceki_son)
        if onceki_son - onceki_bas > _BASLIK_SATIRI_AZAMI:
            break                           # uzun satır anlatımdır, karar başlığı değil
        bas = onceki_bas
    son_merci = None
    for son_merci in merci.finditer(n, bas, m.start()):
        pass
    return son_merci is not None and not _ILK_DERECE.search(n, son_merci.end(), m.start())


# ── ANA TANIMA ───────────────────────────────────────────────────────────────

def bul(metin, harita, adlar=(), giz=None):
    """Tanıyıcıları koşturur; `harita`yı (BELLEKTE) yeni kayıtlarla günceller ve çakışmasız,
    konuma göre sıralı bulgu listesi döndürür (konumlar ÖZGÜN metne göredir). Diske yazmaz."""
    if giz is None:
        giz = _gizlilik_modulu()
    mt = _Metin(metin)
    n = mt.n
    kabul = _Kabul()

    # 0) Girdide zaten bulunan yer tutucular korunur (önceden maskelenmiş metin çift maskelenmesin).
    for sinif, no, bas, son in _yer_tutuculari(n):
        kabul.ekle(bas, son, None, koru=True)
        if harita.coz(sinif, no) is None:
            harita.numara_ayir(sinif, no)

    # 1) "Adres:" etiketli satır — satırın kalanı tek adrestir.
    for m in _ADRES_ETIKET.finditer(n):
        if _ADRES_DEGIL.search(n, _satir_basi(n, m.start()), m.start()):
            continue
        if not kabul.cakisir(m.start(1), m.end(1)):
            kabul.ekle(m.start(1), m.end(1), harita.ekle("ADRES", m.group(1)))

    def _yerlestir(sinif, bas, son, **ek):
        if not kabul.cakisir(bas, son):
            kabul.ekle(bas, son, harita.ekle(sinif, n[bas:son]), **ek)

    for m in _EPOSTA.finditer(n):
        kep = _tr_kucuk(m.group()).endswith((".kep.tr", "@kep.tr"))
        _yerlestir("KEP" if kep else "EPOSTA", m.start(), m.end())
    for m in _IBAN.finditer(n):
        # Sağlaması tutmayan da maskelenir: TR + 24 hane başka bir şey olamaz; OCR ile bozulmuş
        # gerçek hesap numarası boru hattından çıkmasın (süzgecin "biçim tutuyorsa engel sürer"
        # doktrini). Sağlama yalnız rapora "sağlamasız" diye not düşmek içindir.
        _yerlestir("IBAN", m.start(), m.end(), saglamasiz=not giz.iban_gecerli(m.group()))
    for m in _UETS.finditer(n):
        _yerlestir("UETS", m.start(), m.end())
    for m in _MERSIS.finditer(n):
        _yerlestir("MERSİS", m.start(1), m.end(1))
    for m in _TCKN_ETIKETLI.finditer(n):
        _yerlestir("TCKN", m.start(1), m.end(1),
                   saglamasiz=not giz.tckn_gecerli(m.group(1).replace(" ", "")))
    for m in _TCKN.finditer(n):
        if giz.tckn_gecerli(m.group().replace(" ", "")):
            _yerlestir("TCKN", m.start(), m.end())
    for m in _TEL.finditer(n):
        _yerlestir("TEL", m.start(), m.end())
    for m in _VKN_ETIKETLI.finditer(n):
        _yerlestir("VKN", m.start(1), m.end(1), saglamasiz=not vkn_gecerli(m.group(1)))
    for m in _VKN_CIPLAK.finditer(n):
        if vkn_gecerli(m.group()):
            _yerlestir("VKN", m.start(), m.end())
    merci = getattr(giz, "ICTIHAT_MERCI", None)
    for m in _DOSYA.finditer(n):
        if not _emsal_kunyesi_mi(n, m, merci):
            _yerlestir("DOSYA", m.start(1), m.end(1))
    for m in _PLAKA.finditer(n):
        if (m.group(1) or m.group(2) or m.group(3)) not in _PLAKA_HARF_FREN:
            _yerlestir("PLAKA", m.start(), m.end())
    for bas, son, sinif in _kimlik_araliklari(n):
        _yerlestir(sinif, bas, son)

    cekirdekler = _adres_cekirdekleri(n, kabul)
    _kurumlari_bul(mt, harita, kabul)
    _kisileri_bul(mt, harita, kabul, adlar)
    _adres_tamamla(n, harita, kabul, cekirdekler)

    bulgular = []
    for bas, son, kayit, ek in kabul.sirali():
        if kayit is None:
            continue
        obas, oson = mt.obas(bas), mt.oson(son)
        bulgular.append({
            "sinif": kayit["sinif"], "yer_tutucu": kayit["yer_tutucu"], "deger": kayit["deger"],
            "bas": obas, "son": oson, "satir": mt.satir(obas), "yuzey": n[bas:son],
            "yazim_farki": metin[obas:oson] != kayit["deger"],
            "saglamasiz": bool(ek.get("saglamasiz")),
            "kanit": kayit.get("kanit", ""),
        })
    return bulgular


def maskele_metin(metin, harita, adlar=(), giz=None):
    """(maskeli_metin, bulgular). `harita` bellekte güncellenir; diske yazmak çağıranın işidir."""
    bulgular = bul(metin, harita, adlar=adlar, giz=giz)
    parcalar, konum = [], 0
    for b in bulgular:
        parcalar.append(metin[konum:b["bas"]])
        parcalar.append(b["yer_tutucu"])
        konum = b["son"]
    parcalar.append(metin[konum:])
    return "".join(parcalar), bulgular


def geri_al_metin(metin, harita, izinli):
    """(açık_metin, açılan_sayısı, çözülemeyen, beklenmeyen).

    `izinli`: GÖNDERİLEN SORGUDA geçen yer tutucular — `yer_tutucu_kumesi(sorgu)` — ya da
    `TUMUNU_AC`. NEDEN ZORUNLU (karşı görüş turu): dış araçtan dönen metne eklenmiş, sorguda
    hiç geçmemiş bir "[KİŞİ-1]" haritadaki BAŞKA kişinin verisini açtırıyordu. Kapsam dışı
    yer tutucu AYNEN bırakılır ve "beklenmeyen" diye döner; kapsamda olup haritada olmayan
    "çözülemeyen"dir. "[EK-1]" gibi sınıfı bize ait olmayan köşeli ifadeye dokunulmaz."""
    sayac = {"acilan": 0}
    cozulemeyen, beklenmeyen = set(), set()

    def _degis(m):
        sinif = _SINIF_COZ.get(_sinif_katla(m.group(1)))
        if sinif is None:
            return m.group(0)
        no = int(m.group(2))
        if izinli != TUMUNU_AC and (sinif, no) not in izinli:
            beklenmeyen.add("[%s-%d]" % (sinif, no))
            return m.group(0)
        kayit = harita.coz(sinif, no)
        if kayit is None:
            cozulemeyen.add("[%s-%d]" % (sinif, no))
            return m.group(0)
        sayac["acilan"] += 1
        return kayit["deger"]

    acik = _YT_RE.sub(_degis, metin)
    return acik, sayac["acilan"], sorted(cozulemeyen), sorted(beklenmeyen)


def oz_denetim(maskeli, giz):
    """Maskeli metni süzgeçten (strict) geçirir: [(karar, desen adı)]. Yalnız desen ADI döner."""
    deny, ask = giz.tara(maskeli, "strict")
    return [("DENY", str(ad)) for _s, ad in deny] + [("ASK", str(ad)) for _s, ad in ask]


# ── CLI ──────────────────────────────────────────────────────────────────────

def _girdi_oku(yol, ad="girdi"):
    try:
        if yol == "-":
            ham = sys.stdin.buffer.read()
        else:
            with open(yol, "rb") as f:
                ham = f.read()
    except OSError as e:
        raise _Denetlenemedi("%s okunamadı (%s)" % (ad, type(e).__name__))
    try:
        metin = ham.decode("utf-8")
    except UnicodeDecodeError:
        raise _Denetlenemedi("%s UTF-8 olarak çözülemedi — Türkçe harfler tanınamaz; "
                             "dosyayı UTF-8 kaydedip yeniden deneyin" % ad)
    if not metin.strip():
        raise _Denetlenemedi("%s boş — maskelenecek / açılacak metin yok" % ad)
    return metin


_YAZILDI = {"metin": False}     # çıkış 3 iletisi "hiçbir metin basılmadı" derken yanılmasın


def _metin_yaz(metin, cikti):
    veri = metin.encode("utf-8")
    if cikti:
        atomik_yaz(cikti, veri)
        _YAZILDI["metin"] = True
        return
    # Bayt olarak yazılır: metin kipindeki satır sonu çevirisi gidiş-dönüşü bozar.
    akis = getattr(sys.stdout, "buffer", None)
    if akis is None:
        sys.stdout.write(metin)
    else:
        sys.stdout.flush()
        akis.write(veri)
        akis.flush()
    _YAZILDI["metin"] = True


def _harita_yolu(a):
    if a.harita:
        return a.harita
    return os.path.join(a.kok, *HARITA_GORELI)


def _harita_yeri_denetle(a, yol):
    """Maskeleme haritayı YAZAR: yazılacak yer baştan belli olmalı (metin basıldıktan sonra
    harita yazılamazsa yer tutucular geri açılamaz)."""
    if a.harita:
        if not os.path.isdir(os.path.dirname(os.path.abspath(yol))):
            raise _Denetlenemedi("harita yeri yok: --harita için verilen dizin bulunamadı")
        return
    if not os.path.isdir(os.path.join(a.kok, "_oa")):
        raise _Denetlenemedi(
            "harita yeri yok: '%s' altında _oa dizini bulunamadı — burası dava kökü değil. "
            "_oa oluşturulmadı. Doğru kökü --kok ile ya da harita yolunu --harita ile verin"
            % a.kok)


def _harita_yukle(yol, yoksa_bos):
    if os.path.exists(yol):
        return Harita.oku(yol)
    if yoksa_bos:
        return Harita(), None
    raise _Denetlenemedi("harita yok: %s — yer tutucular açılamaz (metin başka bir kökte "
                         "maskelenmiş olabilir; --kok ya da --harita verin)" % yol)


def _ayni_yol(a, b):
    try:
        if os.path.exists(a) and os.path.exists(b) and os.path.samefile(a, b):
            return True
    except OSError:
        pass

    def _norm(p):
        return os.path.normcase(os.path.realpath(os.path.abspath(p)))
    return _norm(a) == _norm(b)


def _sinif_ozeti(bulgular):
    ozet = {}
    for b in bulgular:
        o = ozet.setdefault(b["sinif"], {"yer_tutucu": set(), "gecis": 0})
        o["yer_tutucu"].add(b["yer_tutucu"])
        o["gecis"] += 1
    return {s: {"yer_tutucu": len(ozet[s]["yer_tutucu"]), "gecis": ozet[s]["gecis"]}
            for s in SINIFLAR if s in ozet}


def _yer_tutucu_sayilari(bulgular):
    sayi, sinif = {}, {}
    for b in bulgular:
        sayi[b["yer_tutucu"]] = sayi.get(b["yer_tutucu"], 0) + 1
        sinif[b["yer_tutucu"]] = b["sinif"]
    return [{"sinif": sinif[y], "yer_tutucu": y, "sayi": sayi[y]}
            for y in sorted(sayi, key=lambda y: (SINIFLAR.index(sinif[y]), int(y.rsplit("-", 1)[1][:-1])))]


def _rapor_bas(a, veri, satirlar, akis):
    """İnsan raporu ya da (`--json`) tek satır JSON. İkisi de asıl değer TAŞIMAZ."""
    if a.json:
        print(json.dumps(veri, ensure_ascii=False), file=akis)
        return
    print(CIZGI, file=akis)
    print("OA-GİZLİLİK — MASKE HARİTASI (kip: %s)" % veri["kip"], file=akis)
    print(CIZGI, file=akis)
    for s in satirlar:
        print(s, file=akis)
    print(UYARI_CUMLESI, file=akis)
    print(KACABILIR_UYARISI, file=akis)
    print(CIZGI, file=akis)


def _kip_maskele(a, metin):
    giz = _gizlilik_modulu()
    yol = _harita_yolu(a)
    _harita_yeri_denetle(a, yol)
    for _deneme in range(3):
        harita, ham = _harita_yukle(yol, yoksa_bos=True)
        girdideki = _yer_tutuculari(metin)
        yabanci = len({(s, n) for s, n, _b, _s in girdideki if harita.coz(s, n) is None})
        maskeli, bulgular = maskele_metin(metin, harita, adlar=a.ad, giz=giz)
        kalan = oz_denetim(maskeli, giz)
        # Kalan bulgu varken metin de harita da YAZILMAZ: hedef ortamda (PowerShell) boru
        # hattı çıkış kodunu denetlemez; çıkış 1 tek başına metnin gitmesini önlemiyordu.
        yaz = not kalan or a.yine_de_yaz
        if not yaz or not (harita.yeni or harita.degisti):
            break
        os.makedirs(os.path.dirname(os.path.abspath(yol)), exist_ok=True)
        if atomik_yaz(yol, harita.json_bayt(), beklenen_ham=ham):
            break
        # Harita biz okurken başka bir koşu tarafından değişti: taze haritayla baştan.
    else:
        raise _Denetlenemedi("harita eşzamanlı olarak değişiyor; yazılamadı — yeniden deneyin")

    korunan = len(girdideki)
    yazim_farki = sum(1 for b in bulgular if b["yazim_farki"])
    saglamasiz = sum(1 for b in bulgular if b["saglamasiz"])
    bicimden = len({b["yer_tutucu"] for b in bulgular if b["kanit"] == "bicim"})
    kod = 1 if kalan else 0
    ozet = _sinif_ozeti(bulgular)
    yeni_kayit = harita.yeni if yaz else 0
    veri = {
        "arac": ARAC, "sema": SEMA, "kip": "maskele", "cikis": kod, "metin_yazildi": yaz,
        "gecis": len(bulgular), "yeni_kayit": yeni_kayit, "yazim_farki": yazim_farki,
        "saglamasiz": saglamasiz, "bicimden_taninan_kisi": bicimden,
        "girdide_yer_tutucu": korunan, "yabanci_yer_tutucu": yabanci,
        "siniflar": ozet, "yer_tutucular": _yer_tutucu_sayilari(bulgular),
        "kalan_bulgu": {"sayi": len(kalan), "adlar": ["[%s] %s" % k for k in kalan]},
        "harita": yol, "uyari": UYARI_CUMLESI, "kacabilir": KACABILIR_UYARISI,
    }
    satirlar = []
    if bulgular:
        satirlar.append("Maskelenen geçiş: %d · yer tutucu: %d · haritaya yeni kayıt: %d"
                        % (len(bulgular), len(veri["yer_tutucular"]), yeni_kayit))
        for s, o in ozet.items():
            satirlar.append("   %s: %d yer tutucu, %d geçiş" % (s, o["yer_tutucu"], o["gecis"]))
    else:
        satirlar.append("Tanınan taraf verisi YOK (0 geçiş) — bu, metinde taraf verisi olmadığını "
                        "göstermez.")
    if yazim_farki:
        satirlar.append("[BİLGİ] %d geçiş kayıtlı yazımdan farklıydı (yalnız soyadı / harf büyüklüğü / "
                        "görünmez karakter); geri alımda haritadaki yazım döner." % yazim_farki)
    if saglamasiz:
        satirlar.append("[BİLGİ] sağlaması tutmayan %d kimlik / hesap dizisi de maskelendi "
                        "(etiketli ya da IBAN biçimli — yazım hatası olabilir)." % saglamasiz)
    if bicimden:
        satirlar.append("[BİLGİ] %d kişi yalnız yazım biçiminden tanındı (etiket / unvan / rol "
                        "sözcüğü yok): soyadı tek başına ya da küçük harfle geçerse BAĞLANMAZ; "
                        "emin olmak için adı --ad ile verin." % bicimden)
    if korunan:
        satirlar.append("[BİLGİ] girdide zaten %d yer tutucu vardı; dokunulmadı." % korunan)
    if yabanci:
        satirlar.append("[BİLGİ] bunlardan %d tanesi bu haritada YOK (başka bir haritayla maskelenmiş "
                        "metin olabilir): numaraları yeni kayda verilmedi; geri alımda açılmazlar."
                        % yabanci)
    satirlar.append("Harita: %s (müvekkil verisidir; yerelde kalır, dış araca gönderilmez)" % yol)
    if kalan:
        satirlar.append("MASKEDEN SONRA KALAN BULGU: %d — süzgeç (gizlilik_tara, strict) maskeli "
                        "metinde hâlâ şunları görüyor:" % len(kalan))
        for karar, ad in kalan:
            satirlar.append("   - [%s] %s" % (karar, ad))
        if yaz:
            satirlar.append("   --yine-de-yaz: kalan bulguya RAĞMEN metin yazıldı (AVUKAT KARARI). "
                            "Maske engelin yerine geçmez; bu metin bu hâliyle gönderilmemeli.")
        else:
            satirlar.append("   METİN YAZILMADI (ne stdout ne --cikti; harita da güncellenmedi). "
                            "Metni düzeltip yeniden koşun ya da kararı üstlenerek --yine-de-yaz verin.")
    else:
        satirlar.append("Öz denetim: süzgeç (gizlilik_tara, strict) maskeli metinde bulgu görmedi.")
    if yaz:
        _metin_yaz(maskeli, a.cikti)          # son adım: rapor hazır olmadan metin basılmaz
    _rapor_bas(a, veri, satirlar, sys.stderr)
    return kod


def _kip_geri_al(a, metin):
    yol = _harita_yolu(a)
    harita, _ham = _harita_yukle(yol, yoksa_bos=False)
    if a.tumunu_ac:
        izinli, kapsam = TUMUNU_AC, "tumu"
    else:
        izinli, kapsam = yer_tutucu_kumesi(_girdi_oku(a.sorgu, "sorgu")), "sorgu"
    acik, acilan, cozulemeyen, beklenmeyen = geri_al_metin(metin, harita, izinli)
    kod = 1 if (cozulemeyen or beklenmeyen) else 0
    veri = {
        "arac": ARAC, "sema": SEMA, "kip": "geri-al", "cikis": kod, "kapsam": kapsam,
        "acilan": acilan,
        "cozulemeyen": {"sayi": len(cozulemeyen), "yer_tutucular": cozulemeyen},
        "beklenmeyen": {"sayi": len(beklenmeyen), "yer_tutucular": beklenmeyen},
        "harita": yol, "uyari": UYARI_CUMLESI, "kacabilir": KACABILIR_UYARISI,
    }
    satirlar = ["Açılan yer tutucu geçişi: %d" % acilan]
    if a.tumunu_ac:
        satirlar.append("Kapsam: TÜMÜ (--tumunu-ac). AVUKAT KARARI — haritadaki herkes açılabilir: "
                        "dönen metne sonradan eklenmiş yer tutucular da açılır.")
    else:
        satirlar.append("Kapsam: gönderilen sorguda geçen %d yer tutucu (--sorgu)." % len(izinli))
    if not acilan and not cozulemeyen and not beklenmeyen:
        satirlar.append("[BİLGİ] girdide açılacak yer tutucu bulunmadı; metin aynen yazıldı.")
    if beklenmeyen:
        satirlar.append("BEKLENMEYEN YER TUTUCU: %d — gönderilen sorguda YOKTU, açılmadı, AYNEN "
                        "bırakıldı:" % len(beklenmeyen))
        satirlar.append("   " + ", ".join(beklenmeyen))
        satirlar.append("   (dönen metne dışarıda eklenmiş olabilir; açılsaydı haritadaki başka "
                        "kişinin verisi görünürdü.)")
    if cozulemeyen:
        satirlar.append("ÇÖZÜLEMEYEN YER TUTUCU: %d — haritada yok, AYNEN bırakıldı:" % len(cozulemeyen))
        satirlar.append("   " + ", ".join(cozulemeyen))
        satirlar.append("   (başka bir kökün haritasıyla maskelenmiş ya da dış araç numarayı "
                        "değiştirmiş olabilir.)")
    satirlar.append("Harita: %s (değiştirilmedi)" % yol)
    _metin_yaz(acik, a.cikti)
    _rapor_bas(a, veri, satirlar, sys.stderr)
    return kod


def _kip_tani(a, metin):
    giz = _gizlilik_modulu()
    harita, _ham = _harita_yukle(_harita_yolu(a), yoksa_bos=True)
    bulgular = bul(metin, harita, adlar=a.ad, giz=giz)       # harita yalnız bellekte değişir
    kod = 1 if bulgular else 0
    liste = [{"sinif": b["sinif"], "satir": b["satir"], "kisaltma": b["yuzey"][:2] + _UC_NOKTA}
             for b in bulgular]
    ozet = _sinif_ozeti(bulgular)
    veri = {
        "arac": ARAC, "sema": SEMA, "kip": "tani", "cikis": kod, "bulgular": liste,
        "siniflar": {s: o["gecis"] for s, o in ozet.items()}, "uyari": UYARI_CUMLESI,
        "kacabilir": KACABILIR_UYARISI,
    }
    satirlar = ["Hiçbir şey yazılmadı (harita ve girdi olduğu gibi)."]
    for b in liste:
        satirlar.append("satır %d · %s · %s" % (b["satir"], b["sinif"], b["kisaltma"]))
    if liste:
        satirlar.append("Toplam %d bulgu: %s" % (
            len(liste), ", ".join("%s %d" % (s, o["gecis"]) for s, o in ozet.items())))
    else:
        satirlar.append("Tanınan taraf verisi YOK — bu, metinde taraf verisi olmadığını göstermez.")
    _rapor_bas(a, veri, satirlar, sys.stdout)
    return kod


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog=ARAC,
        description="Layer 0 ikinci katman: taraf verisini yer tutucuya çevirir (--maskele), "
                    "dönen cevabı yerelde geri açar (--geri-al), yazmadan tanılar (--tani). "
                    "Maskeleme engelin yerine geçmez; maskeli metin gizlilik_tara süzgecinden "
                    "geçirilir ve kalan bulgu varken YAZILMAZ. Çıkış: 0 temiz · 1 kalan bulgu / "
                    "çözülemeyen ya da beklenmeyen yer tutucu · 2 argüman · 3 denetlenemedi.")
    kip = ap.add_mutually_exclusive_group(required=True)
    kip.add_argument("--maskele", action="store_true",
                     help="taraf verisini yer tutucuya çevir; haritayı güncelle")
    kip.add_argument("--geri-al", dest="geri_al", action="store_true",
                     help="yer tutucuları haritadan asıllarına çevir (haritaya dokunmaz); "
                          "--sorgu ya da --tumunu-ac ister")
    kip.add_argument("--tani", action="store_true",
                     help="hiçbir şey yazmadan bulguları listele (sınıf, satır, ilk 2 karakter)")
    ap.add_argument("--girdi", required=True, metavar="DOSYA|-",
                    help="girdi metni (UTF-8); '-' = stdin")
    ap.add_argument("--cikti", metavar="DOSYA",
                    help="metni buraya yaz (verilmezse stdout); girdiyle aynı yol olamaz")
    ap.add_argument("--kok", default=".",
                    help="dava kökü; harita <kok>/_oa/gizlilik/maske-haritasi.json (varsayılan: .)")
    ap.add_argument("--harita", metavar="YOL",
                    help="harita dosyası (verilirse --kok yerine bu kullanılır)")
    ap.add_argument("--ad", action="append", default=[], metavar="AD",
                    help='açıkça maskelenecek kişi: "Ad SOYAD" (yinelenebilir; haritaya kaydedilir)')
    ap.add_argument("--sorgu", metavar="DOSYA",
                    help="--geri-al: dış araca GÖNDERİLEN maskeli sorgu; yalnız onda geçen yer "
                         "tutucular açılır")
    ap.add_argument("--tumunu-ac", dest="tumunu_ac", action="store_true",
                    help="--geri-al: sorgu aranmadan haritadaki her yer tutucuyu aç (avukat kararı)")
    ap.add_argument("--yine-de-yaz", dest="yine_de_yaz", action="store_true",
                    help="--maskele: süzgeç kalan bulgu görse de maskeli metni yaz (avukat kararı)")
    ap.add_argument("--json", action="store_true",
                    help="raporu JSON bas (asıl değer içermez)")
    a = ap.parse_args(argv)

    if a.geri_al and a.ad:
        ap.error("--ad yalnız --maskele ve --tani ile kullanılır")
    if a.tani and a.cikti:
        ap.error("--tani hiçbir şey yazmaz; --cikti verilemez")
    if (a.sorgu or a.tumunu_ac) and not a.geri_al:
        ap.error("--sorgu ve --tumunu-ac yalnız --geri-al ile kullanılır")
    if a.yine_de_yaz and not a.maskele:
        ap.error("--yine-de-yaz yalnız --maskele ile kullanılır")
    if a.geri_al and bool(a.sorgu) == bool(a.tumunu_ac):
        ap.error("--geri-al için ya --sorgu <gönderilen maskeli sorgu dosyası> ya da --tumunu-ac "
                 "verin (ikisi birden olmaz): yalnız sorguda geçen yer tutucular açılır")
    if a.sorgu == "-":
        ap.error("--sorgu bir dosya olmalı ('-' yalnız --girdi içindir)")
    for ad in a.ad:
        if sum(1 for c in ad if c.isalpha()) < 2:
            ap.error("--ad boş ya da geçersiz: en az iki harfli bir ad verin")
    if a.cikti:
        # Girdinin, sorgunun ya da haritanın üzerine yazmak geri dönüşsüzdür.
        if a.girdi != "-" and _ayni_yol(a.girdi, a.cikti):
            ap.error("--cikti girdiyle aynı yol olamaz: girdi dosyasının üzerine yazılmaz")
        if a.sorgu and _ayni_yol(a.sorgu, a.cikti):
            ap.error("--cikti sorgu dosyasıyla aynı yol olamaz: sorgunun üzerine yazılmaz")
        if _ayni_yol(_harita_yolu(a), a.cikti):
            ap.error("--cikti harita dosyasının üzerine yazamaz")

    kip_adi = "maskele" if a.maskele else ("geri-al" if a.geri_al else "tani")
    _YAZILDI["metin"] = False
    try:
        metin = _girdi_oku(a.girdi)
        if a.cikti and not os.path.isdir(os.path.dirname(os.path.abspath(a.cikti))):
            raise _Denetlenemedi("çıktı dizini yok: %s" % a.cikti)
        if a.maskele:
            return _kip_maskele(a, metin)
        if a.geri_al:
            return _kip_geri_al(a, metin)
        return _kip_tani(a, metin)
    except (_Denetlenemedi, HaritaHatasi, SuzgecYok) as e:
        ileti = str(e)
        if isinstance(e, HaritaHatasi):
            ileti += " — harita DEĞİŞTİRİLMEDİ (okunamayan haritanın üzerine yazılmaz)"
        elif isinstance(e, SuzgecYok):
            ileti += " — kimlik sağlaması ve öz denetim yapılamaz; maskeleme yapılmadı"
    except Exception as e:      # fail-closed: yarım iş "tamam" görünmesin
        satir = e.__traceback__
        while satir is not None and satir.tb_next is not None:
            satir = satir.tb_next
        # İstisna iletisi BASILMAZ: içinde metinden bir parça (müvekkil verisi) bulunabilir.
        ileti = "beklenmeyen hata (%s, satır %s)" % (
            type(e).__name__, satir.tb_lineno if satir is not None else "?")
    if a.json:
        print(json.dumps({"arac": ARAC, "sema": SEMA, "kip": kip_adi, "cikis": 3, "hata": ileti},
                         ensure_ascii=False), file=sys.stderr)
    else:
        print("[DENETLENEMEDİ] %s. %s (çıkış 3)." % (
            ileti, "Metin yazıldıktan SONRA hata oluştu: çıktıya güvenmeyin" if _YAZILDI["metin"]
            else "Hiçbir metin basılmadı"), file=sys.stderr)
    return 3


if __name__ == "__main__":
    sys.exit(main())
