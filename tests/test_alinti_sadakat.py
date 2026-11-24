# -*- coding: utf-8 -*-
"""alinti_sadakat.py — ALINTI SADAKATİ DENETİMİ (oa-kontrol): tırnak içi alıntı ↔ diske inmiş kaynak.

NEDEN VAR (anayasa m.4 "olguda doğaçlama yok" + m.5 "doğrulama mimarisi"): taslakta
tırnak içinde verilen alıntının (karar gerekçesi, kanun metni, doktrin, evrak beyanı)
dava kökündeki DİSKE İNMİŞ kaynak metinde BİREBİR geçip geçmediğini hiçbir kapı
denetlemiyordu. Yanlış aktarılmış bir karar alıntısı, uydurma künyeden daha
tehlikelidir: künye doğru, söz uydurma olur.

KANIT (kod okuması — saha karnesi DEĞİL, öyle sunulmaz): `dilekce_denetim.py` [Y]
kapısı (`havada_kalan_alinti_denetle`) yalnız tırnağın kapanışına ve '...' kuyruğuna
bakar; `kunye_teyit.py` künyenin (esas/karar no, kanun+madde) izini arar, tırnak
içindeki SÖZÜ kaynağıyla karşılaştırmaz. Bu dosya o boşluğu kapatan motorun
sözleşmesini kilitler:
  - birebir eşleşme; tek kelimesi değişmiş alıntı → KAYNAKTA-YOK + ayrışma noktası
    (benzerlik puanı YOK);
  - satır sonu / boşluk / tire / tırnak türevi ve İ-I-ı-i büyük-küçük farkı eşleşmeyi
    bozmaz; şapka farkı (â ↔ a) BOZAR;
  - kesik alıntı: parçalar AYNI dosyada ve SIRAYLA; kısa ara parça atlanmaz;
  - terim tırnağı atlanır ve sayılır; alıntı yokken "✓" basılmaz (fail-closed);
  - kaynak evreni: `_oa/teyit/dokum/` + ingest Markdown + `--kaynak`; taslağın kendisi
    ve `_oa/cikti/` altı ASLA kaynak değildir (kendi kendini teyit deliği —
    `kunye_teyit.py` ile aynı kural);
  - çıkış kodları 0 / 1 / 3 / 2; `--json` ↔ insan çıktısı aynı sayımlar; cp1254
    konsolunda çökme yok; yan etki yok (dosya yazmaz, ağ/alt süreç yok).

Tümü KURGUSAL veri + tmp_path (anayasa m.7): mahkeme, künye ("E.0000/0") ve olay
uydurmadır; gerçek kişi, gerçek dava, gerçek esas/karar numarası, kimlik no yoktur.
Ağsız; zamanlama tabanlı assert yok.
"""
import ast
import importlib.util
import json
import os
import pathlib
import re
import subprocess
import sys
import zipfile

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
MOTOR = SKILLS / "oa-kontrol" / "scripts" / "alinti_sadakat.py"
INGEST = SKILLS / "oa-ingest" / "scripts" / "oa_ingest.py"
KUNYE_TEYIT = SKILLS / "oa-kontrol" / "scripts" / "kunye_teyit.py"

_MOD = None


def _mod():
    """tests/README.md §1 deseni (paket yok; benzersiz modül adı). Tembel yüklenir ki
    kırmızı aşamada her sınama KENDİ adıyla düşsün (tek toplama hatası değil)."""
    global _MOD
    if _MOD is None:
        spec = importlib.util.spec_from_file_location("alinti_sadakat_sinama", MOTOR)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _MOD = mod
    return _MOD


# ── kurgusal fikstür ────────────────────────────────────────────────────────

AC, KAPA = "\u201c", "\u201d"          # kıvrık çift tırnak
YUMUSAK_TIRE = "\u00ad"                # U+00AD — kaynakta HAM yazılmaz (kaynak hijyeni kapısı)

KARAR = (
    "KURGUSAL YÜKSEK MAHKEME 99. HUKUK DAİRESİ\n"
    "E.0000/0 · K.0000/0 (KURGUSAL sınama metni — gerçek bir karar değildir)\n"
    "\n"
    "Dava, kurgusal bir kira sözleşmesinden doğan alacak istemine ilişkindir.\n"
    "Mahkemece, kiracının kira bedelini ödemediği sabit görülerek davanın\n"
    "kabulüne   karar verilmiştir. Somut olayda İhtarnamenin tebliğ edildiği\n"
    "tarih ile temerrüt tarihi arasında kâr payı talep edilemeyeceği açıktır.\n"
    "Kiraya veren, " + AC + "ayıptan doğan sorumluluk" + KAPA + " kavramına dayanamaz; zira\n"
    "teslim anında ayıp bulunmadığı bilir" + YUMUSAK_TIRE + "kişi raporuyla sap-\n"
    "tanmıştır. Taraflar 01.01.2000 \u2013 31.12.2000 dönemi için kurgusal bir\n"
    "sözleşme imzalamıştır. Bu nedenle hükmün bozulmasına karar vermek gerekmiştir.\n"
)

BIREBIR = "kiracının kira bedelini ödemediği sabit görülerek davanın kabulüne karar verilmiştir"
DEGISIK = BIREBIR.replace("ödemediği", "ödediği")
BAS_PARCA = "Mahkemece, kiracının kira bedelini ödemediği sabit görülerek"
SON_PARCA = "hükmün bozulmasına karar vermek gerekmiştir"
DOKUM_YOLU = "_oa/teyit/dokum/karar-dokumu.md"

INGEST_BASLIK = (
    "# 001 · kurgusal-karar\n\n- Kaynak evrak: `kurgusal-karar.pdf`\n"
    "- Çıkarım yöntemi: **OCR**\n- Karakter: 900\n"
    "- ⚠ **OCR/zayıf çıkarım — künye ve sayısal veri için orijinalden TEYİT gerekir.**\n"
    "\n---\n")


def _kok_kur(tmp_path, dokum=None, ingest=None, cikti=None, baska=None):
    """Sentetik dava kökü: `_oa/` iskeletinin yalnız gereken kadarı (tests/README.md §2)."""
    kok = tmp_path / "dava"
    kok.mkdir(parents=True, exist_ok=True)
    for alt, dosyalar in ((("_oa", "teyit", "dokum"), dokum), (("_oa", "metin"), ingest),
                          (("_oa", "cikti"), cikti), ((), baska)):
        if dosyalar is None:
            continue
        for ad, icerik in dosyalar.items():
            yol = kok.joinpath(*alt, *ad.split("/"))
            yol.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(icerik, bytes):
                yol.write_bytes(icerik)
            else:
                yol.write_text(icerik, encoding="utf-8")
    return kok


