# -*- coding: utf-8 -*-
"""Sayım mutabakatı ve alım-önce kapısı DOSYA KİMLİĞİYLE çalışır (2026-11-25 kurgusal sınama).

NEDEN VAR: mutabakat bir sayı eşitsizliğiydi (`alım kaydı >= dosya − arşiv`). Arşiv içi evrak
sayıyı şişirdiği için alımdan SONRA klasöre giren beş evrak görülmüyor ("TUTUYOR"), buna karşılık
klasördeki tek bir `desktop.ini` "EKSİK EVRAK VAR" alarmı veriyordu. Alım-önce kapısı ise yalnız
künye dosyasının VARLIĞINA bakıyordu: künyede olmayan evrakla hat adım adım ilerliyordu.
Sayım artık adla yapılır: diskteki her evrak künyede, künyedeki her kaynak diskte olmalıdır.

Bu dosyadaki evrakın tamamı kurgusaldır.
"""
import importlib.util
import pathlib
import subprocess
import sys
import zipfile

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
INGEST = SKILLS / "oa-ingest" / "scripts" / "oa_ingest.py"
MANIFEST = SKILLS / "oa-pipeline" / "scripts" / "manifest_olustur.py"
PIPELINE = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
KANIT = "alım soruları soruldu, yanıtlar _oa/cikti/01-alim.md dosyasına yazıldı"


