# -*- coding: utf-8 -*-
"""TESLİM MAKBUZU MODELE DOĞRU SÖYLENİR — yanlış yeşil yok, zincir dışı UDF görünür.

NEDEN VAR — ölçüm (2026-12-01, ilk canlı test):
1. Yeşil makbuzdan SONRA taslak düzenlendi. DURUM.md bunu yakaladı («✗ TESLİM MAKBUZU: …
   taslak SONRADAN DEĞİŞTİRİLMİŞ (sha uyumsuz)»), ama sonraki turda modele giden zincir
   özeti «teslim makbuzu: YEŞİL» dedi: özet yalnız makbuzdaki `exit_kodu`na bakıyordu.
   Aynı ✗ satırı «SON DENETİM UYARILARI»na da girmedi (yalnız ⚠ satırları taşınıyordu).
   Teslim klasöründeki UDF o sırada taslaktan eskiydi.
2. Teslim paketi UDF kapısında durunca UDF zincir dışı yoldan üretildi, ardından makbuz
   `--udf-yok` ile yeşil kesildi. `_udf_makbuzsuz_uyarisi` "makbuzdan ESKİ her .udf makbuzun
   kapsamındadır" varsaydığı için sustu — oysa makbuz o taslak için UDF'siz kesilmişti.
3. «MÜHÜR-KIRIK ÜRÜN (2)» satırı tek dosyayı iki kez saydı: Windows'ta `40-UYAP` ve `40-uyap`
   aynı dizindir.

Sözleşme (bu dosya kilitler):
- Zincir özeti «YEŞİL»i yalnız makbuz taslağın bugünkü baytlarını kapsıyorsa söyler.
- Makbuz bütünlüğü ✗ satırı sonraki tura taşınır ve ilk sırada durur; olağan «statü YOK»
  satırları taşınmaz (eski sözleşme durur).
- Makbuz UDF'siz kesilmişse aynı taslağın `_oa/cikti`daki UDF'i yaşına bakılmadan zincir
  dışıdır; makbuzun kendi UDF'i ve başka adlı eski UDF'ler eskisi gibi uyarılmaz.
- Aynı dosya bir kez sayılır.

Sentetik fikstür — gerçek müvekkil verisi yok (anayasa m.7).
"""
import datetime
import hashlib
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import zipfile

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
PIPELINE = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-pipeline" / "scripts" / "pipeline_kayit.py"


