# -*- coding: utf-8 -*-
"""Graf denetiminde SESSİZ BOŞLUK kapanışı — tanınmayan kategori, ekranda
kalan şema uyarıları ve boş grafın «motor koştu» sayılması.

NEDEN VAR (2026-12-01, üç ölçüm — hepsi kurgusal veriyle):
1. Üç kenarlı DAİRESEL bir grafta `kategori` alanına «illiyet» yerine
   «nedensellik» yazıldı: motor exit 0 verdi, çevrim listesi boş kaldı, graf
   kapısı açıldı. Dairesel illiyet sert kapıdır (v0.5.16, avukat kararı #1:
   «opsiyonel kapı = ateşlemeyen kapı»); tek kelime farklı yazılınca
   ateşlemiyordu, çünkü kanonik-dışı kategori v0.5.9'da yalnız UYARI idi.
2. O uyarı (`[ŞEMA UYARISI]`) yalnız ekrana basılıyordu; denetim JSON'una
   girmediği için avukatın okuduğu DURUM.md'ye de ulaşmıyordu. Aynı sessizlik
   kanonik-dışı `guc` / `dogrulama` değerleri ve bilinmeyen alan adları için
   de geçerliydi.
3. Hiç düğümü olmayan graf köprüde «✓ grafik_denetim (exit 0)» alıyordu.
   Vakıa ve antitezde «boş şablonun denetimi motor koştu sayılmaz» kuralı
   vardı; grafta yoktu.

YENİ SÖZLEŞME:
* Kenarda kanonik-dışı `kategori` ŞEMA HATASIDIR (exit 3, blok sınıfı
  «sema»). Kategori kenarın illiyet hesabına girip girmeyeceğini belirleyen
  yönlendirme alanıdır; tanınmayan değer kenarı çevrim / yük / zincir
  denetiminin dışına atar. Diğer sözlük uyarıları ADVISORY kalır.
* Advisory uyarılar `--json` çıktısında `sema_uyarilari` listesindedir
  (ekrandaki metinle AYNI dizeler; temiz grafta boş liste) ve DURUM.md
  «şema uyarısı» satırı olarak taşınır.
* Yalnız ilişki kenarlı graf MEŞRUDUR (ortaklık / perde haritası): «0 illiyet
  kenarı» advisory kalır, bloklamaz (yanlış-BLOK yasağı).
* Köprü, düğümü ya da kenarı olmayan grafı motora VERMEZ; damgalı çıktı
  yazılmaz, halüsinasyon kapısı kapalı kalır.
"""
import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
SCRIPT = SKILLS / "oa-illiyet" / "scripts" / "grafik_denetim.py"
PIPELINE = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
KOPRU = SKILLS / "oa-pipeline" / "scripts" / "motor_koprusu.py"

UYARI = "[ŞEMA UYARISI]"


