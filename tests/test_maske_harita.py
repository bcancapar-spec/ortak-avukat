# -*- coding: utf-8 -*-
"""oa-gizlilik / maske_harita.py — Layer 0'ın ikinci katmanı: TARAF VERİSİ TANIMA +
GERİ DÖNÜŞLÜ MASKELEME (avukat talimatı 2026-11-24).

NEDEN VAR: `gizlilik_tara.py` ad-soyad, adres ve e-posta desenini tanımıyor ve
maskelemesi tek yönlü (etiket numarasız, eşleme tablosu yok). Avukat içtihat ararken
olayı anlatmak zorundadır; adları elle silmek zahmetli ve hataya açıktır. Bu motor
taraf verisini yer tutucuya çevirir, haritayı yalnız yerelde tutar ve dönen cevabı
yerelde geri açar. Maskeleme ENGELİN yerine geçmez: maskeli metin süreç içinde
`gizlilik_tara.tara()`dan geçirilir (öz denetim) — maske sahte güven vermesin.

Bu dosya beş sözleşmeyi kilitler:
  (1) tanıyıcılar (her sınıf için pozitif + negatif) ve yanlış alarm freni;
  (2) emsal künyesi korunur (merci + E./K. atfı kamuya açıktır, arama için gereklidir);
  (3) harita kalıcı, atomik, fail-closed (bozuk harita EZİLMEZ; `_oa` yoksa YAZILMAZ);
  (4) CLI: çıkış kodları, stdin/stdout boru hattı, `--json`da asıl değer yok,
      cp1254 konsolda çökmeme, harita dışında yan etki yok;
  (5) yayılma freni: yalnız BİÇİMDEN tanınan ad geçtiği yerde maskelenir, «soyadı» tek
      başına aranmaz — ölçüm (2026-11-24): eklentinin kendi 157 belgesinde fren öncesi
      1.584 «kişi» bulgusunun çoğu vurgulu tek sözcüktü. Metin diziyi özel ad gibi
      kullandığı an (rol sözcüğü, kesme eki, cümle ortasında büyük harf) kayıt güçlenir.

TÜM VERİ KURGUSALDIR (anayasa m.7): adlar uydurma sözcüklerdir (Kurgu / Hayali /
SENTETİKOĞLU …), kimlik ve hesap numaraları yalnız sağlama algoritmasını tutturan
uydurma dizilerdir, dosya numaraları 2099 yıllıdır. Ağ yok; yalnız `tmp_path`.
"""
import ast
import importlib.util
import json
import os
import pathlib
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SCRIPTLER = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-gizlilik" / "scripts"
SCRIPT = SCRIPTLER / "maske_harita.py"
SUZGEC = SCRIPTLER / "gizlilik_tara.py"

UYARI = "Ad tanıma eksiksiz değildir; dışarı göndermeden önce maskeli metni okuyun."
KALAN = "MASKEDEN SONRA KALAN BULGU"

_MODUL = {}


def _mh():
    """Motoru dosya yolundan, benzersiz adla yükler (tests/README.md §1). Tembel:
    motor yokken her test KENDİ adıyla kırmızı yansın (toplama hatası tek satır olurdu)."""
    if "mh" not in _MODUL:
        assert SCRIPT.is_file(), "maske_harita.py yok: %s" % SCRIPT
        spec = importlib.util.spec_from_file_location("_test_maske_harita", SCRIPT)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _MODUL["mh"] = mod
    return _MODUL["mh"]


def _giz():
    if "giz" not in _MODUL:
        spec = importlib.util.spec_from_file_location("_test_maske_harita_giz", SUZGEC)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _MODUL["giz"] = mod
    return _MODUL["giz"]


def _maskele(metin, adlar=(), harita=None):
    mh = _mh()
    h = harita if harita is not None else mh.Harita()
    cikti, bulgular = mh.maskele_metin(metin, h, adlar=adlar)
    return cikti, bulgular, h


def _siniflar(bulgular):
    return [b["sinif"] for b in bulgular]


def _geri_al(metin, harita, sorgu=None):
    """Süreç içi geri alma. Kapsam verilmezse metnin KENDİSİ sorgudur (gidiş-dönüş sınaması):
    geri alma yalnız gönderilen sorguda geçen yer tutucuları açar."""
    mh = _mh()
    izinli = mh.yer_tutucu_kumesi(metin if sorgu is None else sorgu)
    acik, n, cozulemeyen, beklenmeyen = mh.geri_al_metin(metin, harita, izinli)
    if sorgu is None:
        assert beklenmeyen == []
    return acik, n, cozulemeyen


def _harita_gidis_donus(harita, dizin):
    """Haritayı diske yazılacak baytlara çevirip geri okur (kalıcılık bayt düzeyinde sınansın)."""
    yol = pathlib.Path(dizin) / "gidis-donus.json"
    yol.write_bytes(harita.json_bayt())
    return _mh().Harita.oku(str(yol))


def _kos(args, girdi=None, cwd=None, env=None, betik=None):
    """CLI koşumu — BAYT düzeyinde: gidiş-dönüş eşitliği satır sonu çevirisine kurban gitmesin.
    Betik yoksa yorumlayıcı da 2 döner; «çıkış 2» bekleyen test boşuna yeşermesin diye
    varlık burada şart koşulur."""
    assert pathlib.Path(betik or SCRIPT).is_file(), "betik yok: %s" % (betik or SCRIPT)
    cp = subprocess.run([sys.executable, str(betik or SCRIPT)] + [str(a) for a in args],
                        input=girdi, capture_output=True, cwd=str(cwd) if cwd else None,
                        env=env, timeout=120)
    return cp.returncode, cp.stdout, cp.stderr.decode("utf-8", "replace")


def _iban(bban22):
    """Kurgusal TR IBAN: 22 haneli BBAN için mod-97 kontrol hanesini HESAPLAR (ISO 13616)."""
    assert len(bban22) == 22 and bban22.isdigit()
    kontrol = 98 - (int(bban22 + "292700") % 97)   # T=29, R=27, "00"
    return "TR%02d%s" % (kontrol, bban22)


def _tckn(ilk9):
    """Kurgusal TCKN: ilk 9 haneden 10. ve 11. haneyi resmî sağlama kuralıyla türetir."""
    d = [int(c) for c in ilk9]
    d10 = (sum(d[0:9:2]) * 7 - sum(d[1:8:2])) % 10
    d11 = (sum(d) + d10) % 10
    return ilk9 + str(d10) + str(d11)


IBAN_GECERLI = _iban("0009900000000000000001")
IBAN_BOZUK = IBAN_GECERLI[:-1] + ("2" if IBAN_GECERLI[-1] != "2" else "3")
TCKN_GECERLI = _tckn("100000001")      # 10000000146 — depodaki kurgusal örnekle aynı
TCKN_IKINCI = _tckn("200000002")
TCKN_BOZUK = "12345678901"
VKN_GECERLI = "1234567890"
VKN_BOZUK = "1234567891"

TEMIZ_METIN = ("Kurgu SENTETİKOĞLU ile Sentetik Gıda Ltd. Şti. arasındaki kira "
               "sözleşmesi feshedildi.\n")


@pytest.fixture
def kok(tmp_path):
    """Sentetik dava kökü: yalnız `_oa/` iskeleti (harita dizinini motor kendisi açar)."""
    k = tmp_path / "dava"
    (k / "_oa").mkdir(parents=True)
    return k


def _harita_yolu(kok):
    return kok / "_oa" / "gizlilik" / "maske-haritasi.json"


def _agac(kok):
    return sorted(p.relative_to(kok).as_posix() for p in kok.rglob("*"))


# ═══════════════════════════════════════════════════════════════════════════
# 1. KİŞİ
# ═══════════════════════════════════════════════════════════════════════════

def test_kurgusal_yardimci_degerler_gercekten_saglamayi_tutturur():
    """Fikstür ölü olmasın: uydurma kimlik/hesap dizileri süzgecin doğrulayıcılarından geçer."""
    giz = _giz()
    assert giz.tckn_gecerli(TCKN_GECERLI) and giz.tckn_gecerli(TCKN_IKINCI)
    assert not giz.tckn_gecerli(TCKN_BOZUK)
    assert giz.iban_gecerli(IBAN_GECERLI) and not giz.iban_gecerli(IBAN_BOZUK)
    assert TCKN_GECERLI == "10000000146"


def test_kisi_ad_ve_buyuk_harfli_soyad_deseni():
    cikti, bulgular, _h = _maskele("Müvekkil Kurgu Deneme SENTETİKOĞLU ile görüşüldü.")
    assert cikti == "Müvekkil [KİŞİ-1] ile görüşüldü."
    assert _siniflar(bulgular) == ["KİŞİ"]
    assert bulgular[0]["deger"] == "Kurgu Deneme SENTETİKOĞLU"


def test_kisi_turkce_harfler_tam_desteklenir():
    cikti, _b, _h = _maskele("Dün Şükrü Çağrı ÖZGÜNIŞIK ve İpek Gül ÜÇÜNCÜOĞLU dinlendi.")
    assert "ÖZGÜNIŞIK" not in cikti and "ÜÇÜNCÜOĞLU" not in cikti
    assert "Çağrı" not in cikti and "İpek" not in cikti
    assert cikti.count("[KİŞİ-") == 2


def test_kisi_iki_soyadli_yazim():
    cikti, _b, _h = _maskele("Tanık Hayali SENTETİKOĞLU DENEMECİ dinlendi.")
    assert cikti == "Tanık [KİŞİ-1] dinlendi."


@pytest.mark.parametrize("onek, ad", [
    ("Av.", "Kurgu Sentetikoğlu"),
    ("Av.", "KURGU SENTETİKOĞLU"),
    ("Dr.", "Hayali DENEMECİ"),
    ("Prof. Dr.", "Hayali Denemeci"),
    ("Doç. Dr.", "Kurgu Hayali Sentetikoğlu"),
    ("Uzm. Dr.", "Hayali Denemeci"),
    ("Hâkim", "Kurgu Sentetikoğlu"),
    ("Bilirkişi", "Hayali Denemeci"),
])
def test_kisi_unvan_oneki_ipucudur_ama_adin_parcasi_degildir(onek, ad):
    cikti, bulgular, _h = _maskele("Dosyayı %s %s inceledi." % (onek, ad))
    assert cikti == "Dosyayı %s [KİŞİ-1] inceledi." % onek
    assert bulgular[0]["deger"] == ad


@pytest.mark.parametrize("etiket", [
    "DAVACI", "DAVALI", "VEKİLİ", "MÜDAFİİ", "SANIK", "ŞÜPHELİ", "MÜŞTEKİ", "KATILAN",
    "MAĞDUR", "ALACAKLI", "BORÇLU", "TANIK", "İHBAR OLUNAN", "FERİ MÜDAHİL",
])
def test_kisi_taraf_blogu_etiketinden_sonra_gelen_ad(etiket):
    """Taraf bloğunda ad çoğu zaman TAMAMEN büyük yazılır — (a) deseni yakalayamaz, etiket yakalar."""
    cikti, bulgular, _h = _maskele("%s : KURGU SENTETİKOĞLU\nKONU : Alacak\n" % etiket)
    assert cikti == "%s : [KİŞİ-1]\nKONU : Alacak\n" % etiket
    assert _siniflar(bulgular) == ["KİŞİ"]


def test_kisi_etiketten_sonra_baslik_harfli_ad_ve_unvan():
    cikti, _b, _h = _maskele("Davacı: Kurgu Sentetikoğlu\nVekili: Av. Hayali Denemeci\n")
    assert cikti == "Davacı: [KİŞİ-1]\nVekili: Av. [KİŞİ-2]\n"


def test_kisi_etiketten_sonra_kamu_kurumu_kisi_sanilmaz():
    for satir in ("DAVALI : Sosyal Güvenlik Kurumu Başkanlığı",
                  "DAVALI : Hazine ve Maliye Bakanlığı",
                  "DAVALI : Denizli Büyükşehir Belediyesi Başkanlığı",
                  "MÜŞTEKİ : Karayolları Genel Müdürlüğü"):
        cikti, bulgular, _h = _maskele(satir + "\n")
        assert cikti == satir + "\n", satir
        assert bulgular == [], satir


def test_kisi_ad_bayragi_metnin_her_yerinde_ve_yazim_farkiyla_maskeler():
    metin = ("kurgu sentetikoğlu geldi. KURGU SENTETİKOĞLU imzaladı. "
             "Kurgu Sentetikoğlu ödedi.")
    cikti, bulgular, _h = _maskele(metin, adlar=["Kurgu SENTETİKOĞLU"])
    assert cikti == "[KİŞİ-1] geldi. [KİŞİ-1] imzaladı. [KİŞİ-1] ödedi."
    assert len(bulgular) == 3


def test_kisi_kesme_isaretli_ek_yer_tutucunun_disinda_kalir():
    cikti, _b, _h = _maskele("Kurgu SENTETİKOĞLU'nun borcu, Kurgu SENTETİKOĞLU\u2019na bildirildi.")
    assert cikti == "[KİŞİ-1]'nun borcu, [KİŞİ-1]\u2019na bildirildi."


def test_kisi_yalniz_soyadi_tek_kisiye_aitse_ayni_yer_tutucuya_baglanir():
    metin = "Davalı Kurgu SENTETİKOĞLU kiracıdır. SENTETİKOĞLU'nun ve Sentetikoğlu'nun borcu vardır."
    cikti, _b, _h = _maskele(metin)
    assert cikti == "Davalı [KİŞİ-1] kiracıdır. [KİŞİ-1]'nun ve [KİŞİ-1]'nun borcu vardır."


