# -*- coding: utf-8 -*-
"""ARAÇLAR ARASI SÖZLEŞME UYUMU — eklenti kendi ürününü ve kendi beyanını yanlış uyarmaz.

NEDEN VAR — ölçüm (2026-12-01, ilk canlı test):
1. `muhur_yaz.py` mühür defterini `_oa/provenance.jsonl`e yazar; `pipeline_kayit.py`
   kök dosya bekçisinin beyaz listesinde bu ad yoktu. Sonuç: «SÖZLEŞME-DIŞI KÖK DOSYA(LAR):
   _oa/provenance.jsonl» uyarısı, sonraki turda modele taşınan iki denetim uyarısından biri oldu
   — eklenti kendi dosyasını "taşı ya da beyaz listeye al" diye şikâyet ediyordu.
2. `kaynak_blogu.py` girdi yolunu VERİLDİĞİ GİBİ yazar; dava kökünden `_oa/cikti/x.json`
   verilince blok `_oa/cikti/x.json@sha8` olur. `tazelik_denetim.py` beyanı `_oa/` altına
   göreli çözer (`<kök>/_oa/_oa/cikti/x.json`) → canlıda yirmi kadar «EKSİK-KAYNAK …
   bulunamadı/kök dışında» satırı; model blokları elle düzeltmek zorunda kaldı. Kurgusal
   kökte uçtan uca yeniden üretildi.

Sözleşme (bu dosya kilitler):
- Betiklerin `_oa/` köküne yazdığı HER dosya adı kök dosya beyaz listesindedir (yapısal kilit);
  yabancı kök dosyası yine uyarılır (ters yön).
- Üretici, `_oa/` altındaki girdiyi hangi biçimde alırsa alsın (`_oa`-göreli, kök-göreli,
  mutlak) bloğa `_oa`-göreli yazar; `_oa` dışındaki girdi eskisi gibi verildiği gibi kalır.
- Denetçi, sahada yazılmış eski kök-göreli beyanı (`_oa/…`) da çözer; kök dışına çıkan yol
  yine EKSİK sayılır (yol-kaçış koruması gevşemez).

Sentetik fikstür — gerçek müvekkil verisi yok (anayasa m.7).
"""
import hashlib
import importlib.util
import pathlib
import re
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
PIPELINE = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
KAYNAK_BLOGU = SKILLS / "oa-kontrol" / "scripts" / "kaynak_blogu.py"
TAZELIK = SKILLS / "oa-kontrol" / "scripts" / "tazelik_denetim.py"


def _yukle(ad, yol):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def pk():
    return _yukle("_pk_arac_sozlesme", PIPELINE)


@pytest.fixture(scope="module")
def tz():
    return _yukle("_tz_arac_sozlesme", TAZELIK)


def _sha8(yol):
    return hashlib.sha256(pathlib.Path(yol).read_bytes()).hexdigest()[:8]


# ── 1. Kök dosya bekçisi ─────────────────────────────────────────────────────

def test_muhur_defteri_sozlesme_disi_kok_dosyasi_sayilmaz(pk, tmp_path):
    oa = tmp_path / "_oa"
    oa.mkdir()
    (oa / "provenance.jsonl").write_text('{"kurgu": 1}\n', encoding="utf-8")
    assert pk._sozlesme_disi_kok_dosyalari(str(tmp_path)) == []


def test_yabanci_kok_dosyasi_yine_uyarilir(pk, tmp_path):
    """Ters yön: beyaz liste genişledi diye bekçi körleşmez."""
    oa = tmp_path / "_oa"
    oa.mkdir()
    (oa / "provenance.jsonl").write_text("{}\n", encoding="utf-8")
    (oa / "elden-not.txt").write_text("kurgu", encoding="utf-8")
    (oa / "provenance.jsonl.bak").write_text("kurgu", encoding="utf-8")
    assert pk._sozlesme_disi_kok_dosyalari(str(tmp_path)) == ["elden-not.txt", "provenance.jsonl.bak"]


def test_betiklerin_oa_kokune_yazdigi_her_dosya_beyaz_listede(pk):
    """Yapısal kilit: bir betik `os.path.join(kok, "_oa", "<dosya>")` ile kök dosyası
    kuruyorsa o ad beyaz listede olmalıdır — aksi hâlde eklenti kendi dosyasını uyarır."""
    desen = re.compile(r'"_oa",\s*"([^"/\\]+\.[A-Za-z0-9]+)"\s*\)')
    bulunan = {}
    for betik in sorted(SKILLS.glob("*/scripts/*.py")):
        for ad in desen.findall(betik.read_text(encoding="utf-8")):
            bulunan.setdefault(ad, betik.name)
    assert "provenance.jsonl" in bulunan, "tarama deseni mühür defterini görmüyor — desen bayatladı"
    eksik = {ad: betik for ad, betik in bulunan.items() if ad not in pk.KOK_DOSYA_BEYAZ_LISTE}
    assert eksik == {}, f"beyaz listede olmayan kök dosyası: {eksik}"


# ── 2. Kaynak bloğu üreticisi ↔ tazelik denetçisi ────────────────────────────

