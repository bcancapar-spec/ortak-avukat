# -*- coding: utf-8 -*-
"""SÜRE DEFTERİ VERİ KAYBI KİLİDİ — okunamayan `_oa/sureler.json` ÜZERİNE YAZILMAZ.

NEDEN VAR: anayasa m.2 — süre, dosyadaki telafisi olmayan tek hatadır; süre nöbetinin
tek defteri `_oa/sureler.json`dur. Dört yazıcı (hesapla_sure.py: takvim + aşama kolu;
oa_hafiza.py sure-flag: takvim + aşama kolu) defteri okurken HER hatada boş deftere
düşüyor ve ardından dosyayı baştan yazıyordu. Sonuç (kurgusal veriyle ölçüldü,
2026-11-24): yarım yazılmış, BOM'lu (Not Defteri ile kaydedilmiş) ya da düz liste
biçimli bir defterdeki mevcut son günler, bir sonraki süre hesabında SESSİZCE
siliniyor, araç «SÜRE FLAG'İ OTOMATİK İŞLENDİ» diyordu. Avukat kaçan süreyi nöbetçide
göremezdi, çünkü kayıt artık yoktu.

Sözleşme:
  (1) Dosya YOKSA yeni defter açılır (davranış aynı).
  (2) Dosya VAR ama okunamıyor ya da şeması tanınmıyorsa defterE DOKUNULMAZ; yazıcı
      bunu görünür biçimde söyler (oa_hafiza exit≠0; hesapla_sure hesabı düşürmez ama
      «SÜRE DEFTERİ OKUNAMADI … YAZILMADI» basar).
  (3) BOM'lu ya da düz liste biçimli GEÇERLİ defter kayıpsız okunur (nöbetçi bu
      biçimleri zaten kabul ediyor); eski kayıt yeni kayıtla birlikte yaşar.
  (4) Yazım atomiktir (geçici dosya + os.replace): yazım yarıda kesilirse eski defter
      aynen kalır, geçici dosya artığı bırakılmaz. Nöbetçinin `--iptal` yazıcısı dahil.
  (5) Nöbetçi BOM'lu defteri okur (BOM yüzünden nöbet körleşmez).

Fikstürler kurgusaldır (2099 yılı); müvekkil verisi yoktur.
"""
import glob
import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
HESAP = SKILLS / "oa-sure" / "scripts" / "hesapla_sure.py"
HAFIZA = SKILLS / "oa-pipeline" / "scripts" / "oa_hafiza.py"
NOBETCI = SKILLS / "oa-sure" / "scripts" / "sure_nobetci.py"

ESKI = {"son_gun": "2099-01-15", "tarih": "2099-01-15",
        "aciklama": "kurgusal eski son gün", "kural": None,
        "kayit": "2098-12-01T10:00:00"}
ESKI_JSON = json.dumps({"flagler": [ESKI]}, ensure_ascii=False, indent=2)


def _yukle(ad, yol):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def hesap():
    return _yukle("_sdvk_hesapla_sure", HESAP)


@pytest.fixture(scope="module")
def hafiza():
    return _yukle("_sdvk_oa_hafiza", HAFIZA)


@pytest.fixture(scope="module")
def nobetci():
    return _yukle("_sdvk_sure_nobetci", NOBETCI)


def _run(script, args, cwd):
    cp = subprocess.run([sys.executable, "-X", "utf8", str(script)] + [str(a) for a in args],
                        capture_output=True, text=True, encoding="utf-8",
                        errors="replace", cwd=str(cwd))
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def _kok(tmp_path):
    """oa_hafiza'nın kendi `init`i ile kurulmuş dava kökü (elle taklit değil)."""
    kod, out = _run(HAFIZA, ["init", "--dosya", "Kurgusal Dosya", "--kok", tmp_path], tmp_path)
    assert kod == 0, out
    return tmp_path


def _defter(kok):
    return kok / "_oa" / "sureler.json"


def _asama_kurali():
    return next(iter(_yukle("_sdvk_hs_kural", HESAP).ASAMA_KURALLAR))


# ── dört yazıcı: (ad, çağrı) ────────────────────────────────────────────────
def _y_hesap_takvim(kok):
    return _run(HESAP, ["--teblig", "2099-03-02", "--sure", "2", "--birim", "hafta",
                        "--kok", kok], kok)


def _y_hesap_asama(kok):
    return _run(HESAP, ["--kural", _asama_kurali(), "--kok", kok], kok)


def _y_hafiza_takvim(kok):
    return _run(HAFIZA, ["sure-flag", "--tarih", "2099-03-16", "--aciklama",
                         "kurgusal yeni son gün", "--kural", "kurgusal kural",
                         "--kok", kok], kok)