def test_yayilma_freni_bicimden_taninan_ad_yalniz_kendi_yaziminda_maskelenir():
    """NEDEN VAR (ölçüm 2026-11-24): eklentinin kendi belgelerinde 1.584 «kişi» bulgusunun
    çoğu, cümle başı sözcük + vurgulu büyük sözcükten («Senet SAHTEDİR») türeyen kaydın
    «soyadı»nın tek başına her yerde aranmasıydı. Yalnız BİÇİMDEN tanınan ad kendi geçtiği
    yerde maskelenir; «soyadı» tek başına ve küçük harfli yazımı BAĞLANMAZ — tek yanlış alarm
    bütün metne ve sonraki koşulara yayılmasın."""
    metin = ("Senet SAHTEDİR. Kısacası, Senet SAHTEDİR ve imza da SAHTEDİR; "
             "senet sahtedir, Sahtedir bu.")
    cikti, bulgular, h = _maskele(metin)
    assert cikti == ("[KİŞİ-1]. Kısacası, [KİŞİ-1] ve imza da SAHTEDİR; "
                     "senet sahtedir, Sahtedir bu.")
    assert [b["kanit"] for b in bulgular] == ["bicim", "bicim"]
    assert h.kayitlar[0]["kanit"] == "bicim"


def test_cekimli_eylemli_vurgu_kisi_sanilmaz():
    metin = ("Dava ZAMANAŞIMINA uğramıştır; Talep HAKSIZDIR, Borç ÖDENMİŞTİR. "
             "İşlem YAPILMAKTADIR ve Karar VERİLMELİDİR.")
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


def test_kisi_meslek_tasiyabilen_etiket_ve_baglacli_ikinci_dizi_yayilmaz():
    """«Bilirkişi: İnşaat Mühendisi» ve «… ve Müteselsil Kefiller»: etiket ardında ad da olabilir
    meslek / tamlama da. Büyük harfli soyadı yoksa dizi yerinde maskelenir (ad ise sızmasın)
    ama biçim kademesinde kalır (tamlama ise sözcükleri metnin her yerinde aranmasın)."""
    cikti, bulgular, _h = _maskele(
        "Bilirkişi: İnşaat Mühendisi\nİnşaat ruhsatı ve Mühendisi raporu dosyadadır.\n")
    assert cikti == "Bilirkişi: [KİŞİ-1]\nİnşaat ruhsatı ve Mühendisi raporu dosyadadır.\n"
    assert [b["kanit"] for b in bulgular] == ["bicim"]
    cikti, bulgular, _h = _maskele(
        "BORÇLU: Kurgu SENTETİKOĞLU ve Müteselsil Kefiller\nMüteselsil borç ve Kefiller ayrıdır.\n")
    assert cikti == "BORÇLU: [KİŞİ-1] ve [KİŞİ-2]\nMüteselsil borç ve Kefiller ayrıdır.\n"
    assert [b["kanit"] for b in bulgular] == ["guclu", "bicim"]


def test_bicimden_taninan_ad_ipucu_gorulunce_guclenir_ve_her_yazimda_baglanir(tmp_path):
    """Biçimden tanınan kayıt, metin onu özel ad gibi kullandığı an (burada rol sözcüğü)
    kalıcı olarak güçlenir: yalnız soyadı ve küçük harfli yazımı da aynı yer tutucuya bağlanır."""
    mh = _mh()
    h = mh.Harita()
    c1, _b = mh.maskele_metin("Kurgu SENTETİKOĞLU geldi. Sonra SENTETİKOĞLU gitti.", h)
    assert c1 == "[KİŞİ-1] geldi. Sonra SENTETİKOĞLU gitti."
    assert h.kayitlar[0]["kanit"] == "bicim" and not h.degisti
    c2, _b = mh.maskele_metin(
        "Davalı Kurgu SENTETİKOĞLU itiraz etti; SENTETİKOĞLU sonra vazgeçti, "
        "kurgu sentetikoğlu imzaladı.", h)
    assert c2 == "Davalı [KİŞİ-1] itiraz etti; [KİŞİ-1] sonra vazgeçti, [KİŞİ-1] imzaladı."
    assert h.kayitlar[0]["kanit"] == "guclu" and h.degisti
    h2, _ham = _harita_gidis_donus(h, tmp_path)
    assert h2.kayitlar[0]["kanit"] == "guclu"


@pytest.mark.parametrize("metin, beklenen", [
    # cümle ORTASINDA büyük harfle başlayan dizi özel addır
    ("Olayda adı geçen Kurgu SENTETİKOĞLU sonradan ayrılmış, SENTETİKOĞLU bir daha dönmemiştir.",
     "Olayda adı geçen [KİŞİ-1] sonradan ayrılmış, [KİŞİ-1] bir daha dönmemiştir."),
    # dizinin ardında kesme işaretli ek
    ("Kurgu SENTETİKOĞLU'nun payı devredilmiş; SENTETİKOĞLU devre karşı çıkmıştır.",
     "[KİŞİ-1]'nun payı devredilmiş; [KİŞİ-1] devre karşı çıkmıştır."),
    # yalnız soyadının önünde rol sözcüğü
    ("Kurgu SENTETİKOĞLU geldi. Sonra sanık SENTETİKOĞLU kaçtı ve SENTETİKOĞLU yakalandı.",
     "[KİŞİ-1] geldi. Sonra sanık [KİŞİ-1] kaçtı ve [KİŞİ-1] yakalandı."),
])
def test_kisi_baglam_ipuclari_soyadi_baglamasini_acar(metin, beklenen):
    cikti, _b, _h = _maskele(metin)
    assert cikti == beklenen


def test_kisi_yalniz_soyadi_iki_kisiye_aitse_birine_BAGLANMAZ_ama_maskelenir():
    """Aile davası: aynı soyadı iki kişi taşıyor. Çıplak soyadı birine bağlamak yanlış kişiyi
    geri açar; maskesiz bırakmak sızıntıdır → kendi yer tutucusunu alır."""
    metin = ("Kurgu SENTETİKOĞLU ile Hayali SENTETİKOĞLU kardeştir. "
             "SENTETİKOĞLU ailesi taşınmazı devretmiştir.")
    cikti, _b, h = _maskele(metin)
    assert "SENTETİKOĞLU" not in cikti
    assert cikti.startswith("[KİŞİ-1] ile [KİŞİ-2] kardeştir. [KİŞİ-3] ailesi")
    acik, _n, cozulemeyen = _geri_al(cikti, h)
    assert acik == metin and cozulemeyen == []


def test_kisi_soyadi_il_adiyla_cakisirsa_mahkeme_adi_bozulmaz():
    metin = ("Davacı Deneme AYDIN alacaklıdır. Dava Aydın 2. Asliye Hukuk Mahkemesi önündedir; "
             "AYDIN ıslah etmiş, Aydın Barosu levhasına kayıtlı vekili imzalamıştır.")
    cikti, _b, _h = _maskele(metin)
    assert cikti == ("Davacı [KİŞİ-1] alacaklıdır. Dava Aydın 2. Asliye Hukuk Mahkemesi önündedir; "
                     "[KİŞİ-1] ıslah etmiş, Aydın Barosu levhasına kayıtlı vekili imzalamıştır.")


def test_kisi_daha_uzun_ad_baska_kisidir_kisaya_KATILMAZ():
    """Baba «Kurgu SOYAD», oğul «Hayali Kurgu SOYAD»: oğul babanın yer tutucusuna
    «Hayali [KİŞİ-1]» diye bağlanırsa hem ad sızar hem geri açılış yanlış olur."""
    h = _mh().Harita()
    _maskele("Kurgu SENTETİKOĞLU kiraya verendir.", harita=h)
    cikti, _b, _h = _maskele("Hayali Kurgu SENTETİKOĞLU ise kiracıdır.", harita=h)
    assert cikti == "[KİŞİ-2] ise kiracıdır."
    acik, _n, _c = _geri_al(cikti, h)
    assert acik == "Hayali Kurgu SENTETİKOĞLU ise kiracıdır."


def test_kisi_tamami_buyuk_ad_bilinen_soyadla_yeni_kisi_olur():
    metin = "Kurgu SENTETİKOĞLU ve eşi HAYALİ SENTETİKOĞLU birlikte kefildir."
    cikti, _b, _h = _maskele(metin)
    assert cikti == "[KİŞİ-1] ve eşi [KİŞİ-2] birlikte kefildir."


@pytest.mark.parametrize("metin", [
    "T.C.",
    "T.C.\nDENİZLİ 2. ASLİYE HUKUK MAHKEMESİ\n",
    "YARGITAY 12. HUKUK DAİRESİ",
    "CUMHURİYET BAŞSAVCILIĞI",
    "Denizli CUMHURİYET BAŞSAVCILIĞI makamına sunulmuştur.",
    "AÇIKLAMALAR",
    "SONUÇ VE İSTEM",
    "HUKUKİ NEDENLER",
    "Türk Borçlar KANUNU hükümleri uygulanır.",
    "Türk Ceza KANUNU uyarınca",
    "Hukuk Muhakemeleri Kanunu HMK m.119 gereğince",
    "Yukarıda TBK m.49, CMK m.223 ve İİK m.67 anılmıştır.",
    "Yargıtay HGK kararı ile Anayasa Mahkemesi AYM kararı birlikte değerlendirilir.",
    "İcra İflas Kanunu İİK ve Borçlar Kanunu TBK",
    "15 Ocak 2099 Pazartesi günü",
    "Ocak AYINDA ödeme yapılmıştır.",
    "Mart SALI günü ile Kasım AYI kirası",
    "Cumartesi GÜNÜ teslim edilmiştir.",
    "Duruşma günü 12 Mayıs 2099 CUMA olarak belirlenmiştir.",
    "Asliye Hukuk MAHKEMESİ ile Bölge Adliye MAHKEMESİ",
    "Sosyal Güvenlik KURUMU kayıtları",
    "Bilirkişi RAPORU ve Bilirkişi Raporu dosyadadır.",
    "Hâkim Bey duruşmayı erteledi.",
    "Av. K. m.36 sır saklama yükümlülüğünü düzenler.",
    "Davalı KESİNLİKLE bu borcu ödememiştir.",
    "Bu AÇIKÇA hukuka aykırıdır.",
    "Sayın Mahkemenizden talebimizdir.",
    "BİLİRKİŞİ RAPORUNA KARŞI BEYANLARIMIZ",
    "HÂKİMİN REDDİ TALEBİ",
    "NOTER ONAYLI VEKÂLETNAME",
    "Noter Tasdikli Suret ibraz edilmiştir.",
    "Arabulucu Son Tutanağı düzenlenmiştir.",
    "Savcı Bey mütalaasını sunmuştur.",
    "KOD-OP. KURGUSAL listesi",
    "Müvekkil İŞÇİ olarak çalışmıştır; Davalı İŞVEREN ödeme yapmamıştır.",
    "Sanık HAKKINDA beraat kararı verilmiştir.",
    "DELİLLER : Kira Sözleşmesi, İhtarname, Tanık Beyanları, Bilirkişi İncelemesi",
    "SONUÇ VE İSTEM : Yukarıda açıklanan nedenlerle davanın KABULÜNE karar verilmesi",
])
def test_yanlis_alarm_freni_mahkeme_kurum_baslik_kanun_takvim(metin):
    """Mahkeme / kurum / başlık / kanun adları, kanun kısaltmaları, ay ve gün adları kişi
    SANILMAZ: metin aynen kalır, hiçbir bulgu üretilmez."""
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin
    assert bulgular == []


def test_kisi_yazim_farki_geri_acilista_kayitli_yazima_doner():
    """Bilinen sınır kilidi: aynı kişi aynı yer tutucuyu aldığı için yazım farkı (küçük harf,
    yalnız soyadı) geri açılışta haritadaki KAYITLI yazıma döner. Bayt bayt gidiş-dönüş
    yalnız kayıtlı yazımla geçen yerlerde sağlanır; motor bu farkı sayar."""
    mh = _mh()
    h = mh.Harita()
    cikti, bulgular = mh.maskele_metin("Tanık Kurgu SENTETİKOĞLU geldi; kurgu sentetikoğlu gitti.", h)
    acik, _n, _c = _geri_al(cikti, h)
    assert acik == "Tanık Kurgu SENTETİKOĞLU geldi; Kurgu SENTETİKOĞLU gitti."
    assert [b["yazim_farki"] for b in bulgular] == [False, True]


# ═══════════════════════════════════════════════════════════════════════════
# 2. KURUM
# ═══════════════════════════════════════════════════════════════════════════

@pytest.mark.parametrize("unvan", [
    "Sentetik Gıda Sanayi ve Ticaret A.Ş.",
    "Sentetik Gıda Sanayi ve Ticaret Anonim Şirketi",
    "Kurgu Yapı İnşaat Ltd. Şti.",
    "Kurgu Yapı İnşaat Limited Şirketi",
    "KURGU YAPI İNŞ. SAN. VE TİC. LTD. ŞTİ.",
    "S.S. Hayali Konut Yapı Kooperatifi",
    "Hayali Eğitim ve Kültür Vakfı",
    "Kurgu Dayanışma Derneği",
])
def test_kurum_ticaret_unvani_maskelenir_sifat_disarida_kalir(unvan):
    cikti, bulgular, _h = _maskele("Davalı %s aleyhine takip yapılmıştır." % unvan)
    assert cikti == "Davalı [KURUM-1] aleyhine takip yapılmıştır."
    assert bulgular[0]["sinif"] == "KURUM" and bulgular[0]["deger"] == unvan


def test_kurum_iyelik_eki_disarida_kalir_ve_ayni_kurum_ayni_yer_tutucuyu_alir():
    metin = "Kurgu Yapı A.Ş.'nin borcu vardır. Borçlu Kurgu Yapı A.Ş. ödeme yapmamıştır."
    cikti, _b, _h = _maskele(metin)
    assert cikti == "[KURUM-1]'nin borcu vardır. Borçlu [KURUM-1] ödeme yapmamıştır."