def _taslak_yaz(kok, *paragraflar, ad="08-dilekce-taslak.md", dizin=("_oa", "cikti")):
    """Taslak gerçekte `_oa/cikti/` altında durur — her sınama aynı zamanda 'taslağın
    dizini kaynak değildir' kuralını da çalıştırır. 1. satır başlık, 3. satır ilk paragraf."""
    d = kok.joinpath(*dizin)
    d.mkdir(parents=True, exist_ok=True)
    yol = d / ad
    yol.write_text("# KURGUSAL DİLEKÇE TASLAĞI\n\n" + "\n\n".join(paragraflar) + "\n",
                   encoding="utf-8")
    return yol


def _denetle(taslak, kok, **kw):
    return _mod().denetle(str(taslak), kok=str(kok), **kw)


def _cli(args, cwd, env=None, utf8=True):
    komut = [sys.executable] + (["-X", "utf8"] if utf8 else []) + [str(MOTOR)] + [str(a) for a in args]
    cp = subprocess.run(komut, capture_output=True, text=True, encoding="utf-8",
                        errors="replace", cwd=str(cwd), env=env)
    return cp.returncode, cp.stdout or "", cp.stderr or ""


def _cumle(alinti):
    return 'Kurgusal kararda "%s" denilmiştir.' % alinti


def _puansiz(veri):
    """Sonuçta benzerlik puanı YOK: ne puan adlı alan ne de kesirli sayı."""
    if isinstance(veri, dict):
        for k, v in veri.items():
            assert not re.search(r"benzer|skor|puan|oran", str(k), re.I), k
            _puansiz(v)
    elif isinstance(veri, (list, tuple)):
        for v in veri:
            _puansiz(v)
    else:
        assert not isinstance(veri, float), veri


# ── (1) birebir eşleşme ─────────────────────────────────────────────────────

def test_birebir_alinti_dokumde_bulunur_ve_yol_koke_goreli(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle(BIREBIR))
    r = _denetle(taslak, kok)
    assert r["cikis_kodu"] == 0 and r["sonuc"] == "TEMIZ", r
    (a,) = r["alintilar"]
    assert a["hukum"] == "BIREBIR"
    assert a["kaynak"] == DOKUM_YOLU, "yol dava köküne GÖRELİ ve '/' ayraçlı olmalı"
    assert a["kaynak_sinifi"] == "dokum"
    assert a["satir"] == 3
    assert a["metin"].startswith("kiracının kira bedelini") and len(a["metin"]) <= 80
    assert r["sayimlar"]["birebir"] == 1 and r["sayimlar"]["kaynakta_yok"] == 0


def test_cli_birebir_cikis_0_ve_satir_nolu_turkce_cikti(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle(BIREBIR))
    rc, out, err = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc == 0, out + err
    assert "satır 3" in out and "BIREBIR" in out and DOKUM_YOLU in out
    assert "✓" in out, "denetlenen her alıntı birebirse onay işareti basılır"
    assert "Traceback" not in err


# ── (2) tek kelimesi değişmiş alıntı ────────────────────────────────────────

def test_tek_kelimesi_degismis_alinti_kaynakta_yok_ve_ayrisma_noktasi(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle(DEGISIK))
    r = _denetle(taslak, kok)
    assert r["cikis_kodu"] == 1 and r["sonuc"] == "IHLAL"
    (a,) = r["alintilar"]
    assert a["hukum"] == "KAYNAKTA-YOK" and a["kaynak"] is None
    t = a["teshis"]
    assert t["en_yakin_kaynak"] == DOKUM_YOLU
    assert t["bulunan_on_ek"].endswith("kira bedelini")
    assert t["alinti_ayrisma"].startswith("ödediği"), t
    assert t["kaynak_devami"].startswith("ödemediği"), t
    assert len(t["alinti_ayrisma"]) <= 60 and len(t["kaynak_devami"]) <= 60
    _puansiz(r)


def test_cli_kaynakta_yok_cikis_1_ve_ayrisma_gorunur(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle(DEGISIK))
    rc, out, err = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc == 1, out + err
    assert "KAYNAKTA-YOK" in out and "satır 3" in out
    assert "ödediği" in out and "ödemediği" in out and DOKUM_YOLU in out
    assert "✓" not in out, "ihlal varken onay işareti basılamaz"


# ── (3) biçim farkı eşleşmeyi bozmaz ────────────────────────────────────────