def _kos(tmp_path, graf):
    """grafik_denetim'i alt süreçte koşturur → (exit, stdout, json sonucu)."""
    yol = tmp_path / "graf.json"
    yol.write_text(json.dumps(graf, ensure_ascii=False), encoding="utf-8")
    out = tmp_path / "denetim.json"
    cp = subprocess.run([sys.executable, str(SCRIPT), str(yol), "--json", str(out)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    return cp.returncode, cp.stdout or "", json.loads(out.read_text(encoding="utf-8"))


def _olay(*idler):
    return [{"id": i, "tip": "olay", "ad": f"{i} (kurgu)"} for i in idler]


def _kenar(a, b, kategori="illiyet", **ek):
    k = {"kaynak": a, "hedef": b, "kategori": kategori, "tur": "sebep",
         "illiyet_tipi": "uygun", "guc": "guclu", "dogrulama": "karine",
         "norm": "çıpa (kurgu)"}
    k.update(ek)
    return k


# ── 1. Tanınmayan kategori dairesel illiyeti GİZLEYEMEZ ─────────────────────

def test_kanonik_disi_kategori_sema_hatasidir(tmp_path):
    """Ölçülen vaka: A→B→C→A, kategori «nedensellik». Eskiden exit 0 +
    çevrim listesi boş; artık şema hatası (exit 3) — kenar başına TEK satır."""
    graf = {"dugumler": _olay("A", "B", "C"),
            "kenarlar": [_kenar("A", "B", "nedensellik"), _kenar("B", "C", "nedensellik"),
                         _kenar("C", "A", "nedensellik")]}
    kod, out, r = _kos(tmp_path, graf)
    assert kod == 3
    assert r["cikis_kodu"] == 3 and r["blok_sinifi"] == ["sema"]
    hatalar = [h for h in r["sema_hatalari"] if "kanonik-dışı kategori: 'nedensellik'" in h]
    assert len(hatalar) == 3
    assert all("iliski | illiyet" in h for h in hatalar)
    # aynı kusur hem hata hem uyarı diye iki kez yazılmaz
    assert out.count("kanonik-dışı kategori: 'nedensellik'") == 3
    assert not any("kanonik-dışı kategori" in u for u in r["sema_uyarilari"])


def test_metin_olmayan_kategori_de_sema_hatasidir(tmp_path):
    """`kategori: null` eskiden hiçbir satır üretmiyordu (yalnız metin değerler
    sözlükle karşılaştırılıyordu); alan VAR ama kanonik değil → şema hatası."""
    graf = {"dugumler": _olay("A", "B"), "kenarlar": [_kenar("A", "B", None)]}
    kod, out, r = _kos(tmp_path, graf)
    assert kod == 3 and r["blok_sinifi"] == ["sema"]
    assert any("kanonik-dışı kategori" in h for h in r["sema_hatalari"])


# ── 2. Advisory uyarılar JSON'a girer ───────────────────────────────────────

def test_sema_uyarilari_jsona_yazilir(tmp_path):
    """Bilinmeyen alan adı + kanonik-dışı `guc`: ekrandaki `[ŞEMA UYARISI]`
    satırlarıyla AYNI dizeler `sema_uyarilari` listesindedir; exit 0 (advisory)."""
    graf = {"dugumler": _olay("A", "B"),
            "kenarlar": [_kenar("A", "B", guc="cok guclu", delil=["tutanak"])]}
    kod, out, r = _kos(tmp_path, graf)
    assert kod == 0
    uyarilar = r["sema_uyarilari"]
    assert any("bilinmeyen alan: 'delil'" in u for u in uyarilar)
    assert any("kanonik-dışı guc: 'cok guclu'" in u for u in uyarilar)
    for u in uyarilar:                       # tek kaynak: ekran = JSON
        assert f"{UYARI} {u}" in out


def test_temiz_grafta_sema_uyarilari_bos_listedir(tmp_path):
    """Anahtar HER koşuda vardır (anahtar seti sabit); temiz grafta boş liste."""
    graf = {"dugumler": _olay("A", "B"),
            "kenarlar": [_kenar("A", "B", dayanak_delil=["tutanak"])]}
    kod, out, r = _kos(tmp_path, graf)
    assert kod == 0 and r["sema_uyarilari"] == []
    assert UYARI not in out


def test_yalniz_iliski_grafi_bloklanmaz_boslugu_jsonda_gorunur(tmp_path):
    """İlişki haritası (ortaklık / perde) meşrudur: «0 illiyet kenarı» advisory
    kalır (exit 0) ama artık JSON'da da görünür."""
    graf = {"dugumler": _olay("A", "B"),
            "kenarlar": [_kenar("A", "B", "iliski", dayanak_delil=["sicil kaydı"])]}
    kod, out, r = _kos(tmp_path, graf)
    assert kod == 0 and r["sema_hatalari"] == []
    assert any("0 'illiyet' kategorili kenar" in u for u in r["sema_uyarilari"])


# ── 3. DURUM.md hattı uyarıları taşır ───────────────────────────────────────

@pytest.fixture(scope="module")
def pk():
    spec = importlib.util.spec_from_file_location("_test_pk_graf_sessiz_bosluk", PIPELINE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _denetim_yaz(kok, veri):
    cikti = kok / "_oa" / "cikti"
    cikti.mkdir(parents=True, exist_ok=True)
    (cikti / "01-illiyet-denetim.json").write_text(
        json.dumps(veri, ensure_ascii=False), encoding="utf-8")


def test_graf_bekcisi_sema_uyarilarini_durum_hattina_tasir(pk, tmp_path):
    _denetim_yaz(tmp_path, {"arac": "grafik_denetim",
                            "sema_uyarilari": ["Kenar #0: kanonik-dışı guc: 'cok guclu'"]})
    uyarilar = pk._graf_yapisal_bosluk_uyarisi(str(tmp_path))
    assert len(uyarilar) == 1
    assert "şema uyarısı" in uyarilar[0]
    assert "kanonik-dışı guc: 'cok guclu'" in uyarilar[0]


def test_graf_bekcisi_bicimsiz_uyari_alaninda_cokmez(pk, tmp_path):
    """Liste içinde metin olmayan öğe atlanır, metin olan taşınır; alan liste
    değilse satır üretilmez. Bekçi ASLA fırlatmaz (advisory renderer)."""
    _denetim_yaz(tmp_path, {"arac": "grafik_denetim",
                            "sema_uyarilari": [1, None, "Düğüm 'A': bilinmeyen alan: 'x'"]})
    uyarilar = pk._graf_yapisal_bosluk_uyarisi(str(tmp_path))
    assert len(uyarilar) == 1 and "bilinmeyen alan: 'x'" in uyarilar[0]

    _denetim_yaz(tmp_path, {"arac": "grafik_denetim", "sema_uyarilari": "liste değil"})
    assert pk._graf_yapisal_bosluk_uyarisi(str(tmp_path)) == []


# ── 4. Köprü boş grafı motora vermez ────────────────────────────────────────

@pytest.mark.parametrize("graf, kosmali", [
    ({"dugumler": [], "kenarlar": []}, False),
    ({"dugumler": _olay("A", "B"), "kenarlar": []}, False),
    ({"dugumler": _olay("A", "B"),
      "kenarlar": [_kenar("A", "B", dayanak_delil=["tutanak"])]}, True),
], ids=["dugumsuz", "kenarsiz", "dolu"])
def test_kopru_bos_grafi_motor_kostu_saymaz(tmp_path, graf, kosmali):
    cikti = tmp_path / "_oa" / "cikti"
    cikti.mkdir(parents=True)
    (cikti / "01-illiyet-graf.json").write_text(
        json.dumps(graf, ensure_ascii=False), encoding="utf-8")
    cp = subprocess.run([sys.executable, str(KOPRU), "--kok", str(tmp_path)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = cp.stdout or ""
    damga = cikti / "01-illiyet-denetim.json"
    if kosmali:
        assert "✓ grafik_denetim" in out and damga.is_file()
    else:
        assert "✓ grafik_denetim" not in out
        assert "graf boş" in out
        assert not damga.exists(), "boş graf için damgalı denetim çıktısı yazılmamalı"
