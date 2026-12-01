# -*- coding: utf-8 -*-
"""MOTOR KÖPRÜSÜ TARAF YÖNÜNÜ DÜŞÜRMEZ.

NEDEN VAR — ölçüm (2026-12-01, ilk canlı test; hukuk davası, müvekkil davacı):
model illiyet grafını önce `grafik_denetim.py … --taraf davaci` ile denetledi (rapor:
«tavsiye yönü: KUR»). Ardından `motor_koprusu.py` aynı damgalı çıktının üstüne yazdı;
köprü motora `--taraf` geçirmediği ve hukuk dosyasında defterde `ceza_dali` olmadığı
için çıktıdaki `taraf` ve `yon` alanları `null` oldu. G9 (taraf → KUR/ÇÜRÜT) bilgisi
sessizce kayboldu; hukuk dosyalarında köprüden tarafı bildirmenin yolu da yoktu.

Sözleşme (bu dosya kilitler):
- `motor_koprusu.py --taraf X` değeri graf motoruna geçirir.
- `--taraf` verilmezse ve defter tarafı söylemiyorsa (ceza dalı yok), önceki damgalı
  çıktıdaki taraf KORUNUR ve bunun korunduğu köprü çıktısında GÖRÜNÜR.
- Açık `--taraf` önceki çıktıyı ezer; defterdeki ceza dalı korunan değerin önündedir.
- Taraf hiç bilinmiyorsa uydurulmaz (`null` kalır).

Sentetik fikstür — gerçek müvekkil verisi yok (anayasa m.7).
"""
import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
KOPRU = SKILLS / "oa-pipeline" / "scripts" / "motor_koprusu.py"
MOTOR = SKILLS / "oa-illiyet" / "scripts" / "grafik_denetim.py"
PIPELINE = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"

GRAF = {
    "dugumler": [{"id": "A", "tip": "olay", "ad": "A (kurgu)"},
                 {"id": "B", "tip": "olay", "ad": "B (kurgu)"}],
    "kenarlar": [{"kaynak": "A", "hedef": "B", "kategori": "illiyet", "tur": "sebep",
                  "illiyet_tipi": "uygun", "guc": "guclu", "dogrulama": "karine",
                  "norm": "çıpa (kurgu)", "dayanak_delil": ["tutanak"]}],
}


def _kok(tmp_path):
    cikti = tmp_path / "_oa" / "cikti"
    cikti.mkdir(parents=True)
    (cikti / "01-illiyet-graf.json").write_text(json.dumps(GRAF, ensure_ascii=False), encoding="utf-8")
    return cikti


def _calistir(komut):
    cp = subprocess.run([sys.executable] + [str(k) for k in komut], capture_output=True, text=True,
                        encoding="utf-8", errors="replace")
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def _denetim(cikti):
    return json.loads((cikti / "01-illiyet-denetim.json").read_text(encoding="utf-8"))


def _kopru(tmp_path, *ek):
    kod, out = _calistir([KOPRU, "--kok", tmp_path, *ek])
    assert "✓ grafik_denetim" in out, out[-1500:]
    return out


def test_kopru_taraf_secenegini_graf_motoruna_gecirir(tmp_path):
    cikti = _kok(tmp_path)
    _kopru(tmp_path, "--taraf", "davali")
    d = _denetim(cikti)
    assert (d["taraf"], d["yon"]) == ("davali", "curut")


def test_kopru_onceki_ciktidaki_tarafi_korur_ve_bunu_gosterir(tmp_path):
    """Canlı testteki sıra: önce elle `--taraf davaci`, sonra köprü."""
    cikti = _kok(tmp_path)
    kod, _ = _calistir([MOTOR, cikti / "01-illiyet-graf.json", "--json", cikti / "01-illiyet-denetim.json",
                        "--taraf", "davaci"])
    assert kod == 0 and _denetim(cikti)["taraf"] == "davaci"
    out = _kopru(tmp_path)
    d = _denetim(cikti)
    assert (d["taraf"], d["yon"]) == ("davaci", "kur"), "köprü taraf yönünü düşürdü"
    assert "önceki denetim çıktısından korundu" in out and "davaci" in out


def test_acik_taraf_onceki_ciktiyi_ezer(tmp_path):
    cikti = _kok(tmp_path)
    _kopru(tmp_path, "--taraf", "davaci")
    _kopru(tmp_path, "--taraf", "davali")
    assert _denetim(cikti)["taraf"] == "davali"


def test_defterdeki_ceza_dali_korunan_degerin_onundedir(tmp_path):
    """Ceza dosyasında tarafı defter söyler; bayat bir önceki çıktı onu ezemez."""
    cikti = _kok(tmp_path)
    kod, out = _calistir([PIPELINE, "--kok", tmp_path, "--baslat", "Kurgu ceza dosyası", "--ceza", "mudafii"])
    assert kod == 0, out
    kod, _ = _calistir([MOTOR, cikti / "01-illiyet-graf.json", "--json", cikti / "01-illiyet-denetim.json",
                        "--taraf", "davaci"])
    assert kod == 0
    out = _kopru(tmp_path)
    d = _denetim(cikti)
    assert (d["taraf"], d["yon"]) == ("sanik", "curut")
    assert "önceki denetim çıktısından korundu" not in out


def test_taraf_bilinmiyorsa_uydurulmaz(tmp_path):
    cikti = _kok(tmp_path)
    out = _kopru(tmp_path)
    d = _denetim(cikti)
    assert d["taraf"] is None and d["yon"] is None
    assert "önceki denetim çıktısından korundu" not in out


def test_kopru_taraf_listesi_motorla_birebir():
    """Köprü motoru içe aktarmaz; iki liste ayrışırsa köprü geçerli bir tarafı reddeder
    ya da korunan değeri sessizce düşürür."""
    import importlib.util

    def _yukle(ad, yol):
        spec = importlib.util.spec_from_file_location(ad, yol)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod

    assert tuple(_yukle("_kopru_taraf", KOPRU).GRAF_TARAFLARI) == tuple(_yukle("_gd_taraf", MOTOR).TARAFLAR)


def test_gecersiz_taraf_reddedilir_ve_cikti_yazilmaz(tmp_path):
    cikti = _kok(tmp_path)
    kod, out = _calistir([KOPRU, "--kok", tmp_path, "--taraf", "hakim"])
    assert kod != 0 and "✓ grafik_denetim" not in out
    assert not (cikti / "01-illiyet-denetim.json").exists()