@pytest.mark.parametrize("alinti", [
    # satır sonu tirelemesi ("sap-\ntanmıştır") + yumuşak tire (U+00AD)
    "teslim anında ayıp bulunmadığı bilirkişi raporuyla saptanmıştır",
    # tırnak türevi: kaynakta kıvrık çift tırnak, taslakta iç tırnak tek tırnak
    "Kiraya veren, 'ayıptan doğan sorumluluk' kavramına dayanamaz",
    # tire türevi: kaynakta U+2013, taslakta düz tire; kaynakta satır kırığı
    "Taraflar 01.01.2000 - 31.12.2000 dönemi için kurgusal bir sözleşme imzalamıştır",
    # boşluk dizisi + alıntının KENDİ içinde satır kırığı ve bölünmez boşluk
    "davanın  kabulüne karar\nverilmiştir. Somut\u00a0olayda İhtarnamenin tebliğ edildiği",
])
def test_satir_sonu_bosluk_tire_tirnak_turevi_eslesmeyi_bozmaz(tmp_path, alinti):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle(alinti))
    r = _denetle(taslak, kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"], r["alintilar"]
    assert r["cikis_kodu"] == 0


def test_buyuk_kucuk_harf_turkce_bilincli_eslesir(tmp_path):
    """İ→i, I→ı: `str.lower()` tek başına 'ARASINDA'yı 'arasinda' yapar ve eşleşmeyi bozardı."""
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle(
        "SOMUT OLAYDA İHTARNAMENİN TEBLİĞ EDİLDİĞİ TARİH İLE TEMERRÜT TARİHİ ARASINDA"))
    r = _denetle(taslak, kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"], r["alintilar"]


def test_normalize_turkce_kucuk_harf_ve_bicim_birimi():
    m = _mod()
    assert m.normalize("IŞIK İLE Iğdır") == "ışık ile ığdır"
    assert m.normalize("İSTANBUL") == m.normalize("istanbul") == "istanbul"
    assert m.normalize("ISPARTA") == "ısparta" != m.normalize("isparta"), "ı ile i AYRI harftir"
    assert m.normalize("a  b\t\nc") == "a b c"
    assert m.normalize("sorum-\nluluk") == m.normalize("sorum" + YUMUSAK_TIRE + "luluk") == "sorumluluk"
    assert m.normalize(AC + "x" + KAPA) == m.normalize('"x"') == m.normalize("\u00abx\u00bb")
    assert m.normalize("a \u2014 b") == m.normalize("a - b")
    # şapka DÜZLEŞTİRİLMEZ; ayrık yazım (a + U+0302) NFC ile bileşiğe eşitlenir
    assert m.normalize("kâr") != m.normalize("kar")
    assert m.normalize("ka\u0302r") == m.normalize("kâr")


# ── (4) şapka farkı BOZAR ───────────────────────────────────────────────────

def test_sapka_farki_eslesmeyi_BOZAR(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    sapkali = "temerrüt tarihi arasında kâr payı talep edilemeyeceği açıktır"
    taslak = _taslak_yaz(kok, _cumle(sapkali), _cumle(sapkali.replace("kâr", "kar")))
    r = _denetle(taslak, kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR", "KAYNAKTA-YOK"], r["alintilar"]
    assert r["alintilar"][1]["teshis"]["alinti_ayrisma"].startswith("kar ")
    assert r["alintilar"][1]["teshis"]["kaynak_devami"].startswith("kâr ")
    assert r["cikis_kodu"] == 1


# ── (5) kesik alıntı ────────────────────────────────────────────────────────

@pytest.mark.parametrize("kesik", ["...", "\u2026", "(...)", "[...]", "(\u2026)", "[ ... ]"])
def test_kesik_alinti_sirayla_eslesir(tmp_path, kesik):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle("%s %s %s" % (BAS_PARCA, kesik, SON_PARCA)))
    r = _denetle(taslak, kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"], r["alintilar"]
    assert r["alintilar"][0]["kaynak"] == DOKUM_YOLU


def test_kesik_alinti_ters_sirada_eslesmez(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle("%s ... %s" % (SON_PARCA, BAS_PARCA)))
    r = _denetle(taslak, kok)
    (a,) = r["alintilar"]
    assert a["hukum"] == "KAYNAKTA-YOK" and r["cikis_kodu"] == 1
    assert a["teshis"]["parca"] == 2 and a["teshis"]["parca_sayisi"] == 2
    assert "SIRA" in a["teshis"]["aciklama"].upper()


def test_kesik_alinti_parcalari_iki_AYRI_dosyadaysa_eslesmez(tmp_path):
    bas, son = KARAR.split("Somut olayda", 1)
    kok = _kok_kur(tmp_path, dokum={"a-bas.md": bas, "b-son.md": "Somut olayda" + son})
    taslak = _taslak_yaz(kok, _cumle("%s ... %s" % (BAS_PARCA, SON_PARCA)))
    r = _denetle(taslak, kok)
    (a,) = r["alintilar"]
    assert a["hukum"] == "KAYNAKTA-YOK" and r["cikis_kodu"] == 1
    assert a["teshis"]["parca"] == 2
    assert "b-son.md" in a["teshis"]["aciklama"], "parçanın BAŞKA dosyada durduğu söylenmeli"
    # karşı kanıt: aynı iki parça TEK dosyadaysa eşleşir
    kok2 = _kok_kur(tmp_path / "tek", dokum={"tam.md": KARAR})
    r2 = _denetle(_taslak_yaz(kok2, _cumle("%s ... %s" % (BAS_PARCA, SON_PARCA))), kok2)
    assert [x["hukum"] for x in r2["alintilar"]] == ["BIREBIR"]


def test_kisa_ara_parca_atlanmaz_aranir(tmp_path):
    """Eşik altındaki ara parça da aranır: kaynakta olmayan tek sözcük alıntıyı düşürür."""
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(
        kok,
        _cumle("%s ... açıktır ... %s" % (BAS_PARCA, SON_PARCA)),
        _cumle("%s ... reddine ... %s" % (BAS_PARCA, SON_PARCA)))
    r = _denetle(taslak, kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR", "KAYNAKTA-YOK"], r["alintilar"]
    assert r["alintilar"][1]["teshis"]["parca"] == 2
    m = _mod()
    assert m.parcala(m.normalize("x ... y (...) z [\u2026] t")) == ["x", "y", "z", "t"]
    assert m.parcala(m.normalize("... baştan ve sondan kesik ...")) == ["baştan ve sondan kesik"]


# ── (6) terim tırnağı ───────────────────────────────────────────────────────

def test_terim_tirnagi_atlanir_ve_sayilir(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(
        kok,
        'Davalı "temerrüt" hâlindedir; "uydurma bir terim" ve "kira ... bedeli" tartışılmıştır.',
        _cumle(BIREBIR))
    r = _denetle(taslak, kok)
    s = r["sayimlar"]
    assert s["terim_tirnagi"] == 3 and s["denetlenecek"] == 1 and s["tirnak"] == 4
    assert len(r["alintilar"]) == 1, "terim tırnağı alıntı listesine girmez"
    assert r["cikis_kodu"] == 0, "kaynakta olmayan TERİM kapıyı düşürmez (denetlenmez)"


def test_en_az_kelime_esigi_ayarlanir(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, 'Kararda "ayıptan doğan sorumluluk" ve "uydurma bir terim" geçer.')
    assert _denetle(taslak, kok)["sayimlar"]["denetlenecek"] == 0
    r = _denetle(taslak, kok, en_az_kelime=3)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR", "KAYNAKTA-YOK"]
    assert r["en_az_kelime"] == 3 and r["cikis_kodu"] == 1


# ── (7) fail-closed: kaynak yok / alıntı yok ────────────────────────────────

def test_kaynak_dizini_yokken_alinti_varsa_cikis_3(tmp_path):
    kok = _kok_kur(tmp_path)
    taslak = _taslak_yaz(kok, _cumle(BIREBIR))
    r = _denetle(taslak, kok)
    assert r["cikis_kodu"] == 3 and r["sonuc"] == "DENETLENEMEZ"
    assert r["alintilar"][0]["hukum"] == "DENETLENEMEDI"
    assert r["sayimlar"]["birebir"] == 0 and r["sayimlar"]["denetlenemedi"] == 1
    rc, out, err = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc == 3, out + err
    assert "DENETLENEMEZ" in out and "✓" not in out and "Traceback" not in err


@pytest.mark.parametrize("govde,terim", [
    ("Bu taslakta hiç tırnak yoktur; yalnız düz anlatım vardır.", 0),
    ('Davalı "temerrüt" hâlindedir ve "kusursuz sorumluluk" tartışılmıştır.', 2),
])
def test_alinti_yokken_onay_isareti_basilmaz(tmp_path, govde, terim):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, govde)
    rc, out, err = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc == 0, out + err
    assert "✓" not in out, "denetlenen alıntı yokken 'temiz' denemez"
    assert "DENETLENECEK ALINTI YOK (%d terim tırnağı atlandı)" % terim in out
    assert _denetle(taslak, kok)["sonuc"] == "ALINTI-YOK"


@pytest.mark.parametrize("durum", ["yok", "bos", "kok-yok"])
def test_taslak_yok_bos_ya_da_kok_yok_denetlenemez_cikis_3(tmp_path, durum):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = kok / "taslak.md"
    if durum == "bos":
        taslak.write_text("  \n\n", encoding="utf-8")
    elif durum == "kok-yok":
        # Tırnaksız taslak: kök denetimi olmasa "alıntı yok → çıkış 0" denirdi. Var olmayan
        # kök bir GİRDİ hatasıdır; eksik girdi "temiz" diye raporlanmaz.
        taslak.write_text("Tırnak taşımayan kurgusal bir taslak.\n", encoding="utf-8")
        kok = tmp_path / "boyle-bir-kok-yok"
    rc, out, err = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc == 3, out + err
    assert "DENETLENEMEZ" in out and "✓" not in out and "Traceback" not in err


def test_argparse_hatasi_cikis_2(tmp_path):
    rc, _out, err = _cli(["--kok", tmp_path], tmp_path)
    assert rc == 2 and "--taslak" in err
    (tmp_path / "t.md").write_text("x\n", encoding="utf-8")
    rc, _out, _err = _cli(["--taslak", tmp_path / "t.md", "--en-az-kelime", "0"], tmp_path)
    assert rc == 2, "eşik en az 1 olmalı"


# ── (8) kaynak evreni: kendi kendini teyit deliği ───────────────────────────

def test_oa_cikti_altindaki_kopya_kaynak_sayilmaz(tmp_path):
    kopya = "Model çalışma evrakı (kurgusal): %s\n" % BIREBIR.replace("ödemediği", "ödediği")
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR},
                   cikti={"05-kiyas.md": kopya}, baska={"emsal/dis-kopya.md": kopya})
    taslak = _taslak_yaz(kok, _cumle(DEGISIK))
    # varsayılan evren: `_oa/cikti` hiç taranmaz
    assert _denetle(taslak, kok)["alintilar"][0]["hukum"] == "KAYNAKTA-YOK"
    # dizin ya da dosya olarak AÇIKÇA verilse bile kaynak sayılmaz — ve görünür
    for verilen in (kok / "_oa" / "cikti", kok / "_oa" / "cikti" / "05-kiyas.md"):
        r = _denetle(taslak, kok, kaynaklar=[str(verilen)])
        assert r["alintilar"][0]["hukum"] == "KAYNAKTA-YOK" and r["cikis_kodu"] == 1, verilen
        assert r["sayimlar"]["kaynak_sayilmayan"] >= 1
        assert any(a["yol"] == "_oa/cikti/05-kiyas.md" for a in r["atlanan_kaynaklar"]), r
    # karşı kanıt: aynı içerik `_oa/` DIŞINDA --kaynak olarak verilince kaynaktır
    r = _denetle(taslak, kok, kaynaklar=[str(kok / "emsal")])
    (a,) = r["alintilar"]
    assert a["hukum"] == "BIREBIR" and a["kaynak"] == "emsal/dis-kopya.md"
    assert a["kaynak_sinifi"] == "kaynak"


def test_taslagin_kendisi_kaynak_verilse_bile_kaynak_sayilmaz(tmp_path):
    kok = _kok_kur(tmp_path)
    taslak = _taslak_yaz(kok, _cumle(BIREBIR), ad="taslak.md", dizin=())
    r = _denetle(taslak, kok, kaynaklar=[str(taslak)])
    assert r["cikis_kodu"] == 3, "tek 'kaynak' taslağın kendisiyse okunabilir kaynak YOKTUR"
    assert r["sayimlar"]["kaynak_dosya"] == 0 and r["sayimlar"]["kaynak_sayilmayan"] == 1
    assert r["atlanan_kaynaklar"] == [{"yol": "taslak.md", "neden": "taslak"}], (
        "taslak YOL KİMLİĞİYLE tanınır (içerik karşılaştırmasına kalmadan) ve nedeni görünür")
    # başka okunabilir kaynak varken: alıntı taslağın kendisinden teyit EDİLEMEZ
    (kok / "ilgisiz.md").write_text("Kurgusal, ilgisiz bir kaynak metni.\n", encoding="utf-8")
    r = _denetle(taslak, kok, kaynaklar=[str(taslak), str(kok / "ilgisiz.md")])
    assert r["alintilar"][0]["hukum"] == "KAYNAKTA-YOK" and r["cikis_kodu"] == 1
    # taslağın bayt-özdeş kopyası başka adla verilirse o da kaynak değildir
    (kok / "yedek").mkdir()
    (kok / "yedek" / "kopya.md").write_bytes(taslak.read_bytes())
    r = _denetle(taslak, kok, kaynaklar=[str(kok / "yedek"), str(kok / "ilgisiz.md")])
    assert r["alintilar"][0]["hukum"] == "KAYNAKTA-YOK"
    assert any(a["yol"] == "yedek/kopya.md" for a in r["atlanan_kaynaklar"])


def test_kok_toptan_kaynak_verilince_oa_calisma_evraki_sayilmaz(tmp_path):
    """`--kaynak <kök>`: `_oa/` altında yalnız döküm ve ingest dizinleri kaynaktır; devir
    notu gibi çalışma evrakı (model çıktısı olabilir) alıntıyı teyit EDEMEZ."""
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR},
                   baska={"_oa/devir/devir-notu.md": "Devir notu: %s\n" % DEGISIK,
                          "_oa/dosya.md": "Dosya özeti: %s\n" % DEGISIK})
    taslak = _taslak_yaz(kok, _cumle(DEGISIK), _cumle(BIREBIR))
    r = _denetle(taslak, kok, kaynaklar=[str(kok)])
    assert [a["hukum"] for a in r["alintilar"]] == ["KAYNAKTA-YOK", "BIREBIR"], r["alintilar"]
    sayilmayan = {a["yol"] for a in r["atlanan_kaynaklar"]}
    assert {"_oa/devir/devir-notu.md", "_oa/dosya.md"} <= sayilmayan
    assert r["sayimlar"]["kaynak_dosya"] == 1, "döküm iki yoldan görülse de BİR kez sayılır"


