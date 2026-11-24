# -*- coding: utf-8 -*-
"""DAİRE DESENİ — TÜRKÇE EK TOLERANSI («8. Dairesi'nin», «12. Hukuk Dairesinin»).

NEDEN VAR: dilekçe düzyazısında daire adı neredeyse her zaman iyelik ve hâl ekiyle
yazılır: «Danıştay 8. Dairesi'nin … sayılı kararı», «Yargıtay 12. Hukuk Dairesinin …».
`kunye_ortak.DAIRE_RE` yalnız yalın biçimleri («8. Daire», «12. HD», «12. Hukuk
Dairesi» + harf dışı karakter) tanıyordu; ekli biçimde `daire_key` None dönüyordu.
Sonuç hukuken ağırdır: daire bilinmeyince merci katmanı devre dışı kalır
(`kutuk_satiri_kunyeyle_eslesir` «daire verilmişse FARKLI daire eşleşmez» dalına hiç
girmez) ve AYNI esas/karar numaralı BAŞKA dairenin kararı teyitli sayılabilir. Esas
ve karar numarası daire içinde tekildir, mahkeme genelinde değil; yanlış daireye
bağlanan künye, uydurma künyeyle aynı sonucu doğurur (anayasa m.5).

Künyeler kurgusaldır (2099 yılı); gerçek karar ya da dosya yoktur.
"""
import importlib.util
import pathlib

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
KUNYE_ORTAK = SKILLS / "oa-kontrol" / "scripts" / "kunye_ortak.py"
ZINCIR = SKILLS / "oa-ictihat" / "scripts" / "kanun_yolu_zinciri.py"


def _yukle(ad, yol):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def ko():
    return _yukle("_daire_ek_kunye_ortak", KUNYE_ORTAK)


EKLI = [
    ("Danıştay 8. Dairesi'nin 01.02.2099 tarih ve E.2099/1, K.2099/2 sayılı kararı", ("8", "D")),
    ("Danıştay 8. Dairesi’nin 01.02.2099 tarih ve E.2099/1, K.2099/2 sayılı kararı", ("8", "D")),
    ("Danıştay 8. Dairesinin E. 2099/1, K. 2099/2 sayılı kararında", ("8", "D")),
    ("Danıştay 8. Dairesi E. 2099/1 K. 2099/2", ("8", "D")),
    ("Danıştay 8. Dairesince verilen karar", ("8", "D")),
    ("8. Dairece verilen E. 2099/1 sayılı karar", ("8", "D")),
    ("Yargıtay 12. Hukuk Dairesinin E. 2099/1, K. 2099/2 sayılı ilamı", ("12", "HD")),
    ("Yargıtay 12. Hukuk Dairesince", ("12", "HD")),
    ("Yargıtay 9. Ceza Dairesinin E. 2099/1 sayılı kararı", ("9", "CD")),
    ("Bölge İdare Mahkemesi 4. İdari Dava Dairesinin kararı", ("4", "İDD")),
    ("Bölge İdare Mahkemesi 3. Vergi Dava Dairesince", ("3", "VDD")),
]


@pytest.mark.parametrize("metin,beklenen", EKLI, ids=[m[:34] for m, _ in EKLI])
def test_ekli_daire_adi_TANINIR(ko, metin, beklenen):
    assert ko.daire_key(metin) == beklenen


YALIN = [
    ("Yargıtay 12. HD, E. 2099/1, K. 2099/2", ("12", "HD")),
    ("Yargıtay 12. HD'nin E. 2099/1 sayılı kararı", ("12", "HD")),
    ("Yargıtay 9. CD E. 2099/1", ("9", "CD")),
    ("Danıştay 8. D., E. 2099/1, K. 2099/2", ("8", "D")),
    ("Danıştay 8. Daire E. 2099/1", ("8", "D")),
    ("Yargıtay 12. Hukuk Dairesi'nin E. 2099/1 sayılı kararı", ("12", "HD")),
    ("Yargıtay 12. Hukuk Dairesi, E. 2099/1", ("12", "HD")),
]