def test_kurum_kisi_adiyla_baslayan_unvan_tek_kurumdur():
    cikti, bulgular, _h = _maskele("Alacaklı Kurgu SENTETİKOĞLU İnşaat Ltd. Şti. takip başlattı.")
    assert cikti == "Alacaklı [KURUM-1] takip başlattı."
    assert _siniflar(bulgular) == ["KURUM"]


@pytest.mark.parametrize("metin", [
    "Sosyal Güvenlik Kurumu Başkanlığı kayıtları celp edilmelidir.",
    "Denizli Büyükşehir Belediyesi ile Hazine ve Maliye Bakanlığı",
    "Denizli 2. Asliye Hukuk Mahkemesi ve Yargıtay 3. Hukuk Dairesi",
    "Türkiye Barolar Birliği ile Denizli Barosu Başkanlığı",
    "Karayolları Genel Müdürlüğü ve Tapu ve Kadastro Genel Müdürlüğü",
    "bir derneği ya da vakfı bulunmamaktadır.",
])
def test_kurum_kamu_kurumu_ve_mahkeme_MASKELENMEZ(metin):
    """İçtihat araması merci ve idare adına ihtiyaç duyar; bunlar taraf sırrı değildir."""
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


# ═══════════════════════════════════════════════════════════════════════════
# 3. ADRES
# ═══════════════════════════════════════════════════════════════════════════

def test_adres_etiketli_satirin_tamami_maskelenir():
    metin = "Adres: Kurgu Mah. 100. Sk. No: 5 Kat: 2 Daire: 4 Hayalikent/DENİZLİ\nKONU: Alacak\n"
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == "Adres: [ADRES-1]\nKONU: Alacak\n"
    assert _siniflar(bulgular) == ["ADRES"]


def test_adres_etiketsiz_en_az_iki_kalip_tasiyan_parca():
    metin = "Borçlu, Kurgu Mah. Sentetik Cad. No: 12 Hayalikent/DENİZLİ adresinde oturmaktadır."
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == "Borçlu, [ADRES-1] adresinde oturmaktadır."
    assert bulgular[0]["deger"] == "Kurgu Mah. Sentetik Cad. No: 12 Hayalikent/DENİZLİ"


def test_adres_uzun_yazim_mahallesi_sokak_bulvari():
    metin = "Dava konusu taşınmaz Hayali Mahallesi Kurgu Bulvarı No: 7 D: 3 üzerindedir."
    cikti, _b, _h = _maskele(metin)
    assert cikti == "Dava konusu taşınmaz [ADRES-1] üzerindedir."


def test_adres_sifat_sozcugu_ve_kisi_adi_adresin_icine_cekilmez():
    metin = "Davalı Kurgu SENTETİKOĞLU Hayali Mah. 12 Sk. No: 3 adresinde oturur."
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == "Davalı [KİŞİ-1] [ADRES-1] adresinde oturur."
    assert [b["deger"] for b in bulgular] == ["Kurgu SENTETİKOĞLU", "Hayali Mah. 12 Sk. No: 3"]
    cikti, bulgular, _h = _maskele(
        "Tebligat Kurgu Mahallesi, Sentetik Sokak, No:5, Kat:2, Daire:3, Hayalikent / Denizli "
        "adresine yapılmıştır.")
    assert cikti == "Tebligat [ADRES-1] adresine yapılmıştır."


@pytest.mark.parametrize("metin", [
    "Mahallesi sakinleri toplanmıştır.",
    "Kaza Kurgu Caddesi üzerinde meydana gelmiştir.",
    "Karar No: 7 sayılı işlem ile Kat: 3 ibaresi ayrı belgelerdedir; aralarında bağ yoktur, "
    "birbirinden bağımsız iki ayrı kayıttır.",
    "Yargıtay 3. HD, E. 2099/1, K. 2099/2 sayılı kararı",
    "Davacı/Davalı sıfatı ve Esas/Karar bilgisi",
])
def test_adres_tek_kalip_ya_da_adres_olmayan_yazim_maskelenmez(metin):
    cikti, bulgular, _h = _maskele(metin)
    assert "ADRES" not in _siniflar(bulgular)
    assert cikti == metin


def test_adres_eposta_adresi_etiketi_adres_sayilmaz():
    cikti, bulgular, _h = _maskele("E-posta Adresi: deneme@ornek.example\n")
    assert cikti == "E-posta Adresi: [EPOSTA-1]\n"
    assert _siniflar(bulgular) == ["EPOSTA"]


# ═══════════════════════════════════════════════════════════════════════════
# 4. TEL · EPOSTA · KEP · UETS
# ═══════════════════════════════════════════════════════════════════════════

@pytest.mark.parametrize("tel", [
    "0555 000 00 01", "05550000001", "+90 555 000 00 01", "+905550000001",
    "0 258 000 00 01", "(0258) 000 00 01", "0312 000 00 01", "0462-000-00-01",
])
def test_tel_gsm_ve_sabit_hat(tel):
    cikti, bulgular, _h = _maskele("Telefon: %s numaradan aranmıştır." % tel)
    assert cikti == "Telefon: [TEL-1] numaradan aranmıştır."
    assert bulgular[0]["deger"] == tel


@pytest.mark.parametrize("metin", [
    "Bedel 100.000,00 TL olarak belirlenmiştir.",
    "6100 sayılı Kanun ve 2099/123456 sayılı işlem",
    "Sıra 12345678 ile 0155 numaralı kalem",
    "Tarih 01.02.2099, saat 10.30",
])
def test_tel_olmayan_sayilar_telefon_sanilmaz(metin):
    cikti, bulgular, _h = _maskele(metin)
    assert "TEL" not in _siniflar(bulgular) and cikti == metin


def test_eposta_ve_kep_ayri_siniflardir():
    metin = "Yazışma deneme@ornek.example adresinden, tebligat kurgu.buro@hs01.kep.tr adresinden."
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == "Yazışma [EPOSTA-1] adresinden, tebligat [KEP-1] adresinden."
    assert _siniflar(bulgular) == ["EPOSTA", "KEP"]


def test_eposta_olmayan_at_isareti_maskelenmez():
    metin = ("Birim fiyat 5 @ 10 TL; kullanıcı adı @kurgu olarak yazılmıştır; "
             "paket-adi@1.2.3 sürümü kurulmuştur.")
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


def test_uets_adresi_bes_bes_bes():
    cikti, bulgular, _h = _maskele("UETS adresi 12345-67890-12345 olarak kayıtlıdır.")
    assert cikti == "UETS adresi [UETS-1] olarak kayıtlıdır."
    assert _siniflar(bulgular) == ["UETS"]


@pytest.mark.parametrize("metin", [
    "Parça kodu 1234-5678-9012 ve 12345-67890 ayrı kalemlerdir.",
    "Seri 123456-67890-12345 olarak basılmıştır.",
])
def test_uets_bicimine_uymayan_dizi_maskelenmez(metin):
    _c, bulgular, _h = _maskele(metin)
    assert "UETS" not in _siniflar(bulgular)


# ═══════════════════════════════════════════════════════════════════════════
# 5. IBAN · TCKN · VKN · MERSİS · PLAKA
# ═══════════════════════════════════════════════════════════════════════════

def test_iban_bitisik_ve_boslukla_gruplu():
    gruplu = " ".join(IBAN_GECERLI[i:i + 4] for i in range(0, 26, 4))
    for yazim in (IBAN_GECERLI, gruplu):
        cikti, bulgular, _h = _maskele("Ödeme %s hesabına yapılacaktır." % yazim)
        assert cikti == "Ödeme [IBAN-1] hesabına yapılacaktır.", yazim
        assert _siniflar(bulgular) == ["IBAN"]


def test_iban_bicimine_uymayan_dizi_maskelenmez():
    metin = "Kod TR12 ve TR1234567890 ayrı referanslardır."
    cikti, bulgular, _h = _maskele(metin)
    assert "IBAN" not in _siniflar(bulgular) and cikti == metin


def test_iban_saglamasi_tutmayan_bicim_de_maskelenir():
    """Sapma kilidi (müvekkil için güvenli yön): TR + 24 hane biçimi başka bir şey olamaz;
    OCR ile bozulmuş gerçek hesap numarası boru hattından dışarı çıkmasın (süzgecin
    «biçim tutuyorsa engel sürer» doktriniyle aynı yön)."""
    cikti, bulgular, _h = _maskele("Hesap %s olarak yazılmıştır." % IBAN_BOZUK)
    assert IBAN_BOZUK not in cikti
    assert _siniflar(bulgular) == ["IBAN"]


def test_tckn_saglamayi_tutan_onbir_hane():
    cikti, bulgular, _h = _maskele("Kimlik numarası %s olan kişi" % TCKN_GECERLI)
    assert cikti == "Kimlik numarası [TCKN-1] olan kişi"
    assert _siniflar(bulgular) == ["TCKN"]


def test_tckn_saglamayi_tutmayan_etiketsiz_dizi_TCKN_sayilmaz():
    cikti, bulgular, _h = _maskele("Sıra numarası %s olan kalem" % TCKN_BOZUK)
    assert "TCKN" not in _siniflar(bulgular)
    assert TCKN_BOZUK in cikti


def test_tckn_etiketli_onbir_hane_saglama_tutmasa_da_maskelenir():
    for etiket in ("T.C. Kimlik No", "TC Kimlik Numarası", "TCKN", "T.C.K.N", "Kimlik No"):
        cikti, _b, _h = _maskele("%s: %s\n" % (etiket, TCKN_BOZUK))
        assert cikti == "%s: [TCKN-1]\n" % etiket, etiket


def test_vkn_saglama_algoritmasi_gecerli_ve_gecersiz_ornek():
    mh = _mh()
    assert mh.vkn_gecerli(VKN_GECERLI) is True
    assert mh.vkn_gecerli(VKN_BOZUK) is False
    assert mh.vkn_gecerli("123456789") is False       # 9 hane
    assert mh.vkn_gecerli("12345678901") is False     # 11 hane
    assert mh.vkn_gecerli("12345abc90") is False
    # Regresyon kilidi (algoritmanın DOĞRULUK kanıtı değildir; kaynak sınırı motorun
    # docstring'inde): uydurma ön eklerin tek geçerli sağlama hanesi sabit kalmalı.
    for on_ek, hane in (("111111111", "4"), ("987654321", "7"), ("000000001", "9"),
                        ("999999999", "4"), ("246813579", "7")):
        gecenler = [d for d in "0123456789" if mh.vkn_gecerli(on_ek + d)]
        assert gecenler == [hane], on_ek


def test_vkn_saglamayi_tutan_etiketsiz_ve_etiketli_on_hane():
    cikti, bulgular, _h = _maskele("Mükellef %s numarasıyla kayıtlıdır." % VKN_GECERLI)
    assert cikti == "Mükellef [VKN-1] numarasıyla kayıtlıdır."
    assert _siniflar(bulgular) == ["VKN"]
    for etiket in ("Vergi No", "VKN", "Vergi Kimlik No", "Vergi Numarası"):
        cikti, _b, _h = _maskele("%s: %s\n" % (etiket, VKN_BOZUK))
        assert cikti == "%s: [VKN-1]\n" % etiket, etiket


def test_vkn_saglamayi_tutmayan_etiketsiz_on_hane_VKN_sayilmaz():
    _c, bulgular, _h = _maskele("Kalem %s olarak numaralanmıştır." % VKN_BOZUK)
    assert "VKN" not in _siniflar(bulgular)


def test_mersis_yalniz_etiketli_onalti_hane():
    cikti, bulgular, _h = _maskele("Mersis No: 0123456789012345\n")
    assert cikti == "Mersis No: [MERSİS-1]\n"
    assert _siniflar(bulgular) == ["MERSİS"]
    _c, bulgular, _h = _maskele("Kalem 0123456789012345 olarak numaralanmıştır.\n")
    assert "MERSİS" not in _siniflar(bulgular)


@pytest.mark.parametrize("plaka", ["20 ABC 123", "20 KRG 01", "34 KR 1234", "06 K 1234", "81 ABC 12"])
def test_plaka_il_kodu_01_81(plaka):
    cikti, bulgular, _h = _maskele("Kazaya %s plakalı araç karışmıştır." % plaka)
    assert cikti == "Kazaya [PLAKA-1] plakalı araç karışmıştır."
    assert bulgular[0]["deger"] == plaka


@pytest.mark.parametrize("metin", [
    "Kayıt 82 ABC 123 ve 00 ABC 123 olarak görünmektedir.",
    "Yargıtay 12 HD 2099/1 sayılı kararı",
    "Bedel 25 TL 1000 adet üzerinden hesaplanmıştır.",
    "Kayıt 20 abc 123 olarak girilmiştir.",
    "6100 sayılı Kanun m. 20 HMK 119",
])
def test_plaka_olmayan_yazim_maskelenmez(metin):
    cikti, bulgular, _h = _maskele(metin)
    assert "PLAKA" not in _siniflar(bulgular) and cikti == metin


# ═══════════════════════════════════════════════════════════════════════════
# 6. DOSYA ve EMSAL KÜNYESİ
# ═══════════════════════════════════════════════════════════════════════════

@pytest.mark.parametrize("etiket", ["Dosya No", "Esas No", "Soruşturma No", "Takip No",
                                    "Değişik İş No", "DOSYA NO", "ESAS NO"])
def test_dosya_etiketli_kendi_dosya_numarasi(etiket):
    cikti, bulgular, _h = _maskele("%s: 2099/123 E.\n" % etiket)
    assert cikti == "%s: [DOSYA-1] E.\n" % etiket
    assert _siniflar(bulgular) == ["DOSYA"] and bulgular[0]["deger"] == "2099/123"


