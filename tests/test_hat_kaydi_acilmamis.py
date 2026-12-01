# -*- coding: utf-8 -*-
"""OLAY DEFTERİ AÇILMADAN ÇALIŞMA GÖRÜNÜR OLUR.

NEDEN VAR — ölçüm (2026-12-01, ilk canlı test):
model `oa_hafiza.py init` ve `tam_tur.py --baslat` koştu ama `pipeline_kayit.py --baslat`
çağırmadı. `oa_hafiza init` dizin sözleşmesi gereği `_oa/defter`i yaratır; kullanıcı-turu
kancası o DİZİNİN varlığını "hat açık" sayıp susuyordu. Sonuç: vakıa matrisi, illiyet grafı,
kıyas, antitez ve dilekçe taslağı olay defteri olmadan yazıldı; adım kapıları, graf kapısı,
halüsinasyon kapısı ve DURUM.md devrede değildi. Kurgusal kökte yeniden üretildi: yazım
sonrası kanca «defter bulunamadı» diyor ama o kanal modele ulaşmıyor, tur sonu kancası
sessiz, sonraki tura taşınan uyarı sayısı 0.

Sözleşme (bu dosya kilitler):
- `_oa/defter` dizini var ama hat kaydı açılmamışsa kullanıcı-turu kancası bunu SÖYLER;
  `_oa/cikti`de çalışma evrakı varsa sayısı ve adlarıyla söyler.
- Hat kaydı açıkken (durum görünümü var, ya da olay defteri `baslat` ile başlıyor) uyarı YOKTUR
  — durum görünümü silinmiş olsa bile: `--baslat` önermek mevcut defteri sıfırlatırdı.
- Yalnız kanca satırı taşıyan defter "açık" sayılmaz.
- `_oa/defter` hiç yokken eski devir metni aynen akar.

Sentetik fikstür — gerçek müvekkil verisi yok (anayasa m.7).
"""
import importlib.util
import json
import pathlib
import subprocess
import sys
import time
import zipfile

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
PIPELINE = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
HAFIZA = SKILLS / "oa-pipeline" / "scripts" / "oa_hafiza.py"
BASLIK = "OLAY DEFTERİ AÇILMAMIŞ"


def _kos(betik, *args, cwd=None):
    return subprocess.run([sys.executable, str(betik), *map(str, args)], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", cwd=str(cwd) if cwd else None,
                          stdin=subprocess.DEVNULL)


@pytest.fixture(scope="module")
def pk():
    spec = importlib.util.spec_from_file_location("_pk_hat_kaydi", PIPELINE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _dava_klasoru(kok):
    """Kökte iki UYAP evrakı: kanca burayı dava klasörü sayar."""
    for ad in ("Kurgu dava dilekçesi.udf", "Kurgu duruşma zaptı.udf"):
        with zipfile.ZipFile(kok / ad, "w") as zf:
            zf.writestr("content.xml", "<template/>")


def _init(kok):
    """Canlı oturumun yaptığı: yalnız yerel hafıza kökü kurulur (dizin sözleşmesi)."""
    cp = _kos(HAFIZA, "init", "--dosya", "Kurgu dosya", cwd=kok)
    assert cp.returncode == 0, cp.stderr
    assert (kok / "_oa" / "defter").is_dir()
    assert not (kok / "_oa" / "defter" / "pipeline-olaylar.jsonl").exists()


def _prompt_baglami(kok):
    time.sleep(1.2)                                           # aynı saniye kısa devresi
    cp = _kos(PIPELINE, "--hook-prompt", "--kok", kok, cwd=kok)
    assert cp.returncode == 0, cp.stderr
    if not cp.stdout.strip():
        return ""
    return json.loads(cp.stdout)["hookSpecificOutput"]["additionalContext"]


def test_init_sonrasi_hat_kaydi_acilmadigi_modele_soylenir(tmp_path):
    _dava_klasoru(tmp_path)
    _init(tmp_path)
    baglam = _prompt_baglami(tmp_path)
    assert BASLIK in baglam, "defter dizini var diye kanca hattı açık saydı"
    assert "pipeline_kayit.py" in baglam and "--baslat" in baglam


def test_calisma_evraki_varken_sayisi_ve_adlariyla_soylenir(tmp_path):
    """Canlı testteki hâl: `_oa/cikti` dolu, olay defteri yok."""
    _dava_klasoru(tmp_path)
    _init(tmp_path)
    cikti = tmp_path / "_oa" / "cikti"
    for ad in ("01-illiyet-graf.json", "04-vakia.json", "08-dilekce-taslak-v1.md"):
        (cikti / ad).write_text("kurgu", encoding="utf-8")
    baglam = _prompt_baglami(tmp_path)
    assert BASLIK in baglam
    assert "3 çalışma evrakı" in baglam and "08-dilekce-taslak-v1.md" in baglam
    assert "DEVREDE DEĞİL" in baglam


def test_baslat_sonrasi_uyari_susar(tmp_path):
    _dava_klasoru(tmp_path)
    _init(tmp_path)
    assert BASLIK in _prompt_baglami(tmp_path)
    assert _kos(PIPELINE, "--kok", tmp_path, "--baslat", "Kurgu dosya").returncode == 0
    assert BASLIK not in _prompt_baglami(tmp_path)


def test_defter_dizini_yokken_eski_devir_metni_aynen_akar(tmp_path):
    _dava_klasoru(tmp_path)
    baglam = _prompt_baglami(tmp_path)
    assert "DEVİR YÜKÜMLÜLÜĞÜ" in baglam and BASLIK not in baglam


def test_durum_gorunumu_silinmis_ama_defter_baslat_ile_basliyorsa_uyari_yok(tmp_path, pk):
    """Ters yön: türetilmiş görünüm kaybolmuş olabilir; `--baslat` önermek mevcut olay
    defterini SIFIRLATIR. Defter `baslat` ile başlıyorsa hat kaydı açıktır."""
    _dava_klasoru(tmp_path)
    assert _kos(PIPELINE, "--kok", tmp_path, "--baslat", "Kurgu dosya").returncode == 0
    (tmp_path / "_oa" / "defter" / "pipeline-durum.json").unlink()
    assert pk._hat_kaydi_acik_mi(str(tmp_path)) is True
    assert BASLIK not in _prompt_baglami(tmp_path)


def test_yalniz_kanca_satiri_tasiyan_defter_acik_sayilmaz(tmp_path, pk):
    """Kancalar `--baslat` olmadan da deftere `tip: hook` satırı düşebilir; bu hat açmaz."""
    _dava_klasoru(tmp_path)
    defter = tmp_path / "_oa" / "defter"
    defter.mkdir(parents=True)
    assert pk._hat_kaydi_acik_mi(str(tmp_path)) is False            # dizin var, kayıt yok
    (defter / "pipeline-olaylar.jsonl").write_text(
        json.dumps({"zaman": "2099-01-01T10:00:00", "tip": "hook", "olay": "postwrite",
                    "not": "kurgu"}, ensure_ascii=False) + "\n", encoding="utf-8")
    assert pk._hat_kaydi_acik_mi(str(tmp_path)) is False
    assert BASLIK in _prompt_baglami(tmp_path)


def test_hat_kaydi_acik_mi_hic_firlatmaz(tmp_path, pk):
    assert pk._hat_kaydi_acik_mi(str(tmp_path / "yok")) is False
    assert pk._hat_kaydi_acik_mi("") is False