@pytest.fixture(scope="module")
def pk():
    spec = importlib.util.spec_from_file_location("_pk_makbuz_dogrulugu", PIPELINE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sha(yol):
    return hashlib.sha256(pathlib.Path(yol).read_bytes()).hexdigest()


def _udf(yol):
    with zipfile.ZipFile(yol, "w") as zf:
        zf.writestr("content.xml", "<template/>")


def _eskit(yol, saniye):
    t = pathlib.Path(yol).stat().st_mtime - saniye
    os.utime(yol, (t, t))


def _hat(kok):
    """Hattı açılmış kurgusal kök + `_oa/cikti`de bir taslak."""
    cp = subprocess.run([sys.executable, str(PIPELINE), "--kok", str(kok), "--baslat", "Kurgu dosya"],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert cp.returncode == 0, cp.stderr
    cikti = kok / "_oa" / "cikti"
    cikti.mkdir(parents=True, exist_ok=True)
    taslak = cikti / "08-dilekce-taslak-v1.md"
    taslak.write_text("KURGU MAHKEMESİ'NE\n\nNETİCE-İ TALEP: kurgu.\n", encoding="utf-8")
    return taslak


def _makbuz(kok, taslak, udf_yolu=None, udf_yok=True, exit_kodu=0):
    m = {"zaman": datetime.datetime.now().isoformat(timespec="seconds"),
         "taslak_yol": str(taslak), "taslak_sha256": _sha(taslak), "tip": "genel", "taraf": "davaci",
         "kapilar": [], "exit_kodu": exit_kodu, "udf_yolu": udf_yolu, "udf_atlandi_istekle": udf_yok,
         "surum": "0.6.0"}
    (kok / "_oa" / "defter" / "teslim-makbuz.json").write_text(json.dumps(m, ensure_ascii=False), encoding="utf-8")
    return m


# ── 1. Zincir özeti: yanlış yeşil yok ────────────────────────────────────────

def test_zincir_ozeti_makbuz_taslagi_kapsiyorsa_yesil_der(pk, tmp_path):
    taslak = _hat(tmp_path)
    _makbuz(tmp_path, taslak)
    assert "teslim makbuzu: YEŞİL" in pk._zincir_durumu_ozeti(str(tmp_path))


def test_zincir_ozeti_taslak_makbuzdan_sonra_degisince_yesil_demez(pk, tmp_path):
    taslak = _hat(tmp_path)
    _makbuz(tmp_path, taslak)
    taslak.write_text(taslak.read_text(encoding="utf-8") + "\nSonradan eklenen kurgu paragraf.\n", encoding="utf-8")
    ozet = pk._zincir_durumu_ozeti(str(tmp_path))
    assert "teslim makbuzu: YEŞİL" not in ozet, "taslak değişti ama özet hâlâ yeşil diyor"
    assert "teslim makbuzu: GEÇERSİZ" in ozet and "taslak makbuzdan sonra değişti" in ozet


def test_zincir_ozeti_taslak_diskte_yoksa_yesil_demez(pk, tmp_path):
    taslak = _hat(tmp_path)
    _makbuz(tmp_path, taslak)
    taslak.unlink()
    ozet = pk._zincir_durumu_ozeti(str(tmp_path))
    assert "teslim makbuzu: GEÇERSİZ" in ozet and "taslak diskte yok" in ozet


def test_zincir_ozeti_kirmizi_ve_yok_durumlari_degismedi(pk, tmp_path):
    taslak = _hat(tmp_path)
    assert "teslim makbuzu: YOK" in pk._zincir_durumu_ozeti(str(tmp_path))
    _makbuz(tmp_path, taslak, exit_kodu=1)
    assert "teslim makbuzu: KIRMIZI" in pk._zincir_durumu_ozeti(str(tmp_path))


# ── 2. Makbuz bütünlüğü satırı sonraki tura taşınır ──────────────────────────

DENETIM_CIKTISI = """\
TESLİM ENGELİ — boşluklu tur teslim edilemez:
  ✗ adım 10 (KAPANIŞ) / oa-usta: statü YOK (sessiz atlama?)
  ✗ TESLİM MAKBUZU: teslim-makbuz.json'daki taslak SONRADAN DEĞİŞTİRİLMİŞ (sha uyumsuz) — kurgu.md
UYARILAR:
  ⚠ ELDEN (tek özet): 2 parça elden işlendi
  ⚠ CANLI-SENKRON: working memory bayat
  ⚠ SÖZLEŞME-DIŞI DİZİN: kurgu
"""


def test_makbuz_butunlugu_satiri_tasinir_ve_ilk_sirada_durur(pk):
    ozet = pk._son_denetim_ozeti(DENETIM_CIKTISI)
    assert ozet["sayi"] == 4
    assert ozet["uyarilar"][0].startswith("TESLİM MAKBUZU: teslim-makbuz.json'daki taslak SONRADAN DEĞİŞTİRİLMİŞ")
    # 2026-12-14 (avukat talimatı): ilk üç satır sınırı (`SON_DENETIM_ILK`) kaldırıldı — sayılan
    # her uyarı adıyla taşınır (kilit: tests/test_sayi_ve_kapsam_siniri_yok.py).
    assert len(ozet["uyarilar"]) == ozet["sayi"] == 4


def test_olagan_statu_yok_satiri_yine_tasinmaz(pk):
    """Eski sözleşme durur: hattın olağan ilerleyişi her tur tekrar edilmez."""
    ozet = pk._son_denetim_ozeti("  ✗ adım 10 (KAPANIŞ) / oa-usta: statü YOK (sessiz atlama?)\n")
    assert ozet == {"sayi": 0, "uyarilar": []}


# ── 3. Makbuz UDF'siz kesilmişse aynı taslağın UDF'i zincir dışıdır ──────────

def test_udfsiz_makbuzun_taslagina_ait_udf_yasina_bakilmadan_uyarilir(pk, tmp_path):
    """Canlı testteki sıra: UDF zincir dışı üretildi, SONRA `--udf-yok` ile yeşil makbuz."""
    taslak = _hat(tmp_path)
    udf = taslak.with_suffix(".udf")
    _udf(udf)
    _eskit(udf, 120)                                   # makbuzdan ESKİ
    _makbuz(tmp_path, taslak, udf_yolu=None, udf_yok=True)
    uyari = pk._udf_makbuzsuz_uyarisi(str(tmp_path))
    assert uyari and "08-dilekce-taslak-v1.udf" in uyari
    assert "UDF'siz" in uyari and "teslim_paketi.py" in uyari


def test_makbuzun_kendi_udfi_uyarilmaz(pk, tmp_path):
    taslak = _hat(tmp_path)
    udf = taslak.with_suffix(".udf")
    _udf(udf)
    _eskit(udf, 120)
    _makbuz(tmp_path, taslak, udf_yolu=str(udf), udf_yok=False)
    assert pk._udf_makbuzsuz_uyarisi(str(tmp_path)) is None


def test_baska_adli_eski_udf_ve_kokteki_gelen_evrak_uyarilmaz(pk, tmp_path):
    """Ters yön: daraltma yalnız makbuzun KENDİ taslağının UDF'i içindir."""
    taslak = _hat(tmp_path)
    eski_urun = taslak.parent / "07-onceki-teslim.udf"
    gelen = tmp_path / "004_durusma-zapti.udf"
    for y in (eski_urun, gelen):
        _udf(y)
        _eskit(y, 3600)
    _makbuz(tmp_path, taslak, udf_yolu=None, udf_yok=True)
    assert pk._udf_makbuzsuz_uyarisi(str(tmp_path)) is None


# ── 4. Aynı dosya bir kez sayılır ────────────────────────────────────────────

def test_teslim_klasorundeki_muhursuz_udf_bir_kez_sayilir(pk, tmp_path):
    """Windows'ta `40-UYAP` ve `40-uyap` aynı dizindir; canlıda «MÜHÜR-KIRIK ÜRÜN (2)»
    tek dosya içindi."""
    uyap = tmp_path / "40-UYAP"
    uyap.mkdir()
    _udf(uyap / "01_Kurgu_Beyan.udf")
    kirik = pk._muhur_kirik_urun_listesi(str(tmp_path))
    assert len(kirik) == 1, kirik
    assert kirik[0].replace("\\", "/").lower() == "40-uyap/01_kurgu_beyan.udf"
