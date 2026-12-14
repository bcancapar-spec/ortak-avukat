# -*- coding: utf-8 -*-
"""LAYER 0 HUKUKİ METİNDE YANLIŞ ALARM VERMEZ — ve gerçek veriyi yine yakalar.

NEDEN VAR — ölçüm (2026-12-01, ilk canlı test): 14 teyit çağrısının 5'i (%36) Layer 0'da
reddedildi; beşi de yalnız hukuki metindi:
- `documentId <10 hane>` (resmî içtihat portalının karar kimliği) → «telefon numarası» (3 kez);
  aynı kimlik `https://mevzuat.adalet.gov.tr/ictihat/<kimlik>` adresinde de «telefon» sayıldı;
- `… TBK 23 TBK 100 …` (iki kanun maddesi) → «araç plakası»;
- Türkçe karaktersiz `Turk Borclar Kanunu` → «olası ad-soyad».
Sonuç: model bilinçli geçiş bayrağını alışkanlık yaptı (14 adresin 10'u onaylı geçişle yazıldı),
[G7] üç kararın üçünde «Layer 0 bilinçli geçiş» uyarısı bastı ve `gizlilik_tara.py` aynı adresi
dilekçede «telefon» diye ASK'a çevirdi. Yanlış alarm üreten kapı gerçek alarmı da geçirtir.

Sözleşme (bu dosya kilitler) — her daraltma TERS YÖNÜYLE birlikte:
- Karar kimliği yalnız DAR bağlamda telefon sayılmaz: etiketli (`documentId …`) bitişik 10 hane
  ya da resmî içtihat portalının `/ictihat/<kimlik>` yolu; cep biçimli (5 ile başlayan) dizi,
  ayraçlı yazım, etiketsiz dizi, başka alan adı/yol/sorgu dizesi YİNE yakalanır.
- Kanun/daire kısaltması yalnız HUKUKİ BAĞLAMDA plaka sayılmaz (öncesinde kanun kısaltması,
  merci ya da madde sözcüğü); bağlamsız `34 TBK 100` YİNE plakadır.
- Kurumsal ve kişi-bağlam sözlükleri Türkçe karaktersiz yazımı da tanır: `Turk Borclar` geçer,
  `Muvekkil Ahmet Yilmaz …` YAKALANIR (eskiden ASCII yazımla kaçıyordu).

Sentetik fikstür — gerçek müvekkil verisi yok (anayasa m.7); sayılar uydurmadır.
"""
import importlib.util
import pathlib
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
HAFIZA = SKILLS / "oa-pipeline" / "scripts" / "oa_hafiza.py"
GIZLILIK = SKILLS / "oa-gizlilik" / "scripts" / "gizlilik_tara.py"
KUNYE_ORTAK = SKILLS / "oa-kontrol" / "scripts" / "kunye_ortak.py"
PORTAL = "https://mevzuat.adalet.gov.tr/ictihat/"


def _yukle(ad, yol):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def oh():
    return _yukle("_oh_layer0_hukuki", HAFIZA)


@pytest.fixture(scope="module")
def gt():
    return _yukle("_gt_layer0_hukuki", GIZLILIK)


# ── 1. Karar kimliği ≠ telefon (sorgu yüzeyi) ────────────────────────────────

@pytest.mark.parametrize("sorgu", [
    "documentId 1234567890 (Y.11.HD E.2023/402 K.2024/2510)",
    "documentId: 1234567890",
    "documentId=1234567890 karar tam metni",
    "DocumentID 1098765432",
])
def test_etiketli_karar_kimligi_telefon_sayilmaz(oh, sorgu):
    assert oh._layer0_sorgu_tara(sorgu) is None


@pytest.mark.parametrize("sorgu", [
    "1234567890",                                   # etiketsiz çıplak 10 hane
    "karar 1234567890",                             # etiket değil
    "documentId 5321234567",                        # etiketli ama cep biçimi (5 ile başlar)
    "documentId 123 456 78 90",                     # etiketli ama ayraçlı yazım
    "0532 123 45 67 numaralı hat",
    "+90 532 123 45 67",
    "(0258) 123 45 67",
])
def test_telefon_bicimli_dizi_yine_yakalanir(oh, sorgu):
    assert oh._layer0_sorgu_tara(sorgu) == "telefon numarası deseni"


def test_etiketli_onbir_hane_yine_yakalanir(oh):
    """Etiket 11 haneli diziyi (TCKN ya da 0'lı cep) aklamaz."""
    assert oh._layer0_sorgu_tara("documentId 05321234567") is not None


# ── 2. Karar kimliği ≠ telefon (adres yüzeyi) ────────────────────────────────

@pytest.mark.parametrize("adres", [PORTAL + "1234567890", PORTAL + "1234567890/", PORTAL + "1098765432"])
def test_resmi_portal_karar_adresi_telefon_sayilmaz(oh, adres):
    assert oh._kaynak_url_layer0_tara(adres) is None


