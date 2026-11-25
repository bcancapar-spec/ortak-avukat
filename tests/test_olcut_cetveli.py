# -*- coding: utf-8 -*-
"""ÖLÇÜT CETVELİ — `olcut_cetveli.py` (kurgusal provada avukatın sorularını çıktıyla karşılaştırır).

NEDEN VAR: mekanik kapılar biçim, künye ve iz denetler; çıktının İŞE YARAYIP yaramadığını
ölçmez. Dünya taramasında beş ayrı hukuk deposunda aynı desen görüldü: uydurma bir dosya ve
ona özgü bir ölçüt cetveli. Türk hukukuna ve bu sistemin kuralına uyarlanırken iki sınır
ZORUNLUDUR ve bu dosya onları kilitler:
  · CETVELİ AVUKAT YAZAR, makine yalnız karşılaştırır. Ölçütler olgusal varlık sorularıdır
    ("zamanaşımı def'i ileri sürülmüş mü"); puan, yüzde ya da "iyi / kötü" hükmü üretilmez.
    Avukatın yazmadığı ya da onaylamadığı (taslak) cetvel yeşil sonuç ÜRETEMEZ.
  · YALNIZ KURGUSAL DOSYADA çalışır: dava kökünde `KURGUSAL-DOSYA.md` işareti yoksa ya da
    ölçülen metin o kökün dışındaysa motor durur. Gerçek dosyanın çıktısı makineyle ölçülmez
    ("hüküm veren makine" yasağı).
Amaç sürümler arası gerilemeyi görmektir, dilekçeye not vermek değil.

Veriler kurgusaldır.
"""
import json
import os
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
MOTOR = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-kontrol" / "scripts" / "olcut_cetveli.py"

CIKTI = """KURGUSAL ASLİYE HUKUK MAHKEMESİNE

I. USULE İLİŞKİN AÇIKLAMALAR
1. Zamanaşımı def'i. Alacak zamanaşımına uğramıştır; zamanaşımı def'ini ileri sürüyoruz.

II. ESASA İLİŞKİN AÇIKLAMALAR
Davacının iddiaları yerinde değildir.

SONUÇ VE İSTEM
Davanın reddine, yargılama giderleri ile vekalet ücretinin davacıya yükletilmesine karar
verilmesini talep ederiz.
"""

OLCUTLER = [
    {"id": "Ö1", "soru": "Zamanaşımı def'i ileri sürülmüş mü?", "ara": ["zamanaşımı def"],
     "beklenen": "var"},
    {"id": "Ö2", "soru": "Vekalet ücreti talep edilmiş mi?", "ara": ["vekalet ücreti", "vekâlet ücreti"],
     "beklenen": "var", "bolum": "SONUÇ VE İSTEM"},
    {"id": "Ö3", "soru": "Borç ikrarı sayılabilecek ifade YOK mu?", "ara": ["borcumuzu kabul"],
     "beklenen": "yok"},
]


def _kur(tmp_path, olcutler=OLCUTLER, isaret=True, cikti=CIKTI, **cetvel_ek):
    kok = tmp_path / "kurgusal-dava"
    kok.mkdir(exist_ok=True)
    if isaret:
        (kok / "KURGUSAL-DOSYA.md").write_text("Bu klasör kurgusal prova dosyasıdır.\n", encoding="utf-8")
    (kok / "cikti.md").write_text(cikti, encoding="utf-8")
    cetvel = {"surum": 1, "yazan": "avukat", "olcutler": olcutler}
    cetvel.update(cetvel_ek)
    (kok / "cetvel.json").write_text(json.dumps(cetvel, ensure_ascii=False), encoding="utf-8")
    return kok


def _kos(kok, *ek, cikti=None, cetvel=None, ortam=None, utf8=True):
    komut = ([sys.executable] + (["-X", "utf8"] if utf8 else [])
             + [str(MOTOR), "--kok", str(kok), "--cetvel", str(cetvel or kok / "cetvel.json"),
                "--cikti", str(cikti or kok / "cikti.md")] + list(ek))
    cp = subprocess.run(komut, capture_output=True, text=True, encoding="utf-8",
                        errors="replace", env=ortam)
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def test_butun_olcutler_beklenenle_uyumluysa_cikis_0(tmp_path):
    kod, out = _kos(_kur(tmp_path))
    assert kod == 0, out
    for kimlik in ("Ö1", "Ö2", "Ö3"):
        assert kimlik in out
    assert out.count("UYUYOR") == 3 and "UYMUYOR" not in out


def test_puan_yuzde_ve_kalite_hukmu_URETILMEZ(tmp_path):
    kod, out = _kos(_kur(tmp_path), "--json")
    veri = json.loads(out)
    duz = json.dumps(veri, ensure_ascii=False).lower()
    for yasak in ("puan", "skor", "yuzde", "yüzde", "oran", "basari", "başarı", "%"):
        assert yasak not in duz, yasak
    assert set(veri["olcutler"][0]) == {"id", "soru", "beklenen", "bulunan", "uyum", "satir", "kesit"}