def _y_hafiza_asama(kok):
    return _run(HAFIZA, ["sure-flag", "--asama", "kurgusal aşama", "--pipeline-adimi", "8",
                         "--aciklama", "kurgusal işlem", "--kural", "kurgusal aşama kuralı",
                         "--kok", kok], kok)


YAZICILAR = [("hesapla_sure-takvim", _y_hesap_takvim), ("hesapla_sure-asama", _y_hesap_asama),
             ("oa_hafiza-takvim", _y_hafiza_takvim), ("oa_hafiza-asama", _y_hafiza_asama)]
YAZICI_ID = [a for a, _ in YAZICILAR]

# ── okunamayan / tanınmayan defter içerikleri (bayt olarak) ─────────────────
BOZUKLAR = {
    "yarim-yazilmis": ESKI_JSON[: len(ESKI_JSON) // 2].encode("utf-8"),
    "bos-dosya": b"",
    "json-degil": "bu bir defter değil — kurgusal son gün 15.01.2099".encode("utf-8"),
    "flagler-liste-degil": json.dumps({"flagler": "bozuk", "eski": [ESKI]},
                                      ensure_ascii=False).encode("utf-8"),
    "es-anahtarli-sarmalayici": json.dumps({"sureler": [ESKI]},
                                           ensure_ascii=False).encode("utf-8"),
    "ust-duzey-sayi": b"42",
    "utf8-degil": "{\"flagler\": [{\"aciklama\": \"kurgusal son gün\"}]}".encode("cp1254"),
}


@pytest.mark.parametrize("yazici", [y for _, y in YAZICILAR], ids=YAZICI_ID)
@pytest.mark.parametrize("bozuk", sorted(BOZUKLAR))
def test_okunamayan_defterin_UZERINE_YAZILMAZ(tmp_path, yazici, bozuk):
    kok = _kok(tmp_path)
    _defter(kok).write_bytes(BOZUKLAR[bozuk])
    kod, out = yazici(kok)
    assert _defter(kok).read_bytes() == BOZUKLAR[bozuk], (
        "Okunamayan süre defteri değiştirildi (eski son günler silinir):\n" + out)
    assert "SÜRE DEFTERİ OKUNAMADI" in out and "YAZILMADI" in out, out
    assert "OTOMATİK İŞLENDİ" not in out and "flag'i işlendi" not in out, out


@pytest.mark.parametrize("yazici", [_y_hafiza_takvim, _y_hafiza_asama],
                         ids=["oa_hafiza-takvim", "oa_hafiza-asama"])
def test_kanonik_yazici_okunamayan_defterde_SIFIR_DISI_cikar(tmp_path, yazici):
    kok = _kok(tmp_path)
    _defter(kok).write_bytes(BOZUKLAR["yarim-yazilmis"])
    kod, out = yazici(kok)
    assert kod != 0, out


def test_hesap_okunamayan_defterde_DUSMEZ_ama_son_gunu_yine_basar(tmp_path):
    """«Yazım BLOKLAMAZ: defter hatası hesabı düşürmez» ilkesi korunur — avukat son günü
    yine görür; yalnız deftere işlenmediği gizlenmez."""
    kok = _kok(tmp_path)
    _defter(kok).write_bytes(BOZUKLAR["yarim-yazilmis"])
    kod, out = _y_hesap_takvim(kok)
    assert kod == 0, out
    assert "HESAPLANAN SON GÜN" in out and "2099" in out, out


# ── kayıpsız okunması gereken GEÇERLİ biçimler ──────────────────────────────
GECERLILER = {
    "bom-lu": b"\xef\xbb\xbf" + ESKI_JSON.encode("utf-8"),
    "duz-liste": json.dumps([ESKI], ensure_ascii=False).encode("utf-8"),
    "kanonik": ESKI_JSON.encode("utf-8"),
}


@pytest.mark.parametrize("yazici", [y for _, y in YAZICILAR], ids=YAZICI_ID)
@pytest.mark.parametrize("bicim", sorted(GECERLILER))
def test_gecerli_defterde_ESKI_KAYIT_yeniyle_birlikte_yasar(tmp_path, yazici, bicim):
    kok = _kok(tmp_path)
    _defter(kok).write_bytes(GECERLILER[bicim])
    kod, out = yazici(kok)
    assert kod == 0, out
    d = json.loads(_defter(kok).read_text(encoding="utf-8"))   # BOM'suz, kanonik sarmalayıcı
    assert isinstance(d, dict) and isinstance(d.get("flagler"), list), d
    assert ESKI in d["flagler"], "Eski son gün defterden düştü:\n" + out
    assert len(d["flagler"]) == 2, d


@pytest.mark.parametrize("yazici", [y for _, y in YAZICILAR], ids=YAZICI_ID)
@pytest.mark.parametrize("baslangic", ["dosya-yok", "bos-sozluk"])
def test_defter_yokken_ya_da_bosken_yeni_kayit_yazilir(tmp_path, yazici, baslangic):
    kok = _kok(tmp_path)
    if baslangic == "dosya-yok":
        _defter(kok).unlink()
    else:
        _defter(kok).write_text("{}", encoding="utf-8")
    kod, out = yazici(kok)
    assert kod == 0, out
    assert len(json.loads(_defter(kok).read_text(encoding="utf-8"))["flagler"]) == 1


@pytest.mark.parametrize("yazici", [y for _, y in YAZICILAR], ids=YAZICI_ID)
def test_basarili_yazimdan_sonra_gecici_dosya_KALMAZ(tmp_path, yazici):
    kok = _kok(tmp_path)
    kod, out = yazici(kok)
    assert kod == 0, out
    assert glob.glob(str(kok / "_oa" / "sureler.json.tmp-*")) == []


# ── iç API: iki kopya aynı sözleşmeyi taşır ─────────────────────────────────
@pytest.mark.parametrize("bozuk", sorted(BOZUKLAR))
def test_iki_okuyucu_kopyasi_AYNI_hukmu_verir_bozuk(tmp_path, hesap, hafiza, bozuk):
    yol = tmp_path / "sureler.json"
    yol.write_bytes(BOZUKLAR[bozuk])
    for mod in (hesap, hafiza):
        with pytest.raises(mod.SureDefteriBozuk):
            mod._sure_defteri_oku(str(yol))
    assert yol.read_bytes() == BOZUKLAR[bozuk]


@pytest.mark.parametrize("bicim", sorted(GECERLILER))
def test_iki_okuyucu_kopyasi_AYNI_hukmu_verir_gecerli(tmp_path, hesap, hafiza, bicim):
    yol = tmp_path / "sureler.json"
    yol.write_bytes(GECERLILER[bicim])
    a, b = hesap._sure_defteri_oku(str(yol)), hafiza._sure_defteri_oku(str(yol))
    assert a == b == {"flagler": [ESKI]}


def test_iki_okuyucu_kopyasi_dosya_yokken_bos_defter_dondurur(tmp_path, hesap, hafiza):
    yol = str(tmp_path / "yok.json")
    assert hesap._sure_defteri_oku(yol) == hafiza._sure_defteri_oku(yol) == {"flagler": []}


# ── atomik yazım: yarıda kesilen yazım eski defteri BOZMAZ ──────────────────
def _patla(*_a, **_k):
    raise OSError("kurgusal yazım kesintisi")


@pytest.mark.parametrize("hangi", ["hesap", "hafiza"])
def test_yazim_yarida_kesilirse_eski_defter_AYNEN_kalir(tmp_path, request, monkeypatch, hangi):
    mod = request.getfixturevalue(hangi)
    yol = tmp_path / "sureler.json"
    yol.write_text(ESKI_JSON, encoding="utf-8")
    monkeypatch.setattr(mod.json, "dump", _patla)
    with pytest.raises(OSError):
        mod._sure_defteri_yaz(str(yol), {"flagler": []})
    assert yol.read_text(encoding="utf-8") == ESKI_JSON
    assert glob.glob(str(tmp_path / "sureler.json.tmp-*")) == []


def test_nobetci_iptal_yazimi_yarida_kesilirse_eski_defter_AYNEN_kalir(tmp_path, nobetci,
                                                                     monkeypatch):
    yol = tmp_path / "sureler.json"
    yol.write_text(ESKI_JSON, encoding="utf-8")
    monkeypatch.setattr(nobetci.json, "dump", _patla)
    with pytest.raises(OSError):
        nobetci._defteri_kaydet(str(yol), {"flagler": [ESKI]}, [])
    assert yol.read_text(encoding="utf-8") == ESKI_JSON
    assert glob.glob(str(tmp_path / "sureler.json.tmp-*")) == []


def test_nobetci_BOMlu_defteri_OKUR(tmp_path):
    """Avukat defteri Not Defteri ile açıp kaydederse başına BOM gelir; nöbet bu yüzden
    körleşmemeli."""
    kok = _kok(tmp_path)
    _defter(kok).write_bytes(GECERLILER["bom-lu"])
    kod, out = _run(NOBETCI, ["--kok", kok], kok)
    assert "HATA" not in out, out
    assert "kurgusal eski son gün" in out or kod == 0, out
    assert kod == 0, out