@pytest.mark.parametrize("adres", [
    PORTAL + "5321234567",                                              # cep biçimi
    PORTAL + "05321234567",
    PORTAL + "1234567890?tel=1234567890",                               # sorgu dizesi taranır
    PORTAL + "1234567890#1234567890",
    "https://mevzuat.adalet.gov.tr/mevzuat/1234567890",                 # başka yol
    "https://mevzuat.adalet.gov.tr/ictihat/ek/1234567890",              # daha derin yol
    "https://ornek.gov.tr/ictihat/1234567890",                          # başka alan adı
    "https://mevzuat.adalet.gov.tr.ornek.com/ictihat/1234567890",       # benzer görünen alan adı
])
def test_adreste_telefon_bicimli_dizi_yine_yakalanir(oh, adres):
    assert oh._kaynak_url_layer0_tara(adres) == "telefon numarası deseni"


def test_muaf_tutulan_alan_adi_resmi_kaynak_listesinde():
    """Tek kaynak: karar adresi muafiyeti yalnız beyaz listedeki içtihat portalı içindir."""
    ko = _yukle("_ko_layer0_hukuki", KUNYE_ORTAK)
    assert ko.resmi_kaynak_mi(PORTAL + "1234567890")


# ── 3. Kanun maddesi ≠ plaka ─────────────────────────────────────────────────

@pytest.mark.parametrize("sorgu", [
    "HMK 281 TTK 1409 TBK 23 TBK 100 madde metinleri",
    "TBK 49 TMK 24 kusur sorumluluğu",
    "madde 23 TBK 100 ifa yeri",
    "Yargıtay 17 HD 2019/1234 emsal",
])
def test_kanun_ve_daire_kisaltmasi_hukuki_baglamda_plaka_sayilmaz(oh, sorgu):
    assert oh._layer0_sorgu_tara(sorgu) is None


@pytest.mark.parametrize("sorgu", [
    "34 ABC 123",
    "plaka 34 ABC 123",
    "34 TBK 100 plakalı araç",                      # kısaltma harfli GERÇEK plaka — bağlam hukuki değil
    "kazaya karışan 23 TBK 100 plakalı araç",
    "TBK 49 uyarınca 34 ABC 123 plakalı araç",      # hukuki bağlam başka bir plakayı aklamaz
])
def test_plaka_yine_yakalanir(oh, sorgu):
    assert oh._layer0_sorgu_tara(sorgu) == "araç plakası deseni"


# ── 3b. Plaka muafiyeti DAR kalır (2026-12-14, heyet GÜVENLİK G-1) ───────────
# NEDEN VAR: muafiyetin öncül kümesi beyan edilen üç sınıftan (kanun ve daire kısaltması,
# yüksek merci adı, madde sözcüğü) genişti — kurumsal kümenin TAMAMI öncül sayılıyordu.
# «tazminat 34 HD 1234 plakalı araç» biçimindeki gerçek plaka bulgu vermiyordu (heyet
# ölçümü: altı sentetik sorgu önceki sürümde 6/6 bulgu, bu dalda 6/6 temiz). Plaka kişiyi
# belirleyen veridir; bu yüzeyde onu gören tek ağ bu kapıdır.

GUNDELIK_ONCULLER = ("tazminat", "karar", "esas", "dava", "kanun", "rapor", "icra", "ceza")
IKI_HARFLI_KISALTMALAR = ("HD", "CD", "İD", "İK", "AY", "BK", "MK")


@pytest.mark.parametrize("oncul", GUNDELIK_ONCULLER)
def test_gundelik_hukuk_sozcugu_plakayi_AKLAMAZ(oh, oncul):
    assert oh._layer0_sorgu_tara(f"{oncul} 34 HD 1234 plakalı araç") == "araç plakası deseni"
    assert oh._layer0_sorgu_tara(f"{oncul} 34 HD 1234") == "araç plakası deseni"


@pytest.mark.parametrize("harf", IKI_HARFLI_KISALTMALAR)
def test_iki_harfli_kisaltma_harfli_GERCEK_plaka_yakalanir(oh, harf):
    for arac in ("plakalı araç", "plakalı kamyon", "plakalı otomobil"):
        assert oh._layer0_sorgu_tara(f"dava 06 {harf} 4321 {arac}") == "araç plakası deseni"


@pytest.mark.parametrize("sorgu", [
    "Yargıtay 34 HD 1234 plakalı araç",           # öncül geçerli ama ardından plaka sözcüğü
    "TBK 49 TMK 24 plakalı otomobil",
    "madde 23 TBK 100 plakalı kamyon",
    "Yargıtay 17 HD 2019 aracın sürücüsü",
])
def test_ardindan_plaka_ya_da_arac_sozcugu_gelirse_muafiyet_YOK(oh, sorgu):
    assert oh._layer0_sorgu_tara(sorgu) == "araç plakası deseni"