def _kok_kur(tmp_path):
    kok = tmp_path / "Kurgu Dosya 2099-1"          # boşluklu kök: saha klasörleri böyledir
    cikti = kok / "_oa" / "cikti"
    cikti.mkdir(parents=True)
    girdi = cikti / "01-illiyet-graf.json"
    girdi.write_text('{"dugumler": [], "kenarlar": []}', encoding="utf-8")
    return kok, girdi


def _blok(args, cwd):
    cp = subprocess.run([sys.executable, str(KAYNAK_BLOGU)] + args, capture_output=True, text=True,
                        encoding="utf-8", errors="replace", cwd=str(cwd))
    assert cp.returncode == 0, cp.stderr
    return cp.stdout.strip(), cp.stderr


def _urun_yaz(kok, blok):
    urun = kok / "_oa" / "cikti" / "07-kurgu-urun.md"
    urun.write_text(blok + "\n\nKurgu ürün gövdesi.\n", encoding="utf-8")
    return urun


@pytest.mark.parametrize("bicim", ["oa-goreli", "kok-goreli", "mutlak", "yerel-ayrac"])
def test_uretici_oa_altindaki_girdiyi_oa_goreli_yazar(tmp_path, bicim):
    kok, girdi = _kok_kur(tmp_path)
    arg, cwd = {
        "oa-goreli": ("cikti/01-illiyet-graf.json", kok / "_oa"),
        "kok-goreli": ("_oa/cikti/01-illiyet-graf.json", kok),
        "mutlak": (str(girdi), tmp_path),
        "yerel-ayrac": (str(pathlib.Path("_oa") / "cikti" / "01-illiyet-graf.json"), kok),
    }[bicim]
    satir, hata = _blok(["--girdiler", arg], cwd)
    assert f"kaynaklar: cikti/01-illiyet-graf.json@{_sha8(girdi)}" in satir, satir
    assert "_oa/" not in satir and "boşluk" not in hata


@pytest.mark.parametrize("bicim", ["kok-goreli", "mutlak"])
def test_kokten_uretilen_blok_tazelik_denetiminde_cozulur(tz, tmp_path, bicim):
    """Uçtan uca: canlıda «bulunamadı/kök dışında» üreten yol artık temiz çözülür,
    kaynak değişince de BAYAT yakalanır (çözülen dosya gerçekten o dosyadır)."""
    kok, girdi = _kok_kur(tmp_path)
    arg, cwd = {"kok-goreli": ("_oa/cikti/01-illiyet-graf.json", kok), "mutlak": (str(girdi), tmp_path)}[bicim]
    satir, _ = _blok(["--girdiler", arg, "--besledigi", "09-teslim"], cwd)
    urun = _urun_yaz(kok, satir)
    assert tz.urun_denetle(str(kok), str(urun)) == ([], [])
    girdi.write_text('{"dugumler": [{"id": "A"}], "kenarlar": []}', encoding="utf-8")
    bayatlar, eksikler = tz.urun_denetle(str(kok), str(urun))
    assert eksikler == [] and [b[0] for b in bayatlar] == ["cikti/01-illiyet-graf.json"]


def test_oa_disi_girdi_verildigi_gibi_kalir(tmp_path):
    """`_oa` altında olmayan girdide davranış değişmedi (mevcut sözleşme)."""
    (tmp_path / "a.md").write_text("kurgu", encoding="utf-8")
    satir, _ = _blok(["--girdiler", "a.md"], tmp_path)
    assert f"kaynaklar: a.md@{_sha8(tmp_path / 'a.md')}" in satir


def test_denetci_sahadaki_eski_kok_goreli_beyani_cozer(tz, tmp_path):
    """Onarımdan önce yazılmış bloklar dava klasörlerinde duruyor: `_oa/cikti/…@sha8`
    beyanı da aynı dosyaya çözülür; bayatlık yine yakalanır."""
    kok, girdi = _kok_kur(tmp_path)
    urun = _urun_yaz(kok, f"<!-- kaynaklar: _oa/cikti/01-illiyet-graf.json@{_sha8(girdi)} | besledigi: 09-teslim -->")
    assert tz.urun_denetle(str(kok), str(urun)) == ([], [])
    girdi.write_text('{"degisti": true}', encoding="utf-8")
    bayatlar, eksikler = tz.urun_denetle(str(kok), str(urun))
    assert eksikler == [] and len(bayatlar) == 1


@pytest.mark.parametrize("yol", ["_oa/../gizli.md", "../gizli.md", "_oa/../../gizli.md", "_oa/cikti/../../gizli.md"])
def test_kok_disina_cikan_beyan_yine_eksik(tz, tmp_path, yol):
    """Ters yön: `_oa/` önekini kabul etmek yol-kaçış korumasını gevşetmez."""
    kok, _ = _kok_kur(tmp_path)
    (kok / "gizli.md").write_text("kök içinde ama _oa dışında", encoding="utf-8")
    (tmp_path / "gizli.md").write_text("kök dışında", encoding="utf-8")
    urun = _urun_yaz(kok, f"<!-- kaynaklar: {yol}@00000000 -->")
    assert tz.urun_denetle(str(kok), str(urun)) == ([], [yol])