def _kos(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def _alim(kok):
    cp = _kos(INGEST, kok, "--ocr", "kapali", "--isci", "1")
    assert cp.returncode == 0, cp.stderr
    return cp


def _mutabakat(kok):
    return _kos(MANIFEST, kok, "--mutabakat", pathlib.Path(kok) / "_oa" / "metin" / "00-kunye.json")


def _klasor(kok):
    for i in (1, 2, 3):
        (kok / f"00{i}_evrak.txt").write_text(f"kurgusal evrak {i}", encoding="utf-8")
    with zipfile.ZipFile(kok / "004_paket.zip", "w") as zf:
        for i in range(10):
            zf.writestr(f"ic-{i:02d}.txt", f"arsiv ici {i}")


def _modul(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ───────────────────────── sayım mutabakatı ─────────────────────────

def test_degismeyen_klasorde_mutabakat_tutar(tmp_path):
    _klasor(tmp_path)
    _alim(tmp_path)
    mut = _mutabakat(tmp_path)
    assert mut.returncode == 0 and "TUTUYOR" in mut.stdout, mut.stdout


def test_alimdan_sonra_gelen_evrak_mutabakati_BOZAR(tmp_path):
    """Arşiv içi on kayıt sayıyı şişirir; sayı eşitsizliği iki yeni evrakı göremez."""
    _klasor(tmp_path)
    _alim(tmp_path)
    (tmp_path / "005_sonradan-gelen.txt").write_text("yeni evrak", encoding="utf-8")
    (tmp_path / "006_sonradan-gelen.txt").write_text("yeni evrak iki", encoding="utf-8")
    mut = _mutabakat(tmp_path)
    assert mut.returncode == 3, mut.stdout
    assert "TUTMUYOR" in mut.stdout
    assert "005_sonradan-gelen.txt" in mut.stdout and "006_sonradan-gelen.txt" in mut.stdout, \
        "eksik evrak ADIYLA yazılmalı"


def test_silinen_kaynak_mutabakati_BOZAR(tmp_path):
    _klasor(tmp_path)
    _alim(tmp_path)
    (tmp_path / "002_evrak.txt").unlink()
    mut = _mutabakat(tmp_path)
    assert mut.returncode == 3 and "002_evrak.txt" in mut.stdout, mut.stdout


def test_windows_artigi_yanlis_alarm_VERMEZ(tmp_path):
    (tmp_path / "001_not.txt").write_text("kurgusal not", encoding="utf-8")
    (tmp_path / "002_not.txt").write_text("kurgusal not iki", encoding="utf-8")
    (tmp_path / "desktop.ini").write_bytes(b"[.ShellClassInfo]\r\n")
    (tmp_path / "Thumbs.db").write_bytes(b"\xd0\xcf\x11\xe0")
    _alim(tmp_path)
    mut = _mutabakat(tmp_path)
    assert mut.returncode == 0 and "TUTUYOR" in mut.stdout, mut.stdout
    assert "desktop.ini" in mut.stdout and "Thumbs.db" in mut.stdout, \
        "sayım dışı bırakılan sistem dosyası sessizce atlanmaz, adıyla yazılır"
    assert "Toplam dosya: 2" in mut.stdout


def test_biçimsiz_kunyeyle_mutabakat_TUTMAZ(tmp_path):
    (tmp_path / "001_not.txt").write_text("kurgusal not", encoding="utf-8")
    kunye = tmp_path / "_oa" / "metin" / "00-kunye.json"
    kunye.parent.mkdir(parents=True)
    kunye.write_text('{"toplam_evrak": 99}', encoding="utf-8")       # kayıt listesi yok
    mut = _mutabakat(tmp_path)
    assert mut.returncode == 3, "kayıt listesi taşımayan künyeyle sayım doğrulanamaz"


# ───────────────────────── iki motorun tabloları ─────────────────────────

def test_atlama_listeleri_alim_motoruyla_AYNI():
    man, ing = _modul(MANIFEST, "_man_test"), _modul(INGEST, "_ing_test")
    assert man.ATLA_DIZIN == ing.ATLA_DIZIN
    assert man.ATLA_DOSYA == ing.ATLA_DOSYA


def test_okunan_tur_tablosu_alim_motoruyla_AYNI():
    """Sayım motoru bir türe "okunur" diyorsa alım motoru onu okuyabilmeli; tersi de."""
    man, ing = _modul(MANIFEST, "_man_test2"), _modul(INGEST, "_ing_test2")
    alim_okur = ing.PDF | ing.UDF | ing.ARSIV | ing.DOCX | ing.GORUNTU | ing.DUZ | ing.TABLO
    assert man.OKUNAN == alim_okur


@pytest.mark.parametrize("uzanti", [".doc", ".odt", ".heic"])
def test_okunamayan_bilinen_tur_OKUNUR_diye_siniflanmaz(uzanti):
    man = _modul(MANIFEST, "_man_test3")
    sinif = man.sinifla(uzanti)
    assert "OKUYAMIYOR" in sinif, f"{uzanti}: alım motoru okuyamıyor; sayım tablosu bunu söylemeli"
    assert "OCR" not in sinif, "OCR sayacını şişirmemeli"


def test_makrolu_excel_BILINMEYEN_diye_siniflanmaz():
    man = _modul(MANIFEST, "_man_test4")
    assert "BİLİNMEYEN" not in man.sinifla(".xlsm")


# ───────────────────────── alım-önce kapısı ─────────────────────────

def _hat(kok):
    cp = _kos(PIPELINE, "--kok", kok, "--baslat", "kurgusal-sayim")
    assert cp.returncode == 0, cp.stderr


def _isle(kok, *ek):
    return _kos(PIPELINE, "--kok", kok, "--isle", "--adim", "1", "--parca", "oa-interview",
                "--durum", "UYGULANDI", "--kanit", KANIT, *ek)


def test_taze_kunyeyle_adim_ilerler(tmp_path):
    _klasor(tmp_path)
    _alim(tmp_path)
    _hat(tmp_path)
    cp = _isle(tmp_path)
    assert cp.returncode == 0, cp.stdout + cp.stderr


def test_bayat_kunyeyle_adim_ILERLEYEMEZ(tmp_path):
    _klasor(tmp_path)
    _alim(tmp_path)
    _hat(tmp_path)
    (tmp_path / "007_sonradan-gelen.txt").write_text("alimdan sonra gelen evrak", encoding="utf-8")
    cp = _isle(tmp_path)
    cikti = cp.stdout + cp.stderr
    assert cp.returncode != 0, "künyede olmayan evrak varken adım UYGULANDI yazılamaz"
    assert "KÜNYE BAYAT" in cikti and "007_sonradan-gelen.txt" in cikti, cikti
    _alim(tmp_path)                                   # çare: alımı yeniden koşmak
    assert _isle(tmp_path).returncode == 0


def test_bayat_kunye_kapisi_bilincli_serhle_gecilir(tmp_path):
    _klasor(tmp_path)
    _alim(tmp_path)
    _hat(tmp_path)
    (tmp_path / "008_sonradan-gelen.txt").write_text("alimdan sonra gelen evrak", encoding="utf-8")
    cp = _isle(tmp_path, "--serh", "yeni evrak bu adımın konusu değil; avukat alımı sonra koşturacak",
               "--serh-kapi", "ingest-once")
    assert cp.returncode == 0, cp.stdout + cp.stderr


# ───────────────────────── kapının yanlış alarm disiplini ─────────────────────────

def test_kapi_calisma_dosyasini_okunmamis_evrak_SAYMAZ(tmp_path):
    """Kökteki `.json` gibi bir çalışma dosyası gelen evrak değildir: kapı hattı kilitlemez.
    Sayım motorunun AÇIK mutabakatı ise her dosyayı adıyla gösterir (sessiz atlama yok)."""
    _klasor(tmp_path)
    _alim(tmp_path)
    _hat(tmp_path)
    (tmp_path / "batch.json").write_text("[]", encoding="utf-8")
    cp = _isle(tmp_path)
    assert cp.returncode == 0, cp.stdout + cp.stderr
    mut = _mutabakat(tmp_path)
    assert mut.returncode == 3 and "batch.json" in mut.stdout


def test_muhurlu_urun_ailesi_okunmamis_evrak_SAYILMAZ(tmp_path):
    """Sistemin kendi ürünü (mühür dosyası, gösterdiği ürün, ürünün girdisi) kökte dursa da
    gelen evrak değildir. (İlk kırmızı koşu: tests/test_teslim_makbuz.py — kökteki mühürlü ürün
    kapıyı kilitlemişti.)"""
    import json
    _klasor(tmp_path)
    _alim(tmp_path)
    _hat(tmp_path)
    (tmp_path / "taslak.md").write_text("# kurgusal taslak", encoding="utf-8")
    (tmp_path / "urun.udf").write_bytes(b"PK kurgusal urun")
    (tmp_path / "urun.udf.prov.json").write_text(json.dumps(
        {"artifact_file": "urun.udf", "used": [{"file": "taslak.md", "sha256": "0" * 64}]}),
        encoding="utf-8")
    assert _mutabakat(tmp_path).returncode == 0
    assert _isle(tmp_path).returncode == 0


def test_muhursuz_kok_udf_kapida_GORUNUR(tmp_path):
    """Mühürsüz bir kök UDF'i gelen evrak OLABİLİR: ya alıma girer ya mühürlenir; sessiz geçilmez."""
    _klasor(tmp_path)
    _alim(tmp_path)
    _hat(tmp_path)
    (tmp_path / "elden-gelen.udf").write_bytes(b"PK kurgusal")
    cp = _isle(tmp_path)
    assert cp.returncode != 0 and "elden-gelen.udf" in (cp.stdout + cp.stderr)