@pytest.mark.parametrize("metin", [
    "Yargıtay 3. HD, E. 2099/1, K. 2099/2",
    "Yargıtay 3. Hukuk Dairesi'nin 2099/1 E., 2099/2 K. sayılı kararı emsaldir.",
    "Danıştay 8. Dairesi, E. 2099/10, K. 2099/20, T. 01.02.2099",
    "Yargıtay HGK, 2099/3-45 E., 2099/67 K.",
    "Anayasa Mahkemesi, B. No: 2099/12345, 01.02.2099",
    "Yargıtay 12. Hukuk Dairesi'nin Esas No: 2099/1, Karar No: 2099/2 sayılı ilamı",
    "Bölge Adliye Mahkemesi 4. HD 2099/100 Esas, 2099/200 Karar",
])
def test_emsal_kunyesi_MASKELENMEZ(metin):
    """Merci + E./K. atfı kamuya açıktır ve içtihat aramasının anahtarıdır: bozulursa
    arama yapılamaz. Metin BAYT BAYT aynı kalır."""
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin
    assert bulgular == []


def test_etiketsiz_dosya_numarasi_dosya_sinifina_girmez():
    metin = "Mahkemenin 2099/123 Esas sayılı dosyası derdesttir."
    cikti, bulgular, _h = _maskele(metin)
    assert "DOSYA" not in _siniflar(bulgular) and cikti == metin


def test_emsal_ve_kendi_dosyasi_ayni_metinde_ayrisir():
    metin = ("Dosya No: 2099/123 E.\n"
             "Emsal: Yargıtay 3. HD, E. 2099/1, K. 2099/2\n")
    cikti, _b, _h = _maskele(metin)
    assert cikti == "Dosya No: [DOSYA-1] E.\nEmsal: Yargıtay 3. HD, E. 2099/1, K. 2099/2\n"


# ═══════════════════════════════════════════════════════════════════════════
# 7. HARİTA: kalıcılık, geri alma, bilinmeyen yer tutucu
# ═══════════════════════════════════════════════════════════════════════════

def test_harita_ayni_kisi_ayni_yer_tutucu_yeni_kisi_siradaki_numara():
    h = _mh().Harita()
    c1, _b, _ = _maskele("Kurgu SENTETİKOĞLU geldi.", harita=h)
    c2, _b, _ = _maskele("Hayali DENEMECİ ile Kurgu SENTETİKOĞLU görüştü.", harita=h)
    assert c1 == "[KİŞİ-1] geldi."
    assert c2 == "[KİŞİ-2] ile [KİŞİ-1] görüştü."


def test_girdide_zaten_bulunan_yer_tutucu_korunur_ikinci_maskeleme_degistirmez():
    h = _mh().Harita()
    c1, _b, _ = _maskele("Sayın Kurgu SENTETİKOĞLU ile Kurgu Yapı A.Ş. anlaşmıştır.", harita=h)
    c2, bulgular, _ = _maskele(c1, harita=h)
    assert c2 == c1 and bulgular == []


def test_girdideki_yabanci_yer_tutucunun_numarasi_yeni_kayda_VERILMEZ():
    """Başka bir kökün haritasıyla maskelenmiş metin bu kökte yeniden maskelenirse, içindeki
    «[KİŞİ-1]» bu haritada yoktur. Yeni kişi de «[KİŞİ-1]» alırsa aynı yer tutucu iki ayrı
    kişiyi gösterir ve geri açılış yabancı yer tutucuya da bizim adı yazar (yanlış ad)."""
    mh = _mh()
    h = mh.Harita()
    metin = "[KİŞİ-1] ile [KURUM-2] anlaşmıştır; ayrıca Tanık Kurgu SENTETİKOĞLU dinlenmiştir."
    cikti, bulgular = mh.maskele_metin(metin, h)
    assert cikti == "[KİŞİ-1] ile [KURUM-2] anlaşmıştır; ayrıca Tanık [KİŞİ-2] dinlenmiştir."
    assert [b["yer_tutucu"] for b in bulgular] == ["[KİŞİ-2]"]
    acik, n, cozulemeyen = _geri_al(cikti, h)
    assert acik == metin and n == 1
    assert cozulemeyen == ["[KURUM-2]", "[KİŞİ-1]"]


def test_geri_al_bilinmeyen_yer_tutucu_aynen_kalir_ve_sayilir():
    mh = _mh()
    h = mh.Harita()
    _maskele("Kurgu SENTETİKOĞLU geldi.", harita=h)
    acik, n, cozulemeyen = _geri_al("[KİŞİ-1], [KİŞİ-99] ve [KURUM-7]; bkz. [EK-1].", h)
    assert acik == "Kurgu SENTETİKOĞLU, [KİŞİ-99] ve [KURUM-7]; bkz. [EK-1]."
    assert n == 1
    assert cozulemeyen == ["[KURUM-7]", "[KİŞİ-99]"] or cozulemeyen == ["[KİŞİ-99]", "[KURUM-7]"]
    assert "[EK-1]" not in cozulemeyen     # dilekçe ek numarası yer tutucu DEĞİLDİR


def test_geri_al_dis_aracin_bozdugu_yer_tutucu_yazimini_tanir():
    """Dış araç Türkçe harfi ya da büyük harfi bozabilir: [Kişi-1], [KISI-1], [kişi - 1]."""
    mh = _mh()
    h = mh.Harita()
    _maskele("Kurgu SENTETİKOĞLU geldi.", harita=h)
    acik, n, cozulemeyen = _geri_al("[Kişi-1] / [KISI-1] / [kişi - 1]", h)
    assert acik == "Kurgu SENTETİKOĞLU / Kurgu SENTETİKOĞLU / Kurgu SENTETİKOĞLU"
    assert n == 3 and cozulemeyen == []


BILESIK_METIN = (
    "DAVACI : Kurgu SENTETİKOĞLU\r\n"
    "VEKİLİ : Av. Hayali DENEMECİ\r\n"
    "DAVALI : Sentetik Gıda Sanayi ve Ticaret A.Ş.\r\n"
    "Adres: Kurgu Mah. 100. Sk. No: 5 Kat: 2 Daire: 4 Hayalikent/DENİZLİ\r\n"
    "Dosya No: 2099/123 E.\r\n"
    "Tel: 0555 000 00 01, e-posta: deneme@ornek.example, KEP: kurgu.buro@hs01.kep.tr\r\n"
    "UETS: 12345-67890-12345, IBAN: " + IBAN_GECERLI + ", T.C. Kimlik No: " + TCKN_GECERLI + "\r\n"
    "Vergi No: " + VKN_GECERLI + ", Mersis No: 0123456789012345, plaka 20 ABC 123\r\n"
    "Baba Adı: Uydurma, Doğum Tarihi: 01.02.2099, Baro Sicil No: 9999, 1234 ada 56 parsel\r\n"
    "\r\n"
    "Kiralanan iş yerinin tahliyesi ve birikmiş kira bedelinin tahsili istenmektedir; "
    "sözleşme yazılıdır, ihtar keşide edilmiştir.\tÇĞİÖŞÜ çğıöşü âîû\r\n"
    "Kurgu SENTETİKOĞLU'nun isteği açıktır. Emsal: Yargıtay 3. HD, E. 2099/1, K. 2099/2 "
    "sayılı karar.\r\n"
)

BILESIK_HAM_DEGERLER = [
    "SENTETİKOĞLU", "DENEMECİ", "Sentetik Gıda", "Kurgu Mah.", "Hayalikent", "2099/123",
    "0555 000 00 01", "deneme@ornek.example", "kurgu.buro@hs01.kep.tr", "12345-67890-12345",
    IBAN_GECERLI, TCKN_GECERLI, VKN_GECERLI, "0123456789012345", "20 ABC 123",
    "Uydurma", "01.02.2099", "9999", "1234 ada 56",
]


def test_bilesik_metin_tum_siniflar_maskelenir_ve_surec_ici_gidis_donus_bayt_bayt():
    mh = _mh()
    h = mh.Harita()
    cikti, bulgular = mh.maskele_metin(BILESIK_METIN, h)
    assert set(_siniflar(bulgular)) == set(mh.SINIFLAR)
    for ham in BILESIK_HAM_DEGERLER:
        assert ham not in cikti, ham
    assert "Yargıtay 3. HD, E. 2099/1, K. 2099/2" in cikti      # emsal künyesi yerinde
    assert "[KİŞİ-1]'nun isteği" in cikti
    acik, _n, cozulemeyen = _geri_al(cikti, h)
    assert acik.encode("utf-8") == BILESIK_METIN.encode("utf-8")
    assert cozulemeyen == []


def test_harita_json_gidis_donus_ve_bozuk_icerik_reddi(tmp_path):
    mh = _mh()
    h = mh.Harita()
    _maskele(BILESIK_METIN, harita=h)
    yol = tmp_path / "h.json"
    yol.write_bytes(h.json_bayt())
    h2, ham = mh.Harita.oku(str(yol))
    assert ham == yol.read_bytes()
    assert [(k["sinif"], k["no"], k["deger"]) for k in h2.kayitlar] == \
           [(k["sinif"], k["no"], k["deger"]) for k in h.kayitlar]
    for bozuk in (b"", b"{yarim", b"[]", b'{"sema": 99, "kayitlar": []}',
                  b'{"sema": 1, "kayitlar": [{"sinif": "KURGUSINIF", "no": 1, "deger": "x"}]}',
                  b'{"sema": 1, "kayitlar": [{"sinif": "TEL", "no": 1, "deger": ""}]}',
                  b'{"sema": 1, "kayitlar": [{"sinif": "TEL", "no": 1, "deger": "a"},'
                  b' {"sinif": "TEL", "no": 1, "deger": "b"}]}',
                  b"\xff\xfe\x00bozuk"):
        yol.write_bytes(bozuk)
        with pytest.raises(mh.HaritaHatasi):
            mh.Harita.oku(str(yol))


def test_atomik_yazim_araya_giren_yazari_EZMEZ(tmp_path):
    """İki koşu aynı haritayı okuyup ikisi de «sıradaki numarayı» verirse, sonra yazan
    öncekinin kaydını siler ve aynı yer tutucu iki ayrı kişiyi gösterir. Yazımdan hemen
    önce disk okunan baytlarla karşılaştırılır; değişmişse yazılmaz."""
    mh = _mh()
    yol = tmp_path / "h.json"
    assert mh.atomik_yaz(str(yol), b"{}\n", beklenen_ham=None) is True
    okunan = yol.read_bytes()
    yol.write_bytes(b'{"baskasi": 1}\n')                      # araya giren yazar
    assert mh.atomik_yaz(str(yol), b'{"ben": 1}\n', beklenen_ham=okunan) is False
    assert yol.read_bytes() == b'{"baskasi": 1}\n'
    assert mh.atomik_yaz(str(tmp_path / "yeni.json"), b"x", beklenen_ham=b"eski") is False
    assert sorted(p.name for p in tmp_path.iterdir()) == ["h.json"]   # geçici dosya kalmaz


# ═══════════════════════════════════════════════════════════════════════════
# 8. CLI SÖZLEŞMESİ
# ═══════════════════════════════════════════════════════════════════════════

def test_cli_maskele_haritayi_varsayilan_yere_yazar_ve_raporu_stderre_basar(kok):
    girdi = kok / "sorgu.txt"
    girdi.write_bytes(TEMIZ_METIN.encode("utf-8"))
    kod, out, err = _kos(["--maskele", "--girdi", girdi, "--kok", kok])
    assert kod == 0, err
    assert out.decode("utf-8") == "[KİŞİ-1] ile [KURUM-1] arasındaki kira sözleşmesi feshedildi.\n"
    assert UYARI in err
    assert KALAN not in err
    harita = json.loads(_harita_yolu(kok).read_text(encoding="utf-8"))
    assert harita["sema"] == 1
    assert sorted((k["yer_tutucu"], k["deger"]) for k in harita["kayitlar"]) == [
        ("[KURUM-1]", "Sentetik Gıda Ltd. Şti."), ("[KİŞİ-1]", "Kurgu SENTETİKOĞLU")]
    # harita içeriği (asıl değerler) rapora BASILMAZ
    assert "SENTETİKOĞLU" not in err and "Sentetik Gıda" not in err
    assert girdi.read_bytes() == TEMIZ_METIN.encode("utf-8")       # girdiye dokunulmaz


def test_cli_harita_kalicidir_ayni_kisi_iki_kosuda_ayni_yer_tutucu(kok):
    kod, out1, err = _kos(["--maskele", "--girdi", "-", "--kok", kok],
                          girdi="Kurgu SENTETİKOĞLU kira borcunu ödememiştir.\n".encode("utf-8"))
    assert kod == 0, err
    kod, out2, err = _kos(["--maskele", "--girdi", "-", "--kok", kok],
                          girdi="Hayali DENEMECİ, Kurgu SENTETİKOĞLU'nun kefilidir.\n".encode("utf-8"))
    assert kod == 0, err
    assert out1.decode("utf-8") == "[KİŞİ-1] kira borcunu ödememiştir.\n"
    assert out2.decode("utf-8") == "[KİŞİ-2], [KİŞİ-1]'nun kefilidir.\n"
    # ilk koşuda yalnız biçimden tanınan kayıt, ikinci koşudaki ipucuyla KALICI olarak güçlenir
    kayitlar = {k["yer_tutucu"]: k for k in
                json.loads(_harita_yolu(kok).read_text(encoding="utf-8"))["kayitlar"]}
    assert kayitlar["[KİŞİ-1]"]["kanit"] == "guclu"