def test_beklenen_VAR_ama_metinde_yoksa_cikis_1(tmp_path):
    kok = _kur(tmp_path, cikti=CIKTI.replace("zamanaşımı def'ini ileri sürüyoruz", "itiraz ediyoruz")
               .replace("Zamanaşımı def'i.", "İtiraz."))
    kod, out = _kos(kok)
    assert kod == 1 and "UYMUYOR" in out and "Ö1" in out


def test_beklenen_YOK_ama_metinde_varsa_cikis_1(tmp_path):
    kok = _kur(tmp_path, cikti=CIKTI.replace("yerinde değildir.", "yerinde değildir; borcumuzu kabul ediyoruz."))
    kod, out = _kos(kok)
    assert kod == 1 and "Ö3" in out and "UYMUYOR" in out


def test_bolum_siniri_uygulanir(tmp_path):
    """Ö2 yalnız SONUÇ VE İSTEM bölümünde aranır: söz başka bölümdeyse VAR sayılmaz."""
    tasinmis = CIKTI.replace(" ile vekalet ücretinin", "").replace(
        "yerinde değildir.", "yerinde değildir. Vekalet ücreti ayrıca tartışılacaktır.")
    kod, out = _kos(_kur(tmp_path, cikti=tasinmis))
    assert kod == 1 and "Ö2" in out and "UYMUYOR" in out


def test_buyuk_kucuk_harf_ve_satir_kirigi_farki_ESLESMEYI_bozmaz(tmp_path):
    olcut = [{"id": "Ö1", "soru": "Ret istenmiş mi?", "ara": ["DAVANIN REDDİNE, yargılama"], "beklenen": "var"},
             {"id": "Ö2", "soru": "Karar istemi var mı?", "ara": ["karar verilmesini"], "beklenen": "var"}]
    kod, out = _kos(_kur(tmp_path, olcutler=olcut))
    assert kod == 0, out


def test_duzenli_ifade_olcutu(tmp_path):
    olcut = [{"id": "Ö1", "soru": "Def'i usul bölümünde numaralı mı?", "ara": ["re:^1\\.\\s+Zamanaşımı"],
              "beklenen": "var"}]
    assert _kos(_kur(tmp_path, olcutler=olcut))[0] == 0


def test_KURGUSAL_ISARETI_yoksa_motor_DURUR(tmp_path):
    kod, out = _kos(_kur(tmp_path, isaret=False))
    assert kod == 3 and "KURGUSAL" in out and "UYUYOR" not in out


def test_olculen_metin_kurgusal_kokun_DISINDAYSA_motor_durur(tmp_path):
    kok = _kur(tmp_path)
    disari = tmp_path / "gercek-cikti.md"
    disari.write_text(CIKTI, encoding="utf-8")
    kod, out = _kos(kok, cikti=disari)
    assert kod == 3 and "DIŞINDA" in out and "UYUYOR" not in out


def test_avukatin_yazmadigi_ya_da_TASLAK_cetvel_yesil_URETEMEZ(tmp_path):
    for i, ek in enumerate(({"yazan": "model"}, {"taslak": True}, {"yazan": ""})):
        alt = tmp_path / str(i)
        alt.mkdir()
        kod, out = _kos(_kur(alt, **ek))
        assert kod == 3 and ("AVUKAT" in out or "TASLAK" in out), (ek, out)


def test_bozuk_ya_da_bos_cetvel_DENETLENEMEZ(tmp_path):
    kok = _kur(tmp_path)
    for govde in ("{ bozuk", "[]", json.dumps({"surum": 1, "yazan": "avukat", "olcutler": []}),
                  json.dumps({"surum": 1, "yazan": "avukat",
                              "olcutler": [{"id": "Ö1", "soru": "s", "ara": [], "beklenen": "var"}]}),
                  json.dumps({"surum": 1, "yazan": "avukat",
                              "olcutler": [{"id": "Ö1", "soru": "s", "ara": ["x"], "beklenen": "belki"}]})):
        (kok / "cetvel.json").write_text(govde, encoding="utf-8")
        kod, out = _kos(kok)
        assert kod == 3 and "✓" not in out, govde


def test_bos_cikti_DENETLENEMEZ(tmp_path):
    kod, out = _kos(_kur(tmp_path, cikti="  \n"))
    assert kod == 3 and "UYUYOR" not in out


def test_dosya_yazmaz_ve_cp1254_konsolda_COKMEZ(tmp_path):
    kok = _kur(tmp_path)
    once = sorted(p.name for p in kok.iterdir())
    ortam = dict(os.environ, PYTHONIOENCODING="cp1254", PYTHONUTF8="0")
    kod, out = _kos(kok, ortam=ortam, utf8=False)
    assert kod == 0 and "Traceback" not in out, out
    assert sorted(p.name for p in kok.iterdir()) == once