@pytest.mark.parametrize("sorgu", [
    "madde 34 HAK 123 hükmü",                     # harf grubu kurumsal sözcük ama kısaltma değil
    "Yargıtay 34 İŞ 1234 emsal",
])
def test_kisaltma_OLMAYAN_harf_grubu_muaf_degil(oh, sorgu):
    assert oh._layer0_sorgu_tara(sorgu) == "araç plakası deseni"


@pytest.mark.parametrize("sorgu", [
    "Danıştay 13 İD 2020/123 emsal",
    "Yargıtay 12 CD 2021/4567 kararı",
    "TCK 53 CMK 231 hükmün açıklanmasının geri bırakılması",
    "İİK 67 İİK 68 itirazın iptali",
    "Yargıtay 17 HD 2019/1234 trafik kazası araç değer kaybı",   # araç sözcüğü HEMEN ardında değil
    "TBK 49 TBK 520 aracılık sözleşmesi",                        # «aracılık» taşıt değil
    "TTK 10 TTK 1178 taşıtan sorumluluğu",                       # «taşıtan» taşıt değil
])
def test_dar_baglamdaki_hukuki_atif_yine_plaka_SAYILMAZ(oh, sorgu):
    """Ters yön bekçisi: daraltma, 2026-12-01'de ölçülen yanlış alarmı geri getirmemeli."""
    assert oh._layer0_sorgu_tara(sorgu) is None


def test_oncul_kumesi_BEYAN_EDILEN_uc_sinifla_sinirli(oh):
    gundelik = {oh._duz(k) for k in GUNDELIK_ONCULLER}
    assert not (gundelik & oh._HUKUKI_ONCUL_DUZ), gundelik & oh._HUKUKI_ONCUL_DUZ
    assert {"tbk", "hd", "yargitay", "danistay", "madde"} <= oh._HUKUKI_ONCUL_DUZ
    assert oh._HUKUKI_KISALTMA_DUZ <= oh._KURUMSAL_DUZ, "kısaltmalar kurumsal kümenin parçası kalmalı"
    assert gundelik <= oh._KURUMSAL_DUZ, "kurumsal küme (ad-soyad sezgisi için) daralmamalı"


# ── 4. Türkçe karaktersiz yazım ──────────────────────────────────────────────

@pytest.mark.parametrize("sorgu", [
    "Turk Borclar Kanunu madde 23 ve madde 100",
    "Turk Ticaret Kanunu madde 1409 sigortanin kapsami",
    "Hukuk Muhakemeleri Kanunu madde 281 bilirkisi raporuna itiraz",
    "Yargitay Hukuk Genel Kurulu makine kirilmasi",
    "Bolge Adliye Mahkemesi istinaf karari",
])
def test_ascii_yazimli_kurum_adi_ad_soyad_sayilmaz(oh, sorgu):
    assert oh._layer0_sorgu_tara(sorgu) is None


@pytest.mark.parametrize("sorgu", [
    "Ahmet Yilmaz hakkinda emsal karar",
    "Ahmet Yılmaz",
    "Muvekkil Ahmet Yilmaz Tazminat Davasi",        # ASCII kişi-bağlamı: eskiden başlık sayılıp KAÇIYORDU
    "Davali Mehmet Demir Alacak Davasi",
])
def test_kisi_adi_ascii_yazimla_da_yakalanir(oh, sorgu):
    assert (oh._layer0_sorgu_tara(sorgu) or "").startswith("olası ad-soyad kalıbı")


# ── 5. Tam tarayıcı (gizlilik_tara) — dilekçedeki karar adresi ───────────────

def test_tam_tarayici_karar_adresini_telefon_saymaz(gt):
    desen = gt._DokumanIdAyrikTelefonDeseni()
    assert desen.search("(Yargıtay 11. HD, E. 2023/402, K. 2024/2510; " + PORTAL + "1234567890)") is None
    assert desen.search("documentId 1234567890") is None            # mevcut etiket muafiyeti durur


@pytest.mark.parametrize("metin", [
    "Tel: 0532 123 45 67",
    "iletişim 1234567890",
    "(" + PORTAL + "5321234567)",
    "(https://ornek.com/ictihat/1234567890)",
    "(" + PORTAL + "1234567890) ve 0532 123 45 67",
])
def test_tam_tarayici_telefonu_yine_yakalar(gt, metin):
    assert gt._DokumanIdAyrikTelefonDeseni().search(metin) is not None


def test_tam_tarayici_cli_karar_adresli_metinde_telefon_demez(tmp_path):
    taslak = tmp_path / "taslak.md"
    taslak.write_text("Yerleşik içtihat da bu yöndedir (Yargıtay 11. HD, E. 2023/402, K. 2024/2510; "
                      + PORTAL + "1234567890).\n", encoding="utf-8")
    cp = subprocess.run([sys.executable, str(GIZLILIK), str(taslak), "--mod", "strict"], capture_output=True,
                        text=True, encoding="utf-8", errors="replace")
    assert "Telefon" not in (cp.stdout or ""), cp.stdout