def test_cli_ad_bayragi_haritaya_yazilir_sonraki_kosuda_bayraksiz_da_tanir(kok):
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok, "--ad", "Kurgu Sentetikoğlu"],
                         girdi="Kiracı kurgu sentetikoğlu tahliye edilmelidir.\n".encode("utf-8"))
    assert kod == 0, err
    assert out.decode("utf-8") == "Kiracı [KİŞİ-1] tahliye edilmelidir.\n"
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok],
                         girdi="Sonra KURGU SENTETİKOĞLU itiraz etmiştir.\n".encode("utf-8"))
    assert kod == 0, err
    assert out.decode("utf-8") == "Sonra [KİŞİ-1] itiraz etmiştir.\n"


def test_cli_gidis_donus_dosyadan_dosyaya_bayt_bayt(kok):
    ozgun = BILESIK_METIN.encode("utf-8")
    girdi, maskeli, acik = kok / "ozgun.txt", kok / "maskeli.txt", kok / "acik.txt"
    girdi.write_bytes(ozgun)
    kod, out, err = _kos(["--maskele", "--girdi", girdi, "--cikti", maskeli, "--kok", kok])
    assert kod == 0, err
    assert out == b""                                   # --cikti verilince stdout boş
    maskeli_bayt = maskeli.read_bytes()
    for ham in BILESIK_HAM_DEGERLER:
        assert ham.encode("utf-8") not in maskeli_bayt, ham
    assert b"\r\n" in maskeli_bayt and b"\r\r\n" not in maskeli_bayt
    harita_once = _harita_yolu(kok).read_bytes()
    kod, out, err = _kos(["--geri-al", "--girdi", maskeli, "--sorgu", maskeli,
                          "--cikti", acik, "--kok", kok])
    assert kod == 0, err
    assert acik.read_bytes() == ozgun
    assert _harita_yolu(kok).read_bytes() == harita_once   # geri alma haritaya DOKUNMAZ
    assert girdi.read_bytes() == ozgun


def test_cli_stdin_stdout_boru_hatti(kok):
    ozgun = BILESIK_METIN.encode("utf-8")
    kod, maskeli, err = _kos(["--maskele", "--girdi", "-", "--kok", kok], girdi=ozgun)
    assert kod == 0, err
    assert b"[K\xc4\xb0\xc5\x9e\xc4\xb0-1]" in maskeli          # "[KİŞİ-1]" utf-8
    assert "SENTETİKOĞLU".encode("utf-8") not in maskeli
    giden = kok / "giden-sorgu.txt"
    giden.write_bytes(maskeli)
    kod, acik, err = _kos(["--geri-al", "--girdi", "-", "--sorgu", giden, "--kok", kok],
                          girdi=maskeli)
    assert kod == 0, err
    assert acik == ozgun


def test_cli_geri_al_bilinmeyen_yer_tutucu_cikis_1_ve_liste(kok):
    _kos(["--maskele", "--girdi", "-", "--kok", kok], girdi=TEMIZ_METIN.encode("utf-8"))
    cevap = "[KİŞİ-1] lehine karar; [KİŞİ-42] ise taraf değildir.\n".encode("utf-8")
    kod, out, err = _kos(["--geri-al", "--girdi", "-", "--tumunu-ac", "--kok", kok], girdi=cevap)
    assert kod == 1
    assert "AVUKAT KARARI" in err                       # sorgusuz açmak açık bayrakla ve uyarıyla
    assert out.decode("utf-8") == "Kurgu SENTETİKOĞLU lehine karar; [KİŞİ-42] ise taraf değildir.\n"
    assert "[KİŞİ-42]" in err
    assert "SENTETİKOĞLU" not in err                    # asıl değer rapora basılmaz


@pytest.mark.parametrize("bozuk", [
    b"{yarim kalmis", b"[]", b"", b'{"sema": 99, "kayitlar": []}',
    b'{"sema": 1, "kayitlar": [{"sinif": "TEL"}]}',
])
def test_cli_bozuk_harita_EZILMEZ_cikis_3(kok, bozuk):
    """Veri kaybı yasağı: okunamayan haritanın üzerine yazılırsa önceki bütün maskeli
    metinler geri AÇILAMAZ hâle gelir."""
    yol = _harita_yolu(kok)
    yol.parent.mkdir()
    yol.write_bytes(bozuk)
    for kip in ("--maskele", "--geri-al", "--tani"):
        ek = ["--tumunu-ac"] if kip == "--geri-al" else []
        kod, out, err = _kos([kip, "--girdi", "-", "--kok", kok] + ek,
                             girdi=TEMIZ_METIN.encode("utf-8"))
        assert kod == 3, (kip, err)
        assert out == b"", kip
        assert yol.read_bytes() == bozuk, kip
        assert "harita" in err.lower(), kip
    assert _agac(kok) == ["_oa", "_oa/gizlilik", "_oa/gizlilik/maske-haritasi.json"]


def test_cli_oa_dizini_yokken_harita_YAZILMAZ_cikis_3(tmp_path):
    """`_oa` yoksa burası dava kökü değildir: dizini yaratmak «hat açık» anlamı taşır ve
    müvekkil verisi yanlış klasöre düşer."""
    bos = tmp_path / "rastgele"
    bos.mkdir()
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", bos],
                         girdi=TEMIZ_METIN.encode("utf-8"))
    assert kod == 3
    assert out == b""
    assert "_oa" in err
    assert list(bos.iterdir()) == []


def test_cli_harita_bayragi_acikca_verilirse_oraya_yazilir(tmp_path):
    bos = tmp_path / "rastgele"
    bos.mkdir()
    harita = tmp_path / "ozel-harita.json"
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", bos, "--harita", harita],
                         girdi=TEMIZ_METIN.encode("utf-8"))
    assert kod == 0, err
    assert harita.is_file() and list(bos.iterdir()) == []
    kod, acik, err = _kos(["--geri-al", "--girdi", "-", "--tumunu-ac", "--harita", harita],
                          girdi=out)
    assert kod == 0, err
    assert acik == TEMIZ_METIN.encode("utf-8")


def test_cli_harita_yeri_yoksa_cikis_3(tmp_path):
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--harita", tmp_path / "yok" / "h.json"],
                         girdi=TEMIZ_METIN.encode("utf-8"))
    assert kod == 3 and out == b""
    assert not (tmp_path / "yok").exists()


def test_cli_geri_al_harita_yoksa_cikis_3(kok):
    kod, out, err = _kos(["--geri-al", "--girdi", "-", "--tumunu-ac", "--kok", kok],
                         girdi="[KİŞİ-1] geldi.\n".encode("utf-8"))
    assert kod == 3 and out == b""
    assert "harita" in err.lower()
    assert _agac(kok) == ["_oa"]                        # geri alma hiçbir şey yaratmaz


def test_cli_cikti_girdiyle_ayni_yolsa_RET(kok):
    girdi = kok / "sorgu.txt"
    girdi.write_bytes(TEMIZ_METIN.encode("utf-8"))
    for cikti in (str(girdi), os.path.join(str(kok), ".", "sorgu.txt")):
        for kip in ("--maskele", "--geri-al"):
            ek = ["--tumunu-ac"] if kip == "--geri-al" else []
            kod, out, err = _kos([kip, "--girdi", girdi, "--cikti", cikti, "--kok", kok] + ek)
            assert kod == 2, (kip, cikti, err)
            assert "girdi" in err, (kip, err)
            assert out == b""
            assert girdi.read_bytes() == TEMIZ_METIN.encode("utf-8")
    assert _agac(kok) == ["_oa", "sorgu.txt"]


def test_cli_cikti_dizini_yoksa_harita_yazilmadan_cikis_3(kok):
    """Metin yazılamayacaksa harita da büyütülmez: yarım iş «maskelendi» izlenimi bırakmasın."""
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok,
                          "--cikti", kok / "yok" / "maskeli.txt"],
                         girdi=TEMIZ_METIN.encode("utf-8"))
    assert kod == 3 and out == b""
    assert "Hiçbir metin basılmadı" in err
    assert _agac(kok) == ["_oa"]


def test_cli_cikti_haritanin_ustune_yazamaz(kok):
    girdi = kok / "sorgu.txt"
    girdi.write_bytes(TEMIZ_METIN.encode("utf-8"))
    kod, _o, err = _kos(["--maskele", "--girdi", girdi, "--kok", kok])
    assert kod == 0, err
    once = _harita_yolu(kok).read_bytes()
    kod, _o, _e = _kos(["--maskele", "--girdi", girdi, "--cikti", _harita_yolu(kok), "--kok", kok])
    assert kod == 2
    assert _harita_yolu(kok).read_bytes() == once


def test_cli_oz_denetim_kalan_bulgu_cikis_1(kok):
    """Maske sahte güven vermesin: süzgecin maskeli metinde HÂLÂ gördüğü bulgu (burada
    sağlaması tutmayan 11 haneli dizi) rapora yazılır ve çıkış 1 olur."""
    metin = "Kurgu SENTETİKOĞLU adına kayıtlı sıra %s incelenmelidir.\n" % TCKN_BOZUK
    cikti = kok / "maskeli.txt"
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok, "--cikti", cikti],
                         girdi=metin.encode("utf-8"))
    assert kod == 1
    assert "%s: 1" % KALAN in err
    assert UYARI in err
    # Hedef ortamda (PowerShell) pipefail yok: kalan bulgu varken metin ne stdout'a ne dosyaya
    # yazılır, harita da büyütülmez. Rapor çıkış yolunu söyler.
    assert out == b"" and not cikti.exists()
    assert "METİN YAZILMADI" in err and "--yine-de-yaz" in err
    assert _agac(kok) == ["_oa"]
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok, "--yine-de-yaz", "--json"],
                         girdi=metin.encode("utf-8"))
    veri = json.loads(err)
    assert kod == 1 and veri["cikis"] == 1 and veri["metin_yazildi"] is True
    assert veri["kalan_bulgu"]["sayi"] == 1
    assert out.decode("utf-8") == "[KİŞİ-1] adına kayıtlı sıra %s incelenmelidir.\n" % TCKN_BOZUK
    assert _harita_yolu(kok).is_file()


def test_cli_oz_denetim_suzgec_yuklenemezse_cikis_3(tmp_path):
    """Süzgeç yoksa ne kimlik sağlaması ne öz denetim yapılabilir: fail-closed, metin basılmaz."""
    yalniz = tmp_path / "arac"
    yalniz.mkdir()
    kopya = yalniz / "maske_harita.py"
    kopya.write_bytes(SCRIPT.read_bytes() if SCRIPT.is_file() else b"raise SystemExit(99)\n")
    kok = tmp_path / "dava"
    (kok / "_oa").mkdir(parents=True)
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok],
                         girdi=TEMIZ_METIN.encode("utf-8"), betik=kopya)
    assert kod == 3
    assert out == b""
    assert "gizlilik_tara" in err
    assert _agac(kok) == ["_oa"]


def test_cli_json_ciktisinda_asil_deger_YOK(kok):
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok, "--json"],
                         girdi=BILESIK_METIN.encode("utf-8"))
    assert kod == 0, err
    veri = json.loads(err)
    assert veri["kip"] == "maskele" and veri["cikis"] == 0
    assert veri["uyari"] == UYARI
    assert veri["kalan_bulgu"]["sayi"] == 0
    yt = {y["yer_tutucu"]: y for y in veri["yer_tutucular"]}
    assert yt["[KİŞİ-1]"]["sinif"] == "KİŞİ" and yt["[KİŞİ-1]"]["sayi"] == 2
    assert set(veri["siniflar"]) == set(_mh().SINIFLAR)
    for ham in BILESIK_HAM_DEGERLER:
        assert ham not in err, ham
        assert ham.encode("utf-8") not in out, ham
    kod, _acik, err = _kos(["--geri-al", "--girdi", "-", "--tumunu-ac", "--kok", kok, "--json"],
                           girdi="[KİŞİ-1] ile [KİŞİ-77]\n".encode("utf-8"))
    veri = json.loads(err)
    assert kod == 1 and veri["cikis"] == 1 and veri["kapsam"] == "tumu"
    assert veri["acilan"] == 1 and veri["cozulemeyen"] == {"sayi": 1, "yer_tutucular": ["[KİŞİ-77]"]}
    assert veri["beklenmeyen"] == {"sayi": 0, "yer_tutucular": []}
    assert "SENTETİKOĞLU" not in err


def test_cli_tani_hicbir_sey_yazmaz_ve_degeri_kisaltir(kok):
    girdi = kok / "sorgu.txt"
    girdi.write_bytes(BILESIK_METIN.encode("utf-8"))
    once = _agac(kok)
    kod, out, err = _kos(["--tani", "--girdi", girdi, "--kok", kok])
    metin = out.decode("utf-8")
    assert kod == 1, err                               # bulgu var
    assert _agac(kok) == once                          # harita dahil hiçbir şey yazılmadı
    assert "KİŞİ" in metin and "satır 1" in metin and "Ku…" in metin
    assert "satır 5" in metin and "DOSYA" in metin and "20…" in metin
    for ham in BILESIK_HAM_DEGERLER:
        assert ham not in metin and ham not in err, ham
    assert UYARI in metin + err
    kod, out, err = _kos(["--tani", "--girdi", "-", "--kok", kok, "--json"],
                         girdi=BILESIK_METIN.encode("utf-8"))
    veri = json.loads(out.decode("utf-8"))
    assert kod == 1 and veri["kip"] == "tani"
    assert {"sinif": "KİŞİ", "satir": 1, "kisaltma": "Ku…"} in veri["bulgular"]
    for ham in BILESIK_HAM_DEGERLER:
        assert ham not in out.decode("utf-8"), ham
    assert _agac(kok) == once


def test_cli_tani_bulgu_yoksa_cikis_0_ama_temiz_demez(kok):
    kod, out, err = _kos(["--tani", "--girdi", "-", "--kok", kok],
                         girdi="Kira sözleşmesinin feshi koşulları nelerdir?\n".encode("utf-8"))
    assert kod == 0, err
    assert UYARI in out.decode("utf-8") + err


