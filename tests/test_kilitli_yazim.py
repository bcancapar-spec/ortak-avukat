# -*- coding: utf-8 -*-
"""KİLİTLİ HEDEFE YAZIM — kanca iz dosyası ve türetilmiş durum görünümü.

NEDEN VAR — ölçüm (2026-12-01, ilk canlı test; dava kökü bulut senkron klasöründeydi):
`_oa/defter` altında üç yarım yazım artığı kaldı — iki `.hook-son-iz.json.tmp.<pid>` ve
bir `pipeline-durum.json.tmp.<pid>`. Windows'ta hedef dosya başka bir süreçte açıkken
(senkron istemcisi, virüs tarayıcısı, eşzamanlı kanca) `os.replace` PermissionError
(WinError 5) verir; ayrı bir denemeyle ölçüldü. `pipeline_kayit.py`'nin yazıcıları bu
hatada geçici dosyayı SİLMİYORDU; kanca yazıcıları hatayı yutuyor (güncelleme sessizce
düşüyor), `_durum_yaz` ise olay satırı deftere yazıldıktan SONRA çöküyordu (kurgusal
kökte yeniden üretildi: exit 1, "İşlendi" basılmıyor, artık kalıyor).

Dört motor (grafik/vakıa/kıyas/antitez) aynı kilit için K-4 desenini zaten taşıyordu
(3 kısa yeniden deneme, sonra istisna aynen, geçici silinir); `pipeline_kayit.py` taşımıyordu.

Sözleşme (bu dosya kilitler):
- Geçici kilit (ilk denemeler başarısız) kısa yeniden denemeyle AŞILIR; güncelleme düşmez.
- Kalıcı kilitte geçici dosya KALMAZ; eski hedef bayt bayt durur.
- Kanca yazıcıları yine ASLA fırlatmaz; `_durum_yaz` K-4 gibi istisnayı AYNEN fırlatır.
- Yazılan baytlar onarımdan önceki biçimle birebir aynıdır.
- `pipeline_kayit.py`'de `os.replace` yalnız tek yardımcıdan çağrılır (yapısal kilit).

Sentetik fikstür — gerçek müvekkil verisi yok (anayasa m.7).
"""
import ast
import importlib.util
import json
import os
import pathlib
import time

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
PIPELINE = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-pipeline" / "scripts" / "pipeline_kayit.py"