def test_kaynak_dizin_sabitleri_uretici_motorlarla_ayni():
    """Dizin adları TAHMİN değil: dökümü yazan/okuyan ve ingest çıktısını üreten motorların
    kaynağındaki sabitlerle aynı olmalı. Biri değişirse bu kapı sessizce kör olmasın."""
    m = _mod()
    assert m.DOKUM_DIZIN == ("_oa", "teyit", "dokum")
    assert m.INGEST_DIZINLER == (("_oa", "metin"), ("_oa", "metin-onbakis"))
    ingest = INGEST.read_text(encoding="utf-8")
    assert re.search(r'os\.path\.join\(a\.klasor,\s*"_oa",\s*"metin"\)', ingest)
    assert re.search(r'^ONBAKIS_DIZIN\s*=\s*"metin-onbakis"', ingest, re.M)
    teyit = KUNYE_TEYIT.read_text(encoding="utf-8")
    assert re.search(r'^VARSAYILAN_DOKUM\s*=\s*os\.path\.join\("_oa",\s*"teyit",\s*"dokum"\)', teyit, re.M)
    assert re.search(r'^VARSAYILAN_CIKTI\s*=\s*os\.path\.join\("_oa",\s*"cikti"\)', teyit, re.M)


# ── (9) kaynak sınıfı + ingest notu ─────────────────────────────────────────