@pytest.mark.parametrize("metin,beklenen", YALIN, ids=[m[:34] for m, _ in YALIN])
def test_yalin_bicimler_AYNEN_taninir(ko, metin, beklenen):
    """Geriye uyum: bugüne kadar tanınan biçimlerin hükmü değişmez."""
    assert ko.daire_key(metin) == beklenen


@pytest.mark.parametrize("metin", [
    "8. Dava konusu işlem",
    "3. Davalı idarenin savunması",
    "2. Defter kayıtları",
    "15. Dönem beyannamesi",
    "5. Dakika itibarıyla",
    "8. HDD kaydı",
    "4. CDN adresi",
    "12. Hukuki nedenler",
    "7. Cezaevi yazısı",
])
def test_daire_olmayan_numarali_ifade_DAIRE_SAYILMAZ(ko, metin):
    """Desen genişlerken gövde gürültüsünü daire sanmamalı (yanlış merci çelişkisi
    gerçek teyidi düşürür)."""
    assert ko.daire_key(metin) is None


def test_daire_kumesi_ekli_bicimleri_toplar(ko):
    metin = ("Danıştay 8. Dairesi'nin E. 2099/1 sayılı kararı ile aynı Mahkemenin "
             "6. Dairesinin E. 2099/3 sayılı kararı ve Yargıtay 12. Hukuk Dairesince "
             "verilen karar")
    assert ko.daire_kumesi(metin) == {("8", "D"), ("6", "D"), ("12", "HD")}


def test_ekli_kunyede_FARKLI_DAIRENIN_kutuk_satiri_ESLESMEZ(ko):
    """Asıl sonuç: taslak «8. Dairesi'nin» diyor, kütükte aynı numaralarla 6. Daire var.
    Onarımdan önce taslağın dairesi None olduğu için bu satır teyit sayılıyordu."""
    daire = ko.daire_key("Danıştay 8. Dairesi'nin 01.02.2099 tarih ve E.2099/1, "
                         "K.2099/2 sayılı kararı")
    assert daire == ("8", "D")
    baska = "| 2099-02-01 | arama | Danıştay 6. Dairesi E. 2099/1 K. 2099/2 | kurgusal | — |"
    ayni = "| 2099-02-01 | arama | Danıştay 8. Dairesinin E. 2099/1 K. 2099/2 | kurgusal | — |"
    assert ko.kutuk_satiri_kunyeyle_eslesir(baska, "2099/1", "2099/2", daire) is False
    assert ko.kutuk_satiri_kunyeyle_eslesir(ayni, "2099/1", "2099/2", daire) is True


def test_ekli_kunyede_kutuk_satirinin_dairesi_OKUNUR(ko):
    satir = "| 2099-02-01 | arama | Danıştay 6. Dairesinin E. 2099/1 K. 2099/2 | kurgusal | — |"
    assert ko.kutuk_satiri_dairesi(satir, "2099/1", "2099/2") == ("6", "D")


def test_taslaktan_cikarilan_atif_dairesini_TASIR(ko):
    """Uçtan uca: düzyazıdaki künyeden çıkarılan atıf kaydı daireyi taşımalı; teyit ve
    muhakeme denetimi merci karşılaştırmasını bu alandan yapar."""
    metin = ("Somut olaya en yakın örnek, Danıştay 8. Dairesi'nin 01.02.2099 tarih ve "
             "E.2099/1, K.2099/2 sayılı kararıdır.\n")
    atiflar = ko.esas_karar_atiflari(metin)
    assert atiflar, "künye hiç çıkarılamadı"
    assert any(a.get("daire_key") == ("8", "D") for a in atiflar), atiflar


def test_yedek_desen_de_ekli_bicimi_tanir():
    """kanun_yolu_zinciri.py, kunye_ortak yüklenemezse kendi yedek desenine düşer; iki
    desen ayrışırsa aynı künye iki motorda farklı daireye bağlanır."""
    zincir = _yukle("_daire_ek_zincir", ZINCIR)
    for metin, no in (("3. Hukuk Dairesinin kararı", "3"), ("8. Dairesi'nin kararı", "8"),
                      ("12. HD kararı", "12")):
        m = zincir._MIN_DAIRE_RE.search(metin)
        assert m is not None and m.group(1) == no, metin
    assert zincir._MIN_DAIRE_RE.search("8. Dava konusu işlem") is None