@pytest.fixture(scope="module")
def pk():
    spec = importlib.util.spec_from_file_location("_pk_kilitli_yazim", PIPELINE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _kok(tmp_path):
    defter = tmp_path / "_oa" / "defter"
    defter.mkdir(parents=True)
    return str(tmp_path), defter


def _kilit(monkeypatch, basarisiz_deneme):
    """İlk `basarisiz_deneme` çağrıda PermissionError, sonra asıl `os.replace`.
    `None` → hep PermissionError (kalıcı kilit). `time.sleep` kaydedilir, uyunmaz."""
    kayit = {"deneme": 0, "bekleme": []}
    asil = os.replace

    def _sahte(kaynak, hedef):
        kayit["deneme"] += 1
        if basarisiz_deneme is None or kayit["deneme"] <= basarisiz_deneme:
            raise PermissionError(13, "başka süreç tarafından kullanılıyor (sahte Windows kilidi)")
        return asil(kaynak, hedef)

    monkeypatch.setattr(os, "replace", _sahte)
    monkeypatch.setattr(time, "sleep", lambda s: kayit["bekleme"].append(s))
    return kayit


def _artiklar(dizin):
    return sorted(p.name for p in pathlib.Path(dizin).iterdir() if ".tmp." in p.name)


# Kanca yolundaki dört yazıcı: (ad, çağrı, hedef dosya adı, yazıldığını gösteren anahtar)
def _nabiz(pk, kok, defter):
    pk._hook_nabiz_damgala(kok, "prompt", oturum="kurgu-oturum")


def _dedup(pk, kok, defter):
    assert pk._hook_dedup_kisa_devre(kok, "postwrite", ayirt="abc123") is False


def _cikti_izi(pk, kok, defter):
    pk._hook_cikti_degisti_mi(str(defter), "kurgu denetim çıktısı\n  ⚠ kurgu uyarı")


def _inline(pk, kok, defter):
    pk._inline_sayac_yaz(kok, {"_oa/cikti/08-kurgu.md": {"sinif": "N", "tur": 1}})


KANCA_YAZICILARI = [
    ("nabiz", _nabiz, ".hook-son-iz.json", "prompt"),
    ("dedup", _dedup, ".hook-son-iz.json", "_dedup"),
    ("cikti-izi", _cikti_izi, ".hook-son-iz.json", "hash"),
    ("inline-sayac", _inline, "inline-sayac.json", "_oa/cikti/08-kurgu.md"),
]


@pytest.mark.parametrize("ad,cagri,hedef,anahtar", KANCA_YAZICILARI, ids=[y[0] for y in KANCA_YAZICILARI])
def test_kanca_yazicisi_gecici_kilidi_yeniden_denemeyle_asar(tmp_path, monkeypatch, pk, ad, cagri, hedef, anahtar):
    """İlk iki `os.replace` PermissionError verir, üçüncüsü başarır: güncelleme DÜŞMEZ,
    artık kalmaz, iki kısa bekleme yapılır (toplam < 300 ms)."""
    kok, defter = _kok(tmp_path)
    kayit = _kilit(monkeypatch, basarisiz_deneme=2)
    cagri(pk, kok, defter)
    yazilan = json.loads((defter / hedef).read_text(encoding="utf-8"))
    assert anahtar in yazilan, f"{ad}: geçici kilitte güncelleme sessizce düştü"
    assert _artiklar(defter) == []
    assert kayit["bekleme"] == [0.08, 0.08]
    assert sum(kayit["bekleme"]) < 0.3


@pytest.mark.parametrize("ad,cagri,hedef,anahtar", KANCA_YAZICILARI, ids=[y[0] for y in KANCA_YAZICILARI])
def test_kanca_yazicisi_kalici_kilitte_firlatmaz_ve_artik_birakmaz(tmp_path, monkeypatch, pk, ad, cagri, hedef, anahtar):
    """Kalıcı kilitte kanca gövdesi yine ASLA fırlatmaz; ama `.tmp.<pid>` artığı KALMAZ
    ve eski hedef bayt bayt durur (canlı testte iki iz artığı böyle birikti)."""
    kok, defter = _kok(tmp_path)
    eski = '{"eski": "içerik"}'
    (defter / hedef).write_text(eski, encoding="utf-8")
    _kilit(monkeypatch, basarisiz_deneme=None)
    cagri(pk, kok, defter)                      # istisna sızarsa test burada kırılır
    assert _artiklar(defter) == [], f"{ad}: yarım yazım artığı kaldı"
    assert (defter / hedef).read_text(encoding="utf-8") == eski


def test_durum_yazimi_gecici_kilidi_yeniden_denemeyle_asar(tmp_path, monkeypatch, pk):
    kok, defter = _kok(tmp_path)
    durum_yol = str(defter / "pipeline-durum.json")
    kayit = _kilit(monkeypatch, basarisiz_deneme=2)
    pk._durum_yaz(durum_yol, {"dosya": "Kurgu dosya", "adimlar": {}})
    assert json.loads(pathlib.Path(durum_yol).read_text(encoding="utf-8"))["dosya"] == "Kurgu dosya"
    assert _artiklar(defter) == []
    assert kayit["bekleme"] == [0.08, 0.08]


def test_durum_yazimi_kalici_kilitte_aynen_firlatir_artik_birakmaz(tmp_path, monkeypatch, pk):
    """K-4 sözleşmesi: yeniden denemeler tükenince PermissionError AYNEN fırlar (türetilmiş
    görünümün yazılamadığı gizlenmez); eski görünüm durur, geçici dosya silinir."""
    kok, defter = _kok(tmp_path)
    durum_yol = defter / "pipeline-durum.json"
    eski = '{"dosya": "eski görünüm"}'
    durum_yol.write_text(eski, encoding="utf-8")
    kayit = _kilit(monkeypatch, basarisiz_deneme=None)
    with pytest.raises(PermissionError):
        pk._durum_yaz(str(durum_yol), {"dosya": "yeni"})
    assert kayit["deneme"] == 4                 # 1 + 3 yeniden deneme
    assert _artiklar(defter) == []
    assert durum_yol.read_text(encoding="utf-8") == eski


def test_yazilan_baytlar_onarimdan_onceki_bicimle_ayni(tmp_path, pk):
    """Karakterizasyon kilidi (onarımdan önce de geçer): yardımcıya geçiş bayt üretmez,
    bayt değiştirmez — durum görünümü `indent=2`, iz dosyası tek satır, ikisi de
    `ensure_ascii=False` ve metin kipinde yazılır."""
    kok, defter = _kok(tmp_path)
    d = {"dosya": "Kurgu — çğıöşü", "adimlar": {"1": {"durum": "UYGULANDI"}}}
    durum_yol = defter / "pipeline-durum.json"
    pk._durum_yaz(str(durum_yol), d)
    beklenen = tmp_path / "beklenen.json"
    with open(beklenen, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    assert durum_yol.read_bytes() == beklenen.read_bytes()

    pk._hook_nabiz_damgala(kok, "prompt", oturum="kurgu-oturum")
    iz = (defter / ".hook-son-iz.json").read_text(encoding="utf-8")
    assert "\n" not in iz and '"son_oturum": "kurgu-oturum"' in iz


def test_os_replace_yalniz_tek_yardimcidan_cagrilir():
    """Yapısal kilit: yeni bir yazıcı çıplak `os.replace` ile eklenirse aynı artık sınıfı
    geri gelir. Çağrı yalnız `_atomik_degistir` içinde olabilir."""
    agac = ast.parse(PIPELINE.read_text(encoding="utf-8"))
    cagiranlar = set()
    for islev in ast.walk(agac):
        if not isinstance(islev, (ast.FunctionDef, ast.AsyncFunctionDef)):
            continue
        for dugum in ast.walk(islev):
            if (isinstance(dugum, ast.Call) and isinstance(dugum.func, ast.Attribute)
                    and dugum.func.attr == "replace" and isinstance(dugum.func.value, ast.Name)
                    and dugum.func.value.id == "os"):
                cagiranlar.add(islev.name)
    assert cagiranlar == {"_atomik_degistir"}, sorted(cagiranlar)
