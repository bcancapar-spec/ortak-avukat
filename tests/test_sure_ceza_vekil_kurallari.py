# -*- coding: utf-8 -*-
"""SÜRE KATALOĞU — CEZA YARGILAMASINDA MÜDAFİ VE VEKİL SÜRELERİ (2026-11-24).

NEDEN VAR: katalogda ceza yargılaması için yalnız üç kural vardı (itiraz, istinaf,
temyiz). Oysa müdafiin ve katılan vekilinin kaçırabileceği süreler bunlardan ibaret
değildir: eski hâle getirme, kovuşturmaya yer olmadığına dair karara itiraz, istinaf ve
temyiz dilekçesine cevap, tebliğnameye cevap, başsavcılık itirazına cevap, koruma
tedbirleri nedeniyle tazminat istemi, şikâyet süresi. YOL-HARITASI «Sıradaki» (b)
kaleminin ceza ayağıdır.

Her kural resmî kanun metninden teyit edilerek yazıldı (mevzuat.gov.tr; 5271 sayılı
Kanun m.41, m.142, m.173, m.277, m.297, m.308, m.308/A, m.311, m.331; 5237 sayılı Kanun
m.73 — 2026-11-24). Teyit turunun gösterdiği üç şey bu testlerle kilitlenir, çünkü
hafızadan yazılsaydı üçü de yanlış çıkardı:
  · istinaf ve temyiz dilekçesine cevap süresi İKİ HAFTADIR (bir hafta / yedi gün değil);
  · CMK m.295 (temyiz gerekçesi — ek dilekçe) MÜLGADIR; katalogda böyle bir kural olamaz;
  · Yargıtay Cumhuriyet Başsavcısının itiraz süresi ÜÇ AYDIR ve sanık lehine itirazda
    süre aranmaz.

Adli tatil: CMK m.331/4 metni geneldir; ancak bu sürelere uygulanmasına ilişkin içtihat
teyidi yapılmadı. Kurallar TEMKİNLİ kaydedildi (uzatma yok — erken tarih); müdafi için
erken tarih güvenlidir, geç tarih telafisizdir.
"""
import datetime
import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
BETIK = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-sure" / "scripts" / "hesapla_sure.py"
KATALOG = BETIK.with_name("sure_kurallari.json")
TEYIT = "2026-11-24"

# kural: (miktar, birim, izinli başlangıç, kaynakta geçmesi gereken parçalar)
BEKLENEN = {
    "cmk_eski_hale_getirme": (2, "hafta", ["olay"], ["CMK m.41/1", "ENGELİN KALKMASINDAN"]),
    "cmk_kyok_itiraz": (2, "hafta", ["teblig"], ["CMK m.173/1", "sulh ceza hâkimliğine"]),
    "cmk_istinaf_cevap": (2, "hafta", ["teblig"], ["CMK m.277/1", "iki hafta"]),
    "cmk_temyiz_cevap": (2, "hafta", ["teblig"], ["CMK m.297/1", "iki hafta"]),
    "cmk_tebligname_cevap": (2, "hafta", ["teblig"], ["CMK m.297/3", "tebliğname"]),
    "cmk_bam_itiraz_cevap": (2, "hafta", ["teblig"], ["CMK m.308/A", "ESASLI"]),
    "cmk_tazminat_istem": (3, "ay", ["teblig"], ["CMK m.142/1", "üç ay"]),
    "cmk_tazminat_istem_azami": (1, "yil", ["olay"], ["CMK m.142/1", "bir yıl"]),
    "cmk_yenileme_aihm": (1, "yil", ["olay"], ["CMK m.311/1-f", "KESİNLEŞTİĞİ"]),
    "cmk_ycb_itiraz": (3, "ay", ["olay"], ["CMK m.308/1", "SANIĞIN LEHİNE İTİRAZDA SÜRE ARANMAZ"]),
    "cmk_bam_cb_itiraz": (1, "ay", ["olay"], ["CMK m.308/A", "SANIĞIN LEHİNE İTİRAZDA SÜRE ARANMAZ"]),
    "tck_sikayet": (6, "ay", ["ogrenme"], ["TCK m.73/1-2", "FİİLİ VE FAİLİN KİM OLDUĞUNU"]),
    "tck_sikayet_hakaret_azami": (2, "yil", ["olay"], ["TCK m.73/2", "HAKARET"]),
}
KURAL_ID = sorted(BEKLENEN)