@pytest.mark.parametrize("ham", [b"", b"   \r\n\t\n", b"\xff\xfe\xfd ge\xe7ersiz"])
def test_cli_bos_ya_da_okunamayan_girdi_cikis_3(kok, ham):
    """Fail-closed: boş ya da UTF-8 çözülemeyen girdi «maskelendi / temiz» diye raporlanamaz."""
    for kip in ("--maskele", "--geri-al", "--tani"):
        ek = ["--tumunu-ac"] if kip == "--geri-al" else []
        kod, out, err = _kos([kip, "--girdi", "-", "--kok", kok] + ek, girdi=ham)
        assert kod == 3, (kip, err)
        assert out == b""
    assert _agac(kok) == ["_oa"]


def test_cli_girdi_dosyasi_yoksa_cikis_3(kok):
    kod, out, err = _kos(["--maskele", "--girdi", kok / "yok.txt", "--kok", kok])
    assert kod == 3 and out == b""
    assert _agac(kok) == ["_oa"]


@pytest.mark.parametrize("args", [
    [],                                                   # kip yok
    ["--maskele"],                                        # girdi yok
    ["--maskele", "--geri-al", "--girdi", "-"],           # iki kip
    ["--geri-al", "--girdi", "-", "--tumunu-ac", "--ad", "Kurgu SENTETİKOĞLU"],
    ["--geri-al", "--girdi", "-"],                        # ne --sorgu ne --tumunu-ac
    ["--geri-al", "--girdi", "-", "--sorgu", "s.txt", "--tumunu-ac"],
    ["--maskele", "--girdi", "-", "--sorgu", "s.txt"],    # --sorgu yalnız geri-al ile
    ["--maskele", "--girdi", "-", "--tumunu-ac"],
    ["--tani", "--girdi", "-", "--yine-de-yaz"],          # --yine-de-yaz yalnız maskele ile
    ["--geri-al", "--girdi", "-", "--tumunu-ac", "--yine-de-yaz"],
    ["--tani", "--girdi", "-", "--cikti", "x.txt"],
    ["--maskele", "--girdi", "-", "--ad", " "],
])
def test_cli_gecersiz_bayrak_bilesimi_cikis_2(kok, args):
    kod, out, _err = _kos(args + ["--kok", kok], girdi=TEMIZ_METIN.encode("utf-8"))
    assert kod == 2
    assert out == b""
    assert _agac(kok) == ["_oa"]


def test_cli_cp1254_konsolda_cokmez(kok):
    """Windows/PowerShell konsol gerçeği (tests/test_utf8_guard.py deseni): Türkçe + işaretli
    rapor cp1254 altında traceback vermeden tamamlanmalı (replace kabul, çökme RET)."""
    env = dict(os.environ)
    env["PYTHONIOENCODING"] = "cp1254"
    env["PYTHONUTF8"] = "0"
    girdi = kok / "sorgu.txt"
    girdi.write_bytes(BILESIK_METIN.encode("utf-8"))
    maskeli = kok / "maskeli.txt"
    for args, beklenen in (
            (["--tani", "--girdi", girdi, "--kok", kok], 1),
            (["--maskele", "--girdi", girdi, "--cikti", maskeli, "--kok", kok], 0),
            (["--maskele", "--girdi", girdi, "--kok", kok, "--json"], 0),
            (["--geri-al", "--girdi", maskeli, "--sorgu", maskeli, "--kok", kok], 0),
            (["--geri-al", "--girdi", kok / "yok.txt", "--tumunu-ac", "--kok", kok], 3),
            (["--help"], 0)):
        kod, _out, err = _kos(args, env=env)
        assert "Traceback" not in err and "UnicodeEncodeError" not in err, (args, err)
        assert kod == beklenen, (args, err)
    kod, out, err = _kos(["--geri-al", "--girdi", maskeli, "--sorgu", maskeli, "--kok", kok],
                         env=env)
    assert out == BILESIK_METIN.encode("utf-8")           # metin konsol kodlamasından bağımsız utf-8


def test_cli_yan_etki_harita_disinda_dosya_yazilmaz(kok):
    girdi = kok / "sorgu.txt"
    girdi.write_bytes(BILESIK_METIN.encode("utf-8"))
    beklenen = ["_oa", "_oa/gizlilik", "_oa/gizlilik/maske-haritasi.json", "sorgu.txt"]
    kod, maskeli, err = _kos(["--maskele", "--girdi", girdi, "--kok", kok], cwd=kok)
    assert kod == 0, err
    assert _agac(kok) == beklenen
    harita = _harita_yolu(kok).read_bytes()
    kod, _o, err = _kos(["--maskele", "--girdi", girdi, "--kok", kok], cwd=kok)   # ikinci koşu
    assert kod == 0, err
    assert _harita_yolu(kok).read_bytes() == harita       # yeni kayıt yoksa harita yeniden yazılmaz
    kod, _o, err = _kos(["--geri-al", "--girdi", "-", "--tumunu-ac", "--kok", kok],
                        girdi=maskeli, cwd=kok)
    assert kod == 0, err
    kod, _o, _e = _kos(["--tani", "--girdi", girdi, "--kok", kok], cwd=kok)
    assert kod == 1
    assert _agac(kok) == beklenen
    assert _harita_yolu(kok).read_bytes() == harita


def test_cli_rapor_yazim_farkini_sayar(kok):
    metin = "Davacı Kurgu SENTETİKOĞLU geldi; SENTETİKOĞLU'nun vekili yoktur.\n"
    kod, _out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok, "--json"],
                          girdi=metin.encode("utf-8"))
    assert kod == 0, err
    veri = json.loads(err)
    assert veri["yazim_farki"] == 1 and veri["bicimden_taninan_kisi"] == 0


def test_cli_harita_araya_giren_yazarla_cakisirsa_taze_haritayla_yeniden_dener(kok, monkeypatch):
    """İki koşu aynı anda maskelerse ikisi de «[KİŞİ-1]» dağıtmamalı: yazım anında harita
    değişmişse koşu taze haritayı okuyup baştan maskeler (sıradaki numarayı alır)."""
    mh = _mh()
    girdi, cikti = kok / "sorgu.txt", kok / "maskeli.txt"
    girdi.write_bytes("Tanık Kurgu SENTETİKOĞLU dinlendi.\n".encode("utf-8"))
    asil = mh.atomik_yaz
    durum = {"ilk": True}

    def araya_giren(hedef, veri, *a, **kw):
        if durum["ilk"] and os.path.basename(str(hedef)) == "maske-haritasi.json":
            durum["ilk"] = False
            baska = mh.Harita()
            baska.ekle("KİŞİ", "Hayali DENEMECİ", soyad="DENEMECİ", kanit="guclu")
            with open(hedef, "wb") as f:           # başka bir koşu bizden önce yazdı
                f.write(baska.json_bayt())
        return asil(hedef, veri, *a, **kw)

    monkeypatch.setattr(mh, "atomik_yaz", araya_giren)
    kod = mh.main(["--maskele", "--girdi", str(girdi), "--cikti", str(cikti), "--kok", str(kok)])
    assert kod == 0
    assert cikti.read_text(encoding="utf-8") == "Tanık [KİŞİ-2] dinlendi.\n"
    kayitlar = json.loads(_harita_yolu(kok).read_text(encoding="utf-8"))["kayitlar"]
    assert [(k["yer_tutucu"], k["deger"]) for k in kayitlar] == [
        ("[KİŞİ-1]", "Hayali DENEMECİ"), ("[KİŞİ-2]", "Kurgu SENTETİKOĞLU")]


def test_cli_yabanci_yer_tutucu_raporlanir(kok):
    metin = "[KİŞİ-7] ile Tanık Kurgu SENTETİKOĞLU görüşmüştür.\n"
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok, "--json"],
                         girdi=metin.encode("utf-8"))
    assert kod == 0, err
    assert out.decode("utf-8") == "[KİŞİ-7] ile Tanık [KİŞİ-8] görüşmüştür.\n"
    veri = json.loads(err)
    assert veri["girdide_yer_tutucu"] == 1 and veri["yabanci_yer_tutucu"] == 1


def test_cli_rapor_bicimden_taninan_kisiyi_soyler(kok):
    """İç dürüstlük: yalnız biçimden tanınan adın soyadı bağlanmaz — rapor bunu SÖYLER ki
    avukat «soyadı da maskelendi» sanmasın."""
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok],
                         girdi="Kurgu SENTETİKOĞLU geldi. Sonra SENTETİKOĞLU gitti.\n".encode("utf-8"))
    assert kod == 0, err
    assert out.decode("utf-8") == "[KİŞİ-1] geldi. Sonra SENTETİKOĞLU gitti.\n"
    assert "1 kişi yalnız yazım biçiminden tanındı" in err and "--ad" in err


# ═══════════════════════════════════════════════════════════════════════════
# 9. MOTORUN KENDİ DİSİPLİNİ
# ═══════════════════════════════════════════════════════════════════════════

def test_motor_alt_surec_ve_ag_kullanmaz():
    """Müvekkil verisini işleyen motor süreç içinde kalır: alt süreç yok, ağ yok."""
    agac = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    yasak = {"subprocess", "socket", "urllib", "http", "requests", "ssl", "ftplib", "smtplib"}
    bulunan = set()
    for d in ast.walk(agac):
        if isinstance(d, ast.Import):
            bulunan |= {a.name.split(".")[0] for a in d.names}
        elif isinstance(d, ast.ImportFrom) and d.module:
            bulunan.add(d.module.split(".")[0])
    assert not (bulunan & yasak), bulunan & yasak


def test_motor_suzgeci_surec_ici_benzersiz_adla_yukler_sys_path_kirletmez():
    mh = _mh()
    yol_once = list(sys.path)
    ciplak_once = "gizlilik_tara" in sys.modules
    _maskele("T.C. Kimlik No: %s\n" % TCKN_GECERLI)          # süzgeç yüklenmeden TCKN doğrulanamaz
    assert sys.path == yol_once
    assert ("gizlilik_tara" in sys.modules) == ciplak_once    # çıplak adla kayıt eklenmedi
    kaynak = SCRIPT.read_text(encoding="utf-8")
    assert "spec_from_file_location" in kaynak and "gizlilik_tara.py" in kaynak
    assert '"_oa_maske_harita_gizlilik"' in kaynak            # benzersiz modül adı
    assert "def tckn_gecerli" not in kaynak                   # kopyalanmadı, yüklendi
    assert "def iban_gecerli" not in kaynak
    assert mh.UYARI_CUMLESI == UYARI


def test_motor_utf8_guard_ve_telif_basligi_tasir():
    kaynak = SCRIPT.read_text(encoding="utf-8")
    assert "# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler" in kaynak
    assert kaynak.splitlines()[1].startswith("# © 2026 Av. Bayram Can Çapar")
    assert "NEDEN VAR" in kaynak


# ═══════════════════════════════════════════════════════════════════════════
# 10. KARŞI GÖRÜŞ TURU (2026-11-24) — bağımsız denetimin kanıtladığı kusurlar
# ═══════════════════════════════════════════════════════════════════════════
# NEDEN VAR: ilk sürüm, etiket / unvan / rol sözcüğü ardındaki adı soyadı fren listesinde
# diye ÇIKIŞ 0 ile maskesiz bırakıyordu; --geri-al sorguda olmayan yer tutucuları da açıyor,
# kalan bulgu varken maskeli metni yine yazıyordu. Aşağıdaki testler bu kusurları kilitler.

import unicodedata

NBSP = chr(0xA0)            # bölünemez boşluk — kaynağa ham yazılmaz
SGB = chr(0x200B)           # sıfır genişlikli boşluk — kaynağa ham yazılmaz


@pytest.mark.parametrize("metin, beklenen", [
    ("DAVALI : Kurgu ALICI\n", "DAVALI : [KİŞİ-1]\n"),
    ("DAVACI : Hayali SAYIN\n", "DAVACI : [KİŞİ-1]\n"),
    ("TANIK : Deneme YALNIZ\n", "TANIK : [KİŞİ-1]\n"),
    ("DAVALI : KURGU ALICI\n", "DAVALI : [KİŞİ-1]\n"),
    ("DAVACI : Hakim SENTETİKOĞLU\n", "DAVACI : [KİŞİ-1]\n"),
    ("Davacı Hakim SENTETİKOĞLU işbu davayı açmıştır.", "Davacı [KİŞİ-1] işbu davayı açmıştır."),
    ("Sonra davacı Hakim SENTETİKOĞLU itiraz etmiştir.", "Sonra davacı [KİŞİ-1] itiraz etmiştir."),
    ("Tanık Kurgu PAZAR dinlenmiştir.", "Tanık [KİŞİ-1] dinlenmiştir."),
    ("Müvekkil Hayali SAYIN ile davalı Kurgu ALICI arasında kira sözleşmesi vardır.",
     "Müvekkil [KİŞİ-1] ile davalı [KİŞİ-2] arasında kira sözleşmesi vardır."),
    ("Davalı vekili Av. Kurgu ALICI duruşmaya katılmıştır.",
     "Davalı vekili Av. [KİŞİ-1] duruşmaya katılmıştır."),
    ("Vekili: Av. Hayali Sayın\n", "Vekili: Av. [KİŞİ-1]\n"),
])
def test_kg1_etiket_unvan_rol_ardinda_kisi_freni_UYGULANMAZ(metin, beklenen):
    """BLOKLAYICI: soyadı ya da ön adı fren listesindeki bir sözcükle çakışan taraf (ALICI,
    SAYIN, YALNIZ, PAZAR, Hakim) etiket / unvan kısaltması / rol sözcüğü ardında MASKELENİR.
    Bu bağlamlarda yalnız kurum / mahkeme / kanun, işlev sözcüğü ve çekimli eylem freni kalır."""
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == beklenen
    assert set(_siniflar(bulgular)) == {"KİŞİ"}