def test_ingest_eslesmesi_orijinalden_teyit_notu_tasir_dokum_tasimaz(tmp_path):
    kok = _kok_kur(tmp_path, ingest={"001-kurgusal-karar.md": INGEST_BASLIK + KARAR})
    taslak = _taslak_yaz(kok, _cumle(BIREBIR))
    (a,) = _denetle(taslak, kok)["alintilar"]
    assert a["hukum"] == "BIREBIR" and a["kaynak_sinifi"] == "ingest"
    assert a["kaynak"] == "_oa/metin/001-kurgusal-karar.md"
    assert "orijinalden teyit" in a["not"]
    rc, out, _err = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc == 0 and "orijinalden teyit" in out
    # aynı söz resmî kaynak dökümünde de varsa döküm önceliklidir ve not düşmez
    kok2 = _kok_kur(tmp_path / "iki", dokum={"karar-dokumu.md": KARAR},
                    ingest={"001-kurgusal-karar.md": INGEST_BASLIK + KARAR})
    (b,) = _denetle(_taslak_yaz(kok2, _cumle(BIREBIR)), kok2)["alintilar"]
    assert b["kaynak_sinifi"] == "dokum" and not b["not"]


def test_ingest_indeksi_ve_yan_dosyalari_kaynak_degildir(tmp_path):
    """`00-INDEX.md` evrak metni değil dizindir; künye/harita JSON'u ingest yan ürünüdür."""
    kok = _kok_kur(tmp_path, ingest={"00-INDEX.md": "| 1 | %s |\n" % BIREBIR,
                                     "00-kunye.json": json.dumps({"not": BIREBIR})})
    r = _denetle(_taslak_yaz(kok, _cumle(BIREBIR)), kok)
    assert r["cikis_kodu"] == 3 and r["sayimlar"]["kaynak_dosya"] == 0