def _katalog():
    return json.loads(KATALOG.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def mod():
    spec = importlib.util.spec_from_file_location("_ceza_vekil_hesapla_sure", BETIK)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _cli(*args):
    cp = subprocess.run([sys.executable, "-X", "utf8", str(BETIK)] + list(args),
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


@pytest.mark.parametrize("kural", KURAL_ID)
def test_kural_katalogda_ve_resmi_metne_uygun(kural):
    miktar, birim, baslangic, parcalar = BEKLENEN[kural]
    k = _katalog()["kurallar"]
    assert kural in k, "katalogda yok"
    v = k[kural]
    assert (v["miktar"], v["birim"]) == (miktar, birim)
    assert v["izinli_baslangic_turleri"] == baslangic
    assert v["mcp_teyit_tarihi"] == TEYIT
    for p in parcalar:
        assert p in v["kaynak"], p
    assert "20" + "26-" not in v["kaynak"], "teyit tarihi kaynak metnine yazılmaz (B-21)"


@pytest.mark.parametrize("kural", KURAL_ID)
def test_kural_adli_tatilde_TEMKINLI_kayitli(kural):
    """İçtihat teyidi yok → uzatma uygulanmaz, erken tarih esastır; CMK m.331/4 okuması
    yalnız karşılaştırma için gösterilir."""
    v = _katalog()["kurallar"][kural]
    assert v["adli_tatil"] == "uygulanmaz" and v["adli_tatil_teyitli"] is False
    assert v["son_gun_kaymasi"] is True
    assert v["adli_tatil_dayanak"].startswith("TEYİT BEKLİYOR") and "CMK m.331/4" in v["adli_tatil_dayanak"]


@pytest.mark.parametrize("kural", KURAL_ID)
def test_gomulu_ikiz_tablolar_katalogla_AYNI(mod, kural):
    v = _katalog()["kurallar"][kural]
    assert mod._GOMULU_KURALLAR[kural] == (v["miktar"], v["birim"], v["kaynak"])
    assert mod._GOMULU_TEYIT[kural] == v["mcp_teyit_tarihi"]
    assert mod._GOMULU_BASLANGIC[kural] == v["izinli_baslangic_turleri"]
    g = mod._GOMULU_REJIM[kural]
    for alan in ("adli_tatil", "adli_tatil_teyitli", "son_gun_kaymasi", "adli_tatil_dayanak"):
        assert g[alan] == v[alan], alan
    assert mod._TEMKINLI_ALTERNATIF[kural] == "cmk331", "diğer okuma CMK m.331/4 olmalı"
    assert mod.kural_kolu(kural) == "ceza"


def test_mulga_temyiz_gerekcesi_icin_KURAL_YOK():
    d = _katalog()
    for ad in d["kurallar"]:
        assert "295" not in ad and "gerekce" not in ad, ad
    assert "m.295" in d["_dikkat_cmk"] and "MÜLGA" in d["_dikkat_cmk"]


def test_cevap_sureleri_IKI_HAFTA_bir_hafta_degil():
    k = _katalog()["kurallar"]
    for ad in ("cmk_istinaf_cevap", "cmk_temyiz_cevap", "cmk_tebligname_cevap",
               "cmk_bam_itiraz_cevap"):
        assert (k[ad]["miktar"], k[ad]["birim"]) == (2, "hafta"), ad


def _is_gunune_kaydir(g):
    while g.weekday() >= 5:
        g += datetime.timedelta(days=1)
    return g


def test_cli_cevap_suresi_iki_hafta_hesaplar():
    teblig = datetime.date(2099, 3, 2)
    son = _is_gunune_kaydir(teblig + datetime.timedelta(weeks=2))
    kod, out = _cli("--kural", "cmk_istinaf_cevap", "--teblig", teblig.isoformat(),
                    "--yargi", "ceza", "--flagsiz")
    assert kod == 0, out
    assert "HESAPLANAN SON GÜN" in out and son.isoformat() in out, out
    assert "CMK m.277/1" in out


def test_cli_adli_tatilde_ERKEN_tarihi_esas_alir_ve_diger_okumayi_gosterir():
    """Tebliğ tatil içinde: temkinli plan uzatmasız (erken) tarihtir; CMK m.331/4
    okumasının verdiği geç tarih manşet OLAMAZ."""
    teblig = datetime.date(2099, 8, 3)
    erken = _is_gunune_kaydir(teblig + datetime.timedelta(weeks=2))
    kod, out = _cli("--kural", "cmk_temyiz_cevap", "--teblig", teblig.isoformat(),
                    "--yargi", "ceza", "--flagsiz")
    assert kod == 0, out
    assert "TEYİT BEKLİYOR" in out, out
    manset = [s for s in out.splitlines() if "HESAPLANAN SON GÜN" in s]
    assert manset and erken.isoformat() in manset[0], manset


def test_cli_ceza_kurali_hukuk_koluyla_KOSMAZ():
    """cmk_ ve tck_ kuralları ceza kolundadır; kol beyanı uyuşmazsa hesap durur."""
    for kural in ("cmk_istinaf_cevap", "tck_sikayet"):
        kod, out = _cli("--kural", kural, "--teblig", "2099-03-02", "--yargi", "hukuk", "--flagsiz")
        assert kod != 0 or "HESAPLANAN SON GÜN" not in out, out


def test_cli_sikayet_suresi_alti_ay():
    son = _is_gunune_kaydir(datetime.date(2099, 9, 10))
    kod, out = _cli("--kural", "tck_sikayet", "--teblig", "2099-03-10", "--yargi", "ceza",
                    "--baslangic-turu", "ogrenme", "--flagsiz")
    assert kod == 0, out
    assert son.isoformat() in out and "TCK m.73" in out, out