@pytest.mark.parametrize("metin", [
    "DAVALI : Hayalikent Belediye BAŞKANLIĞI\n",
    "Davalı Belediye BAŞKANLIĞI cevap vermemiştir.",
    "Davalı Tarafça KESİNLİKLE kabul edilmemiştir.",
    "Sanık Müdafii SAVUNMASINDA beraat istemiştir.",
    "Davacı Vekili BEYANINDA davanın kabulünü istemiştir.",
    "Davacı Taraf VEKİLİ duruşmaya katılmıştır.",
    "Sayın HÂKİM, dosya kapsamı açıktır.",
    "Davalı Şirket YETKİLİSİ imzadan kaçınmıştır.",
])
def test_kg1_guclu_baglamda_kurum_islev_ve_iyelik_freni_KALIR(metin):
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


def test_kg1_cli_etiketli_frenli_soyad_cikis_0_ile_kacmaz(kok):
    metin = "DAVALI : Kurgu ALICI\nDAVACI : Hayali SAYIN\nTANIK : Deneme YALNIZ\n"
    kod, out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok], girdi=metin.encode("utf-8"))
    assert kod == 0, err
    assert out.decode("utf-8") == "DAVALI : [KİŞİ-1]\nDAVACI : [KİŞİ-2]\nTANIK : [KİŞİ-3]\n"


# ── 2. --geri-al kapsamı ─────────────────────────────────────────────────────

def test_kg2_geri_al_yalniz_sorguda_gecen_yer_tutuculari_acar(kok):
    """ÖNEMLİ: dış araçtan dönen cevaba eklenmiş, GÖNDERİLEN SORGUDA OLMAYAN yer tutucular
    ([KİŞİ-1], [TCKN-1], [ADRES-1]) haritadaki BAŞKA kişilerin verisini açtırır. Geri alma
    yalnız sorguda geçenleri açar; ötekiler aynen kalır ve sayılır (çıkış 1)."""
    dosya = ("DAVACI : Kurgu SENTETİKOĞLU (T.C. Kimlik No: %s)\n"
             "DAVALI : Hayali DENEMECİ\nTANIK : Uydurma KURGUSAL\n"
             "Adres: Kurgu Mah. Deneme Sk. No: 5 Hayalikent/DENİZLİ\n"
             "Hesap %s numaralıdır.\n" % (TCKN_GECERLI, IBAN_GECERLI))
    kod, _o, err = _kos(["--maskele", "--girdi", "-", "--kok", kok], girdi=dosya.encode("utf-8"))
    assert kod == 0, err
    sorgu = kok / "sorgu-maskeli.txt"
    kod, _o, err = _kos(["--maskele", "--girdi", "-", "--kok", kok, "--cikti", sorgu],
                        girdi="Kiracı Hayali DENEMECİ kira bedelini ödememiştir.\n".encode("utf-8"))
    assert kod == 0, err
    assert sorgu.read_text(encoding="utf-8") == "Kiracı [KİŞİ-2] kira bedelini ödememiştir.\n"
    cevap = ("Sonuç: [KİŞİ-2] tahliye edilebilir. Ayrıca bkz. [KİŞİ-1], [kişi-3], [TCKN-1], "
             "[ADRES-1], [IBAN-1] ve [KİŞİ-9].\n")
    kod, out, err = _kos(["--geri-al", "--girdi", "-", "--sorgu", sorgu, "--kok", kok, "--json"],
                         girdi=cevap.encode("utf-8"))
    assert kod == 1
    assert out.decode("utf-8") == cevap.replace("[KİŞİ-2]", "Hayali DENEMECİ")
    veri = json.loads(err)
    assert veri["kapsam"] == "sorgu" and veri["acilan"] == 1
    assert veri["beklenmeyen"] == {"sayi": 6, "yer_tutucular": [
        "[ADRES-1]", "[IBAN-1]", "[KİŞİ-1]", "[KİŞİ-3]", "[KİŞİ-9]", "[TCKN-1]"]} or \
        sorted(veri["beklenmeyen"]["yer_tutucular"]) == sorted(
            ["[ADRES-1]", "[IBAN-1]", "[KİŞİ-1]", "[KİŞİ-3]", "[KİŞİ-9]", "[TCKN-1]"])
    for ham in ("SENTETİKOĞLU", "KURGUSAL", TCKN_GECERLI, IBAN_GECERLI, "Kurgu Mah."):
        assert ham not in out.decode("utf-8") and ham not in err, ham
    kod, out, err = _kos(["--geri-al", "--girdi", "-", "--sorgu", sorgu, "--kok", kok],
                         girdi=cevap.encode("utf-8"))
    assert kod == 1 and "BEKLENMEYEN YER TUTUCU: 6" in err


def test_kg2_geri_al_tumunu_ac_yalniz_acik_bayrakla_ve_uyariyla(kok):
    kod, maskeli, err = _kos(["--maskele", "--girdi", "-", "--kok", kok],
                             girdi=TEMIZ_METIN.encode("utf-8"))
    assert kod == 0, err
    kod, out, err = _kos(["--geri-al", "--girdi", "-", "--kok", kok], girdi=maskeli)
    assert kod == 2 and out == b""                      # ne --sorgu ne --tumunu-ac
    assert "--sorgu" in err and "--tumunu-ac" in err
    kod, out, err = _kos(["--geri-al", "--girdi", "-", "--tumunu-ac", "--kok", kok], girdi=maskeli)
    assert kod == 0, err
    assert out == TEMIZ_METIN.encode("utf-8")
    assert "AVUKAT KARARI" in err and "haritadaki herkes açılabilir" in err


def test_kg2_geri_al_sorgu_dosyasi_okunamazsa_cikis_3_ve_sorgunun_ustune_yazilmaz(kok):
    kod, maskeli, err = _kos(["--maskele", "--girdi", "-", "--kok", kok],
                             girdi=TEMIZ_METIN.encode("utf-8"))
    assert kod == 0, err
    kod, out, err = _kos(["--geri-al", "--girdi", "-", "--sorgu", kok / "yok.txt", "--kok", kok],
                         girdi=maskeli)
    assert kod == 3 and out == b"" and "sorgu" in err
    sorgu = kok / "sorgu.txt"
    sorgu.write_bytes(maskeli)
    kod, out, err = _kos(["--geri-al", "--girdi", "-", "--sorgu", sorgu, "--cikti", sorgu,
                          "--kok", kok], girdi=maskeli)
    assert kod == 2 and sorgu.read_bytes() == maskeli


def test_kg2_surec_ici_geri_al_kapsami_ve_beklenmeyen_listesi():
    mh = _mh()
    h = mh.Harita()
    _maskele("Davacı Kurgu SENTETİKOĞLU ile davalı Hayali DENEMECİ çekişmektedir.", harita=h)
    cevap = "[KİŞİ-2] haklıdır; [KİŞİ-1] ve [Kişi-1] değildir; [KİŞİ-5] bilinmiyor; [EK-2] ektedir."
    izinli = mh.yer_tutucu_kumesi("Soru: [KİŞİ-2] ve [KİŞİ-5] hakkında.")
    assert izinli == {("KİŞİ", 2), ("KİŞİ", 5)}
    acik, n, cozulemeyen, beklenmeyen = mh.geri_al_metin(cevap, h, izinli)
    assert acik == ("Hayali DENEMECİ haklıdır; [KİŞİ-1] ve [Kişi-1] değildir; [KİŞİ-5] bilinmiyor; "
                    "[EK-2] ektedir.")
    assert n == 1 and cozulemeyen == ["[KİŞİ-5]"] and beklenmeyen == ["[KİŞİ-1]"]
    acik, n, cozulemeyen, beklenmeyen = mh.geri_al_metin(cevap, h, mh.TUMUNU_AC)
    assert n == 3 and beklenmeyen == [] and cozulemeyen == ["[KİŞİ-5]"]
    assert "Kurgu SENTETİKOĞLU ve Kurgu SENTETİKOĞLU değildir" in acik


# ── 4. Çıkış 0 ile kaçan yargı yazımları ─────────────────────────────────────

def test_kg4a_eslestirme_kopyasi_nbsp_nfd_ve_sifir_genislikli_karakteri_gorur():
    """Bölünemez boşluk, ayrışık (NFD) harf ve sıfır genişlikli karakter gözle görünmez ama
    deseni kırar: ad ve kimlik numarası ÇIKIŞ 0 ile kaçıyordu. Tanıma normalleştirilmiş
    kopyada yapılır; çıktıda maskelenmeyen metin BAYT BAYT aynı kalır."""
    mh = _mh()
    metin = ("Kiraya veren Kurgu%sSENTETİKOĞLU ile kiracı Hayali%sDENEMECİ anlaşmıştır; "
             "arada%skalan boşluk yerindedir." % (NBSP, NBSP, NBSP))
    cikti, bulgular, h = _maskele(metin)
    assert cikti == ("Kiraya veren [KİŞİ-1] ile kiracı [KİŞİ-2] anlaşmıştır; "
                     "arada%skalan boşluk yerindedir." % NBSP)
    assert [b["deger"] for b in bulgular] == ["Kurgu SENTETİKOĞLU", "Hayali DENEMECİ"]
    ayrisik = unicodedata.normalize("NFD", "Kiraya veren Şükrü ÖZGÜNIŞIK ile kiracı İpek ÜÇÜNCÜOĞLU")
    assert ayrisik != unicodedata.normalize("NFC", ayrisik)
    cikti, bulgular, _h = _maskele(ayrisik + " anlaşmıştır.")
    assert cikti == unicodedata.normalize("NFD", "Kiraya veren ") + "[KİŞİ-1]" + \
        unicodedata.normalize("NFD", " ile kiracı ") + "[KİŞİ-2] anlaşmıştır."
    assert [b["deger"] for b in bulgular] == ["Şükrü ÖZGÜNIŞIK", "İpek ÜÇÜNCÜOĞLU"]
    gizli = "Borçlunun numarası 1000%s0000146 olarak, adı Tanık Kur%sgu SENTETİKOĞLU olarak yazılıdır." % (SGB, SGB)
    cikti, bulgular, _h = _maskele(gizli)
    assert cikti == "Borçlunun numarası [TCKN-1] olarak, adı Tanık [KİŞİ-1] olarak yazılıdır."
    assert [(b["sinif"], b["deger"], b["yazim_farki"]) for b in bulgular] == [
        ("TCKN", TCKN_GECERLI, True), ("KİŞİ", "Kurgu SENTETİKOĞLU", True)]
    assert mh.maskele_metin("Düz metin, ad yok.", mh.Harita())[0] == "Düz metin, ad yok."


@pytest.mark.parametrize("metin, beklenen", [
    ("Olay tarihinde sanık KURGU SENTETİKOĞLU'nun aracıyla müşteki HAYALİ DENEMECİ'ye çarptığı "
     "iddia edilmiştir.",
     "Olay tarihinde sanık [KİŞİ-1]'nun aracıyla müşteki [KİŞİ-2]'ye çarptığı iddia edilmiştir."),
    ("DURUŞMA TUTANAĞI\nDAVACI VEKİLİ AV. KURGU SENTETİKOĞLU GELDİ. DAVALI HAYALİ DENEMECİ GELMEDİ. "
     "TANIK DENEME HAYALGÜCÜ DİNLENDİ.\n",
     "DURUŞMA TUTANAĞI\nDAVACI VEKİLİ AV. [KİŞİ-1] GELDİ. DAVALI [KİŞİ-2] GELMEDİ. "
     "TANIK [KİŞİ-3] DİNLENDİ.\n"),
    ("SANIK KURGU HAYALİ SENTETİKOĞLU SORULDU.", "SANIK [KİŞİ-1] SORULDU."),
])
def test_kg4b_rol_sozcugu_ardinda_tamami_buyuk_ad(metin, beklenen):
    cikti, _b, _h = _maskele(metin)
    assert cikti == beklenen


@pytest.mark.parametrize("metin", [
    "DAVACI VEKİLİ GELDİ. DAVALI ASİL GELMEDİ.",
    "DAVACI TARAF BEYANINDA DAVANIN KABULÜNÜ İSTEDİ.",
    "TANIK BEYANLARININ DEĞERLENDİRİLMESİ",
    "SANIK SAVUNMASININ ALINMASI VE DELİLLERİN TARTIŞILMASI",
    "SANIK HAKKINDA VERİLEN MAHKÛMİYET HÜKMÜ",
    "BİLİRKİŞİ RAPORUNA KARŞI BEYANLARIMIZ",
    "NOTER ONAYLI VEKÂLETNAME",
    "davalı KESİNLİKLE REDDETMİŞTİR; sanık HAKKINDA VERİLEN karar kesindir.",
])
def test_kg4b_tamami_buyuk_baslik_ve_tutanak_kalibi_kisi_sanilmaz(metin):
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


def test_kg4c_rol_ya_da_etiket_ardinda_bas_harfli_ad():
    cikti, bulgular, _h = _maskele(
        "Şüpheli K. SENTETİKOĞLU ile mağdur H. D. DENEMECİ arasında husumet vardır.\n"
        "TANIK : U. KURGUSAL\n")
    assert cikti == ("Şüpheli [KİŞİ-1] ile mağdur [KİŞİ-2] arasında husumet vardır.\n"
                     "TANIK : [KİŞİ-3]\n")
    assert [b["deger"] for b in bulgular] == ["K. SENTETİKOĞLU", "H. D. DENEMECİ", "U. KURGUSAL"]
    for metin in ("A. AÇIKLAMALAR\nB. DELİLLER\n", "Davalı T.C. HAZİNE aleyhine dava açılmıştır.",
                  "Davalı T.C. HAYALİKENT Valiliği aleyhine dava açılmıştır.",
                  "Bkz. madde 5. FIKRA hükmü ve C. SAVCISI mütalaası."):
        cikti, bulgular, _h = _maskele(metin)
        assert cikti == metin and bulgular == [], metin