def test_ingest_sayfa_ayraci_ve_vurgu_imi_eslesmeyi_bozmaz(tmp_path):
    """oa-ingest çıktısının KENDİ biçimi: PDF'te `<!-- --- sayfa N --- -->` ayracı, UDF'te
    `**kalın**` / `*italik*` / `<u>altı çizili</u>` imi. Bunlar metnin sözü değildir."""
    govde = (
        "Mahkemece, kiracının kira bedelini **ödemediği** sabit görülerek\n"
        "<!-- --- sayfa 2 --- -->\n"
        "davanın <u>kabulüne</u> karar *verilmiştir*. Teslim anında ayıp bulunmadığı sap-\n"
        "\n<!-- --- sayfa 3 --- -->\n"
        "tanmıştır.\n")
    kok = _kok_kur(tmp_path, ingest={"002-kurgusal.md": INGEST_BASLIK + govde})
    taslak = _taslak_yaz(
        kok, _cumle(BIREBIR),
        # taslak tarafında da vurgu imi söz değildir; alıntı iki sayfa ayracını aşar
        _cumle("karar verilmiştir. Teslim anında ayıp bulunmadığı *saptanmıştır*"))
    r = _denetle(taslak, kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR", "BIREBIR"], r["alintilar"]


def test_kaynak_tarafinda_blok_alinti_imi_eslesmeyi_bozmaz(tmp_path):
    """Döküm Markdown blok alıntı olarak kaydedilmişse satır başı '>' imi söz değildir."""
    blok = ("> Mahkemece, kiracının kira bedelini ödemediği\n"
            "> sabit görülerek davanın kabulüne\n"
            ">   karar verilmiştir.\n")
    kok = _kok_kur(tmp_path, dokum={"blok-dokum.md": blok})
    r = _denetle(_taslak_yaz(kok, _cumle(BIREBIR)), kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"], r["alintilar"]


def test_ikili_ve_okunamayan_kaynak_atlanir_sayilir_gorunur(tmp_path):
    kok = _kok_kur(tmp_path, dokum={
        "karar-dokumu.md": KARAR,
        "tarama.pdf": b"%PDF-1.4 kurgusal ikili",
        "resim.png": b"\x89PNG\r\n\x1a\n kurgusal",
        "sifirli.md": b"\x00\x01\x02 ikili govde \x00",
        "cozulemez.txt": b"\x81\x8d\x8f\x90\x9d bozuk kodlama",
        "bos.md": b"   \n",
    })
    taslak = _taslak_yaz(kok, _cumle(BIREBIR))
    r = _denetle(taslak, kok)
    s = r["sayimlar"]
    assert r["cikis_kodu"] == 0 and s["kaynak_dosya"] == 1
    assert s["atlanan_ikili"] == 3 and s["atlanan_okunamayan"] == 1 and s["atlanan_bos"] == 1
    rc, out, _err = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc == 0
    for ad in ("tarama.pdf", "resim.png", "sifirli.md", "cozulemez.txt", "bos.md"):
        assert ad in out, "atlanan kaynak raporda ADIYLA görünmeli: %s" % ad


def test_json_dokum_ve_cp1254_metin_kaynagi_okunur(tmp_path):
    """JSON dökümde söz kaçışlıdır (\\n, \\uXXXX) — dize değerleri çözülerek aranır.
    Windows'ta ANSI (cp1254) kaydedilmiş düz metin de okunur."""
    kok = _kok_kur(tmp_path, dokum={"ham.json": json.dumps({"sonuc": {"metin": KARAR, "no": 1}})})
    r = _denetle(_taslak_yaz(kok, _cumle(BIREBIR)), kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"], r
    kok2 = _kok_kur(tmp_path / "ansi", dokum={"ansi.txt": KARAR.encode("cp1254")})
    r2 = _denetle(_taslak_yaz(kok2, _cumle(BIREBIR)), kok2)
    assert [a["hukum"] for a in r2["alintilar"]] == ["BIREBIR"], r2


def test_uzun_kaynak_kirpilmaz_sondaki_alinti_bulunur(tmp_path):
    """Tek dosya okuma tavanı YOK: uzun karar metni kırpılırsa kapı kör olur."""
    dolgu = "".join("Kurgusal dolgu cümlesi numara %d burada durur.\n" % i for i in range(9000))
    assert len(dolgu) > 300_000
    kok = _kok_kur(tmp_path, dokum={"uzun-karar.md": dolgu + KARAR})
    r = _denetle(_taslak_yaz(kok, _cumle(BIREBIR)), kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"]


def test_kaynak_dosyalar_BIR_kez_okunur(tmp_path, monkeypatch):
    m = _mod()
    kok = _kok_kur(tmp_path, dokum={"a.md": KARAR, "b.md": "İlgisiz kurgusal metin.\n"},
                   ingest={"001-x.md": INGEST_BASLIK + "Başka kurgusal evrak.\n"})
    taslak = _taslak_yaz(kok, *[_cumle(BIREBIR)] * 4)
    okunan = []
    asil = m._bayt_oku
    monkeypatch.setattr(m, "_bayt_oku", lambda yol: (okunan.append(os.path.basename(yol)), asil(yol))[1])
    r = m.denetle(str(taslak), kok=str(kok))
    assert r["sayimlar"]["birebir"] == 4
    assert sorted(okunan) == sorted(["08-dilekce-taslak.md", "a.md", "b.md", "001-x.md"]), okunan


# ── (10) sözcük sınırı ──────────────────────────────────────────────────────

def test_sozcuk_ortasinda_biten_alinti_birebir_sayilmaz(tmp_path):
    """Türkçe sondan eklemelidir: 'gerek' ≠ 'gerekmiştir'. Sözcüğü ortasından kesen
    alıntı kaynakta karakter dizisi olarak geçse de BİREBİR değildir."""
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, _cumle("Bu nedenle hükmün bozulmasına karar vermek gerek"))
    (a,) = _denetle(taslak, kok)["alintilar"]
    assert a["hukum"] == "KAYNAKTA-YOK"
    assert "SÖZCÜK" in a["teshis"]["aciklama"].upper()
    assert a["teshis"]["kaynak_devami"].startswith("gerekmiştir")


# ── (11) tırnak çıkarımı ────────────────────────────────────────────────────

@pytest.mark.parametrize("ac,kapa", [
    ('"', '"'), ("\u201c", "\u201d"), ("\u00ab", "\u00bb"), ("\u201e", "\u201c"), ("\u201e", "\u201d"),
])
def test_tirnak_cifti_turleri_cikarilir(tmp_path, ac, kapa):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, "Kurgusal kararda %s%s%s denilmiştir." % (ac, BIREBIR, kapa))
    r = _denetle(taslak, kok)
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"], r
    assert r["sayimlar"]["kapanmamis_tirnak"] == 0 and r["cikis_kodu"] == 0


def test_farkli_turden_ic_tirnak_alintiyi_bolmez(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    ic = 'Kiraya veren, "ayıptan doğan sorumluluk" kavramına dayanamaz'
    r = _denetle(_taslak_yaz(kok, "Kararda %s%s%s denir." % (AC, ic, KAPA)), kok)
    assert r["sayimlar"]["tirnak"] == 1
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"], r["alintilar"]


def test_tek_satiri_asan_ve_blok_alinti_isaretli_alinti_desteklenir(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(
        kok,
        "Giriş paragrafı düz anlatımdır.",
        '> Kararda "kiracının kira bedelini ödemediği\n'
        "> sabit görülerek davanın kabulüne\n"
        '> karar verilmiştir" denilmiştir.')
    (a,) = _denetle(taslak, kok)["alintilar"]
    assert a["hukum"] == "BIREBIR"
    assert a["satir"] == 5, "satır no alıntının AÇILDIĞI satırdır"


def test_kapanmamis_tirnak_cikis_1_ve_cokme_yok(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(
        kok,
        'Kararda "kiracının kira bedelini ödemediği sabit görülerek davanın kabulüne',
        "Bu paragraf düz metindir ve tırnak taşımaz.",
        _cumle(BIREBIR))
    r = _denetle(taslak, kok)
    assert r["cikis_kodu"] == 1 and r["sonuc"] == "IHLAL"
    assert r["sayimlar"]["kapanmamis_tirnak"] == 1
    assert r["sorunlar"][0]["satir"] == 3 and r["sorunlar"][0]["tur"] == "kapanmamis"
    assert [a["hukum"] for a in r["alintilar"]] == ["BIREBIR"], (
        "kapanmamış tırnak paragraf sonunda kesilir; sonraki alıntıyı yutmaz")
    rc, out, err = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc == 1, out + err
    assert "KAPANMAMIŞ" in out and "satır 3" in out and "✓" not in out
    assert "Traceback" not in err


def test_acilissiz_kapanis_tirnagi_gorunur_bulgudur(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = _taslak_yaz(kok, "Açılışı unutulmuş bir alıntı burada bitiyor" + KAPA + " denilmiştir.")
    r = _denetle(taslak, kok)
    assert r["cikis_kodu"] == 1 and r["sorunlar"][0]["tur"] == "acilissiz"


def test_yalniz_kapanmamis_tirnak_varken_kaynak_olmasa_da_cikis_1(tmp_path):
    kok = _kok_kur(tmp_path)
    taslak = _taslak_yaz(kok, 'Kararda "açılıp kapanmayan kısa söz')
    assert _denetle(taslak, kok)["cikis_kodu"] == 1


def test_rastgele_tirnak_karisiminda_cokme_yok_ve_sayimlar_tutarli(tmp_path):
    """Asla-fırlatmaz sözleşmesi (tests/README.md §5): tohumlu rastgele tırnak / kesik /
    satır sonu karışımında çökme yok; sayımlar birbirini tutar; '✓' ancak denetlenen her
    alıntı BIREBIR ise basılır. Deterministik (sabit tohum), zamanlama yok."""
    import random
    m = _mod()
    rng = random.Random(20261124)
    alfabe = ['"', AC, KAPA, chr(0x201E), chr(0xAB), chr(0xBB), "'", "...", chr(0x2026), "(...)",
              "[...]", "\n", "\n\n", " ", " ", " ", "-", "-\n", "> ", "*", "<!--", "-->", "<u>",
              YUMUSAK_TIRE, chr(0x307), "İ", "I", "ı", ".", ",", "kira", "bedelini", "ödemediği",
              "sabit", "görülerek", "karar", "verilmiştir", "mahkemece", "kâr"]
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    taslak = kok / "rastgele.md"
    gorulen = set()
    for _ in range(400):
        taslak.write_text("".join(rng.choice(alfabe) for _ in range(rng.randint(0, 60))),
                          encoding="utf-8")
        for esik in (1, 6):
            r = m.denetle(str(taslak), kok=str(kok), en_az_kelime=esik)
            json.dumps(r)
            cikti = m.rapor(r)
            s = r["sayimlar"]
            assert r["cikis_kodu"] in (0, 1, 3)
            assert s["tirnak"] == s["denetlenecek"] + s["terim_tirnagi"]
            assert s["denetlenecek"] == len(r["alintilar"]) == (
                s["birebir"] + s["kaynakta_yok"] + s["denetlenemedi"])
            assert (r["cikis_kodu"] == 0) == (
                not s["kaynakta_yok"] and not s["kapanmamis_tirnak"] and r["sonuc"] != "DENETLENEMEZ")
            if "✓" in cikti:
                assert r["sonuc"] == "TEMIZ" and s["birebir"] == s["denetlenecek"] > 0
            gorulen.add(r["sonuc"])
    assert {"IHLAL", "ALINTI-YOK"} <= gorulen, "üreteç yalnız tek sınıfı sınamış olmasın: %s" % gorulen


# ── (12) .udf taslak ────────────────────────────────────────────────────────

def _udf_yaz(yol, govde):
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<template format_id="1.8">\n'
           "<content><![CDATA[" + govde + "]]></content>\n"
           '<properties><pageFormat mediaSizeName="1"/></properties>\n'
           '<elements resolver="hvl-default">\n'
           '<paragraph><content startOffset="0" length="%d"/></paragraph>\n'
           "</elements>\n</template>\n" % len(govde))
    with zipfile.ZipFile(str(yol), "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("content.xml", xml.encode("utf-8"))
    return yol


def test_udf_taslak_okunur(tmp_path):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    udf = _udf_yaz(kok / "dilekce.udf",
                   "KURGUSAL DİLEKÇE\n" + _cumle(BIREBIR) + "\n" + _cumle(DEGISIK) + "\n")
    r = _denetle(udf, kok)
    assert [(a["satir"], a["hukum"]) for a in r["alintilar"]] == [
        (2, "BIREBIR"), (3, "KAYNAKTA-YOK")], r["alintilar"]
    rc, out, err = _cli(["--taslak", udf, "--kok", kok], tmp_path)
    assert rc == 1 and "BIREBIR" in out and "KAYNAKTA-YOK" in out, out + err


def test_udf_taslakta_her_satir_paragraftir(tmp_path):
    """UDF gövdesinde paragraf ayracı TEK satır sonudur: kapanmayan tırnak bir sonraki
    paragrafın tırnağıyla eşleşip alıntı/alıntı-dışı ayrımını TERS çevirmemeli."""
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    udf = _udf_yaz(kok / "dilekce.udf",
                   'Birinci paragrafta "açılıp kapanmayan söz\n'
                   'İkinci paragrafta "kısa terim" vardır.\n')
    r = _denetle(udf, kok)
    assert r["sayimlar"]["kapanmamis_tirnak"] == 1 and r["sorunlar"][0]["satir"] == 1
    assert r["sayimlar"]["terim_tirnagi"] == 1 and r["sayimlar"]["denetlenecek"] == 0
    assert r["cikis_kodu"] == 1


@pytest.mark.parametrize("icerik", [b"bu bir zip degil", None])
def test_bozuk_ya_da_govdesiz_udf_denetlenemez_cikis_3(tmp_path, icerik):
    kok = _kok_kur(tmp_path, dokum={"karar-dokumu.md": KARAR})
    udf = kok / "bozuk.udf"
    if icerik is None:   # geçerli zip ama content.xml'de CDATA gövdesi yok
        with zipfile.ZipFile(str(udf), "w") as z:
            z.writestr("content.xml", "<template><elements/></template>")
    else:
        udf.write_bytes(icerik)
    rc, out, err = _cli(["--taslak", udf, "--kok", kok], tmp_path)
    assert rc == 3, out + err
    assert "DENETLENEMEZ" in out and "✓" not in out and "Traceback" not in err


# ── (13) --json ─────────────────────────────────────────────────────────────

def _karma_kok(tmp_path):
    kok = _kok_kur(tmp_path,
                   dokum={"karar-dökümü.md": KARAR, "tarama.pdf": b"%PDF-1.4 kurgusal"},
                   ingest={"001-kurgusal-karar.md": INGEST_BASLIK + "Ayrı bir kurgusal evrak metni.\n"})
    taslak = _taslak_yaz(
        kok,
        _cumle(BIREBIR),
        'Davalı "temerrüt" hâlindedir.',
        _cumle(DEGISIK),
        'Kararda "açılıp kapanmayan bir söz burada kalıyor')
    return kok, taslak


def test_json_gecerli_ve_insan_ciktisiyla_ayni_sayimlar(tmp_path):
    kok, taslak = _karma_kok(tmp_path)
    rc_j, out_j, err_j = _cli(["--taslak", taslak, "--kok", kok, "--json"], tmp_path)
    rc_i, out_i, err_i = _cli(["--taslak", taslak, "--kok", kok], tmp_path)
    assert rc_j == rc_i == 1, err_j + err_i
    veri = json.loads(out_j)
    m = _mod()
    assert veri["arac"] == "alinti_sadakat" and veri["surum"] == m.SURUM
    assert veri["cikis_kodu"] == 1 and veri["sonuc"] == "IHLAL"
    s = veri["sayimlar"]
    assert (s["tirnak"], s["denetlenecek"], s["birebir"], s["kaynakta_yok"],
            s["terim_tirnagi"], s["kapanmamis_tirnak"]) == (3, 2, 1, 1, 1, 1)
    assert (s["kaynak_dosya"], s["atlanan_ikili"]) == (2, 1)
    a1, a2 = veri["alintilar"]
    assert set(a1) >= {"satir", "metin", "hukum", "kaynak", "kaynak_sinifi"}
    assert (a1["satir"], a1["hukum"], a1["kaynak"], a1["kaynak_sinifi"]) == (
        3, "BIREBIR", "_oa/teyit/dokum/karar-dökümü.md", "dokum")
    assert (a2["satir"], a2["hukum"], a2["kaynak"]) == (7, "KAYNAKTA-YOK", None)
    assert len(a1["metin"]) <= 80
    # insan çıktısındaki sayım satırları AYNI sayıları taşır
    sayim = next(x for x in out_i.splitlines() if x.startswith("SAYIM"))
    kaynak = next(x for x in out_i.splitlines() if x.startswith("KAYNAK"))
    for etiket, anahtar, satir in (
            (r": tırnak (\d+)", "tirnak", sayim), (r"denetlenecek (\d+)", "denetlenecek", sayim),
            (r"BIREBIR (\d+)", "birebir", sayim), (r"KAYNAKTA-YOK (\d+)", "kaynakta_yok", sayim),
            (r"terim tırnağı (\d+)", "terim_tirnagi", sayim),
            (r"kapanmamış/eşleşmeyen tırnak (\d+)", "kapanmamis_tirnak", sayim),
            (r"okunabilir (\d+)", "kaynak_dosya", kaynak), (r"ikili (\d+)", "atlanan_ikili", kaynak),
            (r"okunamayan (\d+)", "atlanan_okunamayan", kaynak),
            (r"kaynak sayılmayan (\d+)", "kaynak_sayilmayan", kaynak)):
        bulunan = re.search(etiket, satir)
        assert bulunan, "insan çıktısında '%s' yok: %s" % (etiket, satir)
        assert int(bulunan.group(1)) == s[anahtar], (etiket, satir, s)


def test_json_modunda_stdout_yalniz_json(tmp_path):
    kok = _kok_kur(tmp_path)
    taslak = _taslak_yaz(kok, _cumle(BIREBIR))
    rc, out, _err = _cli(["--taslak", taslak, "--kok", kok, "--json"], tmp_path)
    veri = json.loads(out)
    assert rc == 3 and veri["cikis_kodu"] == 3 and veri["sonuc"] == "DENETLENEMEZ"
    assert veri["neden"]


# ── (14) Windows cp1254 konsolu ─────────────────────────────────────────────

@pytest.mark.parametrize("io_kodlama", ["cp1254", None])
def test_cli_cp1254_ortaminda_cokmez(tmp_path, io_kodlama):
    """Hedef ortam cp1254 konsoldur. İki koşul da `-X utf8` OLMADAN ve PYTHONUTF8=0 ile:
    (a) akış kodlaması cp1254'e zorlanmış (deponun `test_utf8_guard` deseni);
    (b) PYTHONIOENCODING hiç verilmemiş — akış kodlamasını yerel kod sayfası belirler
        (Türkçe Windows'ta cp1254). Çıktı '✗' / '→' gibi cp1254'te OLMAYAN karakter taşır;
    kurtaran ortam değişkeni değil betiğin kendi `__OA_UTF8_GUARD__` korumasıdır."""
    kok, taslak = _karma_kok(tmp_path)
    env = dict(os.environ)
    env["PYTHONUTF8"] = "0"
    env.pop("PYTHONIOENCODING", None)
    if io_kodlama:
        env["PYTHONIOENCODING"] = io_kodlama
    rc, out, err = _cli(["--taslak", taslak, "--kok", kok], tmp_path, env=env, utf8=False)
    assert "Traceback" not in err and "UnicodeEncodeError" not in err, err
    assert "UnicodeDecodeError" not in err, err
    assert rc == 1, out + err
    assert "KAYNAKTA-YOK" in out and "ALINTI SADAKAT DENETİMİ" in out
    assert "karar-dökümü.md" in out, "Türkçe adlı kaynak yolu bozulmadan basılmalı"


# ── (15) yan etki yok ───────────────────────────────────────────────────────

def _agac(kok):
    return sorted((str(p.relative_to(kok)), p.stat().st_size, p.stat().st_mtime_ns)
                  for p in kok.rglob("*") if p.is_file())


def test_yan_etki_yok_hicbir_dosya_yazilmaz(tmp_path):
    kok, taslak = _karma_kok(tmp_path)
    once = _agac(tmp_path)
    for ek in ([], ["--json"], ["--kaynak", str(kok)]):
        rc, out, err = _cli(["--taslak", taslak, "--kok", kok] + ek, tmp_path)
        # motor GERÇEKTEN koşmuş olmalı — koşmayan betik "dosya yazmadı" diye geçemez
        assert rc == 1 and "KAYNAKTA-YOK" in out, out + err
    assert _agac(tmp_path) == once, "motor dava köküne (ya da çalışma dizinine) dosya yazdı"


def test_motor_ag_alt_surec_dosya_yazimi_ve_sys_path_kullanmaz():
    """Statik kilit (AST): yalnız izinli stdlib; alt süreç/ağ yok; `open` yalnız okuma
    kipinde; dosya sistemi değiştiren `os.*` çağrısı yok; `sys.path`'e dokunulmaz."""
    kaynak = MOTOR.read_text(encoding="utf-8")
    agac = ast.parse(kaynak)
    izinli = {"argparse", "json", "os", "re", "sys", "unicodedata", "zipfile"}
    yazan = {"remove", "unlink", "rename", "replace", "makedirs", "mkdir", "rmdir",
             "removedirs", "truncate", "chmod", "utime", "symlink", "link", "system", "popen"}
    for d in ast.walk(agac):
        if isinstance(d, ast.Import):
            assert {a.name.split(".")[0] for a in d.names} <= izinli, ast.dump(d)
        elif isinstance(d, ast.ImportFrom):
            assert (d.module or "").split(".")[0] in izinli, ast.dump(d)
        elif isinstance(d, ast.Call):
            f = d.func
            if isinstance(f, ast.Name) and f.id == "open":
                kip = d.args[1] if len(d.args) > 1 else next(
                    (k.value for k in d.keywords if k.arg == "mode"), None)
                assert isinstance(kip, ast.Constant) and kip.value in ("rb", "r"), (
                    "open() yalnız okuma kipinde olmalı (satır %d)" % d.lineno)
            if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id == "os":
                assert f.attr not in yazan, "os.%s (satır %d)" % (f.attr, d.lineno)
        elif isinstance(d, ast.Attribute) and d.attr == "path":
            assert not (isinstance(d.value, ast.Name) and d.value.id in ("sys", "_sys")), (
                "sys.path'e dokunulmaz (satır %d)" % d.lineno)


def test_modul_yuklemesi_sys_path_i_degistirmez():
    once = list(sys.path)
    spec = importlib.util.spec_from_file_location("alinti_sadakat_yol_sinamasi", MOTOR)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert sys.path == once


def test_baslik_duzeni_guard_telif_ve_neden_var():
    src = MOTOR.read_text(encoding="utf-8")
    assert src.startswith("#!/usr/bin/env python3\n")
    assert "__OA_UTF8_GUARD__" in src and "5846 sayılı FSEK" in src and "NEDEN VAR" in src
    assert 'if __name__ == "__main__":' in src