def test_kg4d_boslukla_bolunmus_saglamasi_tutan_kimlik_no():
    cikti, bulgular, _h = _maskele("Borçlunun kayıt numarası 100 000 001 46 olarak bildirilmiştir.")
    assert cikti == "Borçlunun kayıt numarası [TCKN-1] olarak bildirilmiştir."
    assert _siniflar(bulgular) == ["TCKN"]
    cikti, _b, _h = _maskele("T.C. Kimlik No: 123 456 789 01\n")        # etiketli: sağlama tutmasa da
    assert cikti == "T.C. Kimlik No: [TCKN-1]\n"
    metin = "Kayıt 123 456 789 01 ve tutar 1 250 000 TL, tarih 12.03.2099 14.30 olarak yazılıdır."
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


def test_kg4e_kimlik_blogu_baro_sicil_ve_tapu():
    """Nüfus bilgisi (ana / baba adı, doğum, cilt / aile sıra / sıra), baro sicil numarası ve
    tapu ada / parsel kişiyi ve taşınmazı tekil olarak gösterir; ad maskelenip bunlar kalırsa
    maske işe yaramaz."""
    mh = _mh()
    assert {"KİMLİK", "SİCİL", "TAPU"} <= set(mh.SINIFLAR)
    cikti, bulgular, h = _maskele(
        "Ana Adı: Uydurma\nBaba Adı : Sentetik\nDoğum Tarihi: 01.02.2099\nDoğum Yeri: Hayalikent\n"
        "Cilt No: 12\nAile Sıra No: 345\nSıra No: 6\n")
    assert cikti == ("Ana Adı: [KİMLİK-1]\nBaba Adı : [KİMLİK-2]\nDoğum Tarihi: [KİMLİK-3]\n"
                     "Doğum Yeri: [KİMLİK-4]\nCilt No: [KİMLİK-5]\nAile Sıra No: [KİMLİK-6]\n"
                     "Sıra No: [KİMLİK-7]\n")
    assert _geri_al(cikti, h)[0].startswith("Ana Adı: Uydurma\nBaba Adı : Sentetik\n")
    cikti, _b, _h = _maskele(
        "Sanık Kurgu SENTETİKOĞLU, Sentetik ve Uydurma'dan olma, 01.02.2099 Hayalikent doğumlu, "
        "cilt 12, aile sıra 345, sıra 6 nüfusuna kayıtlıdır; Deneme oğlu, 2099 doğumlu tanık dinlendi.")
    assert cikti == ("Sanık [KİŞİ-1], [KİMLİK-1] ve [KİMLİK-2]'dan olma, [KİMLİK-3] [KİMLİK-4] doğumlu, "
                     "cilt [KİMLİK-5], aile sıra [KİMLİK-6], sıra [KİMLİK-7] nüfusuna kayıtlıdır; "
                     "[KİMLİK-8] oğlu, [KİMLİK-9] doğumlu tanık dinlendi.")
    cikti, _b, _h = _maskele(
        "Baro Sicil No: 9999\nHayalikent Barosu 8888 sicil sayılı Av. Kurgu SENTETİKOĞLU katıldı.\n")
    assert cikti == "Baro Sicil No: [SİCİL-1]\nHayalikent Barosu [SİCİL-2] sicil sayılı Av. [KİŞİ-1] katıldı.\n"
    cikti, _b, _h = _maskele(
        "Hayalikent ili 1234 ada 56 parsel sayılı taşınmaz; ayrıca Ada: 77, Parsel: 8 kayıtlıdır.")
    assert cikti == "Hayalikent ili [TAPU-1] sayılı taşınmaz; ayrıca Ada: [TAPU-2], Parsel: [TAPU-3] kayıtlıdır."
    metin = ("Sıra No: 6 numaralı delil incelendi; ada vapuru ve parsel bazında inceleme yapıldı; "
             "sicil affı ile 2 ada mevcuttur, doğumlu olduğu yer bilinmiyor.")
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


def test_kg4f_turkce_disi_latin_harfli_ad_taninir():
    cikti, bulgular, _h = _maskele(
        "Kiracı Kurgé SENTETÍK ile kiraya veren Hayâlî DENEMEÇÊ arasında sözleşme vardır.")
    assert cikti == "Kiracı [KİŞİ-1] ile kiraya veren [KİŞİ-2] arasında sözleşme vardır."
    assert [b["deger"] for b in bulgular] == ["Kurgé SENTETÍK", "Hayâlî DENEMEÇÊ"]


def test_kg4g_rapor_taninamayanlari_sabit_uyariyla_sayar(kok):
    """Tanınamayan yazımlar «bilinen sınır» diye belgede kalmaz, HER raporda sayılır."""
    mh = _mh()
    for anahtar in ("web sitesi", "sosyal medya", "Ad Soyad", "Bey / Hanım", "şirket"):
        assert anahtar in mh.KACABILIR_UYARISI, anahtar
    kod, _out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok],
                          girdi=TEMIZ_METIN.encode("utf-8"))
    assert kod == 0 and mh.KACABILIR_UYARISI in err and UYARI in err
    kod, out, _err = _kos(["--tani", "--girdi", "-", "--kok", kok],
                          girdi=TEMIZ_METIN.encode("utf-8"))
    assert mh.KACABILIR_UYARISI in out.decode("utf-8")
    kod, _out, err = _kos(["--maskele", "--girdi", "-", "--kok", kok, "--json"],
                          girdi=TEMIZ_METIN.encode("utf-8"))
    assert json.loads(err)["kacabilir"] == mh.KACABILIR_UYARISI


# ── 5. Fazla maske hukuki metni bozmasın ─────────────────────────────────────

@pytest.mark.parametrize("metin", [
    "T.C.\nYARGITAY\n3. Hukuk Dairesi\nESAS NO : 2099/1234\nKARAR NO : 2099/5678\n\n"
    "Kira alacağında zamanaşımı beş yıldır.\n",
    "DANIŞTAY\nOnuncu Daire\nEsas No : 2099/11\nKarar No : 2099/22\n",
    "T.C.\nHAYALİKENT BÖLGE ADLİYE MAHKEMESİ\n4. HUKUK DAİRESİ\nDOSYA NO : 2099/100\nKARAR NO : 2099/200\n",
])
def test_kg5a_karar_basligi_bicimindeki_cok_satirli_emsal_kunyesi_MASKELENMEZ(metin):
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


def test_kg5a_temyiz_dilekcesi_basligindaki_kendi_dosya_numarasi_yine_maskelenir():
    """Karşı örnek: başlıkta YARGITAY geçse de araya ilk derece mahkemesi girmişse numara
    emsal değil, müvekkilin KENDİ dosyasıdır."""
    metin = ("YARGITAY İLGİLİ HUKUK DAİRESİNE\nGönderilmek Üzere\n"
             "HAYALİKENT 2. ASLİYE HUKUK MAHKEMESİNE\nDOSYA NO : 2099/123\n")
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin.replace("2099/123", "[DOSYA-1]")
    assert _siniflar(bulgular) == ["DOSYA"]


def test_kg5a_ust_satirdaki_anlatimda_merci_gecmesi_kendi_dosyasini_emsal_YAPMAZ():
    """Karar başlığı kısa satırlardan oluşur. Üst satır uzun bir anlatımsa içinde «Yargıtay»
    geçmesi, alttaki etiketli numarayı emsal yapmaz (müvekkilin dosya numarası sızmasın)."""
    metin = ("Bu konuda Yargıtay 2. Hukuk Dairesi ne diyor, iştirak nafakasının artırılması "
             "koşulları nelerdir?\nDosya No: 2099/456 Esas\n")
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin.replace("2099/456", "[DOSYA-1]")
    assert _siniflar(bulgular) == ["DOSYA"]


def test_kg5a_karar_basligi_crlf_satir_sonuyla_da_taninir():
    metin = "T.C.\r\nYARGITAY\r\n3. Hukuk Dairesi\r\nESAS NO : 2099/1234\r\nKARAR NO : 2099/5678\r\n"
    cikti, bulgular, _h = _maskele(metin)
    assert cikti == metin and bulgular == []


def test_kg5b_yalniz_soyadi_siradan_bas_harfli_yazimda_BAGLANMAZ():
    """Taraf «… TÜRK» / «… ÖZEL» iken «Türk Borçlar Kanunu» ve «Özel Dairece» bozuluyordu.
    Yalnız soyadı; TAMAMI BÜYÜK yazılmışsa, kesmeli ek almışsa ya da önünde rol sözcüğü
    varsa bağlanır."""
    metin = ("DAVACI : Kurgu TÜRK\nDAVALI : Hayali ÖZEL\n"
             "Türk Borçlar Kanunu m.147 ve Türk Medeni Kanunu m.2 uygulanır. Özel Dairece verilen "
             "bozma kararına direnilmiştir. Sonra TÜRK itiraz etmiş, Özel'in vekili katılmış, "
             "davalı Özel susmuştur.\n")
    cikti, _b, _h = _maskele(metin)
    assert cikti == ("DAVACI : [KİŞİ-1]\nDAVALI : [KİŞİ-2]\n"
                     "Türk Borçlar Kanunu m.147 ve Türk Medeni Kanunu m.2 uygulanır. Özel Dairece verilen "
                     "bozma kararına direnilmiştir. Sonra [KİŞİ-1] itiraz etmiş, [KİŞİ-2]'in vekili katılmış, "
                     "davalı [KİŞİ-2] susmuştur.\n")


# ── 6. Büyük girdi: yapı (zamanlama assert'i yok) ────────────────────────────

def test_kg6_aralik_defteri_kaba_kuvvetle_ayni_karari_verir():
    """Çakışma denetimi ikili aramaya taşındı (740 KB girdide karesel maliyet ölçülmüştü).
    Hız ölçülmez; KARAR kaba kuvvetle aynı olmalı."""
    import random
    mh = _mh()
    rastgele = random.Random(20261124)
    defter, kaba = mh._Kabul(), []
    for _ in range(600):
        bas = rastgele.randrange(0, 5000)
        son = bas + rastgele.randrange(1, 40)
        beklenen = any(b < son and bas < s for b, s in kaba)
        assert defter.cakisir(bas, son) == beklenen, (bas, son)
        if not beklenen:
            defter.ekle(bas, son, None)
            kaba.append((bas, son))
    assert len(kaba) > 100
    assert [(g[0], g[1]) for g in defter.sirali()] == sorted(kaba)


def test_kg6_cok_satirli_girdide_satir_numarasi_ve_gidis_donus(tmp_path):
    mh = _mh()
    satir = "Davacı Kurgu SENTETİKOĞLU ile davalı Hayali DENEMECİ arasında %d numaralı fatura, tel 0555 000 00 01.\r\n"
    metin = "".join(satir % i for i in range(300))
    h = mh.Harita()
    cikti, bulgular = mh.maskele_metin(metin, h)
    assert len(bulgular) == 900 and len(h.kayitlar) == 3
    assert [b["satir"] for b in bulgular[:4]] == [1, 1, 1, 2] and bulgular[-1]["satir"] == 300
    assert _geri_al(cikti, h)[0] == metin


# ── 7. Onarım sırasında ölçülen ek sınırlar ──────────────────────────────────

def test_kg7_unvan_kisaltmasi_ardinda_bas_harfli_ad_ve_kurumsal_numara():
    cikti, bulgular, _h = _maskele(
        "Davalı vekili Av. K. SENTETİKOĞLU, 0850 000 00 01 numaralı hattan aranmıştır.")
    assert cikti == "Davalı vekili Av. [KİŞİ-1], [TEL-1] numaralı hattan aranmıştır."
    assert [b["deger"] for b in bulgular] == ["K. SENTETİKOĞLU", "0850 000 00 01"]


def test_kg7_ad_bayragiyla_verilen_tek_sozcuk_her_yerde_aranir_ve_haritaya_islenir(tmp_path):
    """Avukatın --ad ile KENDİSİ verdiği tek sözcük (ör. çocuğun ön adı) baş harfi büyük her
    yazımda maskelenir; motorun kendi bulduğu çıplak soyadı ise yalnız büyük / kesmeli /
    rol sözcüklü yazımda bağlanır (bkz. kg5b)."""
    mh = _mh()
    h = mh.Harita()
    cikti, _b = mh.maskele_metin(
        "Ortak çocuk Kurgucan okula gitmektedir; KURGUCAN ve Kurgucan'ın velayeti, kurgucan değil.",
        h, adlar=["Kurgucan"])
    assert cikti == ("Ortak çocuk [KİŞİ-1] okula gitmektedir; [KİŞİ-1] ve [KİŞİ-1]'ın velayeti, "
                     "kurgucan değil.")
    h2, _ham = _harita_gidis_donus(h, tmp_path)
    assert h2.kayitlar[0]["acik"] is True and h2.kayitlar[0]["kanit"] == "guclu"
    cikti, _b = mh.maskele_metin("Sonra Kurgucan eve dönmüştür.", h2)
    assert cikti == "Sonra [KİŞİ-1] eve dönmüştür."


@pytest.mark.parametrize("metin", [
    "TANIK SORU PLANI VE DELİL TEDARİK PLANI",
    "AV. ÜCRET SÖZLEŞMESİ VE AV. ASGARİ ÜCRET TARİFESİ",
    "Dergi atfı: Cilt 12, Sayı 3, Sıra No: 6.",
    "Çağdaş Türk hukuku ve Yeni Türk Ticaret Kanunu",
])
def test_kg7_baslik_ve_atif_kaliplari_maskelenmez(metin):
    cikti, bulgular, _h = _maskele(metin, adlar=["Kurgu TÜRK"])
    assert cikti == metin and bulgular == []
