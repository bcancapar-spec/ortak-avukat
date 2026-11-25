# -*- coding: utf-8 -*-
"""KURGUSAL DAVA PROVASI — gerçek motorlar, uydurma dosya, uçtan uca.

NEDEN VAR: süitin testleri motorları tek tek ve sentetik girdilerle sınıyordu; motorların bir
dava dosyasında ARKA ARKAYA çalıştığını gösteren bir prova yoktu ve saha sınamaları gerçek
evrakla yapıldığı için kamuya yazılamıyordu. `tests/kurgusal-dava/` tamamen uydurma bir
dosyadır (müvekkil: davalı kiracı; dava şartı itirazı, zamanaşımı def'i ve ödeme def'i). Bu test deterministik
motorları o dosyanın geçici bir kopyasında zincirleme koşturur ve iki şeyi kilitler:
  · DOĞRU taslak zincirden geçer (alıntılar kaynaktan kurulur, sadakat denetimi temiz, avukat
    cetveliyle uyumlu, süre deftere işlenir ve açılış bağlamında görünür).
  · KUSURLU taslaktaki EKİLMİŞ kusurlar yakalanır (değiştirilmiş alıntı, ileri sürülmemiş
    dava şartı itirazı ve zamanaşımı def'i, borç ikrarı, eksik vekalet ücreti istemi).
Modelin yaptığı işi (muhakeme, yazım) bu test ÖLÇMEZ; yalnız motor zincirinin sürümler arası
gerilemesini görür. Ölçüt cetveli depoda TASLAK durur: cetveli avukat yazar. Test, cetvelin
onaylanmış hâlini yalnız geçici kopyada, mekanizmayı sınamak için kurar.
"""
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
DOSYA = REPO / "tests" / "kurgusal-dava"
SK = REPO / "plugins" / "ortak-avukat" / "skills"
KONTROL, SURE, VAKIA, SOZLESME = (SK / "oa-kontrol" / "scripts", SK / "oa-sure" / "scripts",
                                  SK / "oa-vakia" / "scripts", SK / "oa-sozlesme" / "scripts")
PIPELINE = SK / "oa-pipeline" / "scripts"


def _kos(betik, args, cwd, stdin=""):
    ortam = dict(os.environ)
    ortam.pop("CLAUDE_PROJECT_DIR", None)
    cp = subprocess.run([sys.executable, "-X", "utf8", str(betik)] + [str(a) for a in args],
                        capture_output=True, text=True, encoding="utf-8", errors="replace",
                        cwd=str(cwd), env=ortam, input=stdin, timeout=180)
    return cp.returncode, cp.stdout or "", cp.stderr or ""


@pytest.fixture(scope="module")
def dava(tmp_path_factory):
    """Kurgusal dosyanın geçici kopyası: hafıza kurulmuş, emsal dökümü yerine konmuş."""
    kok = tmp_path_factory.mktemp("prova") / "kurgusal-dava"
    shutil.copytree(DOSYA, kok)
    kod, out, err = _kos(PIPELINE / "oa_hafiza.py", ["init", "--dosya", "Kurgusal Prova", "--kok", kok], kok)
    assert kod == 0, out + err
    dokum = kok / "_oa" / "teyit" / "dokum"
    dokum.mkdir(parents=True, exist_ok=True)
    shutil.copy(kok / "emsal" / "karar-kurgusal.md", dokum / "karar-kurgusal.md")
    kod, out, err = _kos(KONTROL / "alinti_kur.py",
                         ["--yerlestir", "--kok", kok, "--taslak", kok / "prova" / "taslak-isaretli.md",
                          "--cikti", kok / "prova" / "taslak.md"], kok)
    assert kod == 0, out + err
    cetvel = json.loads((kok / "prova" / "OLCUT-CETVELI-TASLAK.json").read_text(encoding="utf-8"))
    cetvel["yazan"] = "avukat"          # yalnız geçici kopyada: mekanizmayı sınamak için
    cetvel.pop("taslak")
    (kok / "prova" / "cetvel-onayli.json").write_text(json.dumps(cetvel, ensure_ascii=False),
                                                     encoding="utf-8")
    return kok


# ── dosyanın kendisi ────────────────────────────────────────────────────────
def test_depodaki_dosya_KURGUSAL_isaretli_ve_calisma_evraksiz():
    assert (DOSYA / "KURGUSAL-DOSYA.md").is_file()
    assert not (DOSYA / "_oa").exists(), "motorlar depodaki klasörün içinde koşturulmaz"
    assert len(list(DOSYA.glob("[0-9][0-9][0-9]_*"))) >= 3, "UYAP sıra adlı evrak (dava klasörü imzası)"


def test_dosyada_gercek_kisi_verisi_izi_YOK():
    for yol in DOSYA.rglob("*"):
        if yol.is_file():
            metin = yol.read_text(encoding="utf-8")
            assert not re.search(r"\d{11}", metin), "11 haneli sayı (kimlik no izi): %s" % yol.name
            assert "@" not in metin, "e-posta izi: %s" % yol.name
            for yil in re.findall(r"\b(?:19|20)\d\d\b", metin):
                assert 2090 <= int(yil) <= 2099, "gerçek yıl izlenimi (%s): %s" % (yil, yol.name)


def test_cetvel_depoda_TASLAKTIR_ve_sonuc_URETMEZ(dava):
    kod, out, err = _kos(KONTROL / "olcut_cetveli.py",
                         ["--kok", dava, "--cetvel", dava / "prova" / "OLCUT-CETVELI-TASLAK.json",
                          "--cikti", dava / "prova" / "taslak.md"], dava)
    assert kod == 3 and "AVUKAT" in out + err and "UYUYOR" not in out


# ── süre: hesap → defter → nöbet → açılış bağlamı ───────────────────────────
def test_cevap_suresi_hesaplanir_deftere_islenir_ve_acilista_gorunur(dava):
    kod, out, err = _kos(SURE / "hesapla_sure.py",
                         ["--kural", "hmk_cevap_basit", "--teblig", "2099-03-02", "--kok", dava,
                          "--aciklama", "kurgusal cevap dilekçesi"], dava)
    assert kod == 0, out + err
    assert "2099-03-16" in out and "OTOMATİK İŞLENDİ" in out
    defter = json.loads((dava / "_oa" / "sureler.json").read_text(encoding="utf-8"))
    assert [f["son_gun"] for f in defter["flagler"]] == ["2099-03-16"]
    kod, out, err = _kos(SURE / "sure_nobetci.py", ["--kok", dava], dava)
    assert kod == 0 and "2099-03-16" in out
    kod, out, err = _kos(PIPELINE / "pipeline_kayit.py", ["--hook-acilis", "--kok", dava], dava)
    assert kod == 0
    baglam = json.loads(out)["hookSpecificOutput"]["additionalContext"]
    assert "SÜRE NÖBETİ" in baglam


# ── olgu: vakıa matrisi → kronoloji çizelgesi ───────────────────────────────
def test_vakia_matrisi_butun_ve_kronoloji_cizelgesi_delile_bagli(dava):
    vakia = dava / "prova" / "vakia.json"
    kod, out, err = _kos(VAKIA / "vakia_matris.py", ["--dogrula", vakia], dava)
    assert kod == 0 and "TAMAM" in out, out + err
    kod, out, err = _kos(VAKIA / "kronoloji_cizelge.py", ["--vakia", vakia], dava)
    assert kod == 0, err
    satirlar = [s for s in out.splitlines() if s.startswith("|")][2:]
    assert [s.split(" | ")[1] for s in satirlar] == ["01.01.2093", "05.06.2093", "05.06.2098", "10.01.2099"]
    assert "Ek-2 banka dekontu" in out
    assert "itiraz etti" not in out and "O5" in err, "iddiayı desteklemeyen olay dış çizelgeye girmez"


# ── alıntı: kaynaktan kur → sadakat denetimi ────────────────────────────────
def test_dogru_taslakta_alintilar_kaynaktan_kurulur_ve_BIREBIR(dava):
    taslak = (dava / "prova" / "taslak.md").read_text(encoding="utf-8")
    assert "{{ALINTI" not in taslak
    assert '"Dönemsel edim niteliğindeki kira alacağında zamanaşımı, her bir dönem bakımından o ' \
           'dönemin muaccel olduğu tarihten itibaren ayrı ayrı işlemeye başlar."' in taslak
    assert "hâkim bu belgeyi" in taslak, "alıntıda şapka kaynaktaki gibi kalır"
    kod, out, err = _kos(KONTROL / "alinti_sadakat.py", ["--taslak", dava / "prova" / "taslak.md", "--kok", dava], dava)
    assert kod == 0 and "BIREBIR" in out, out + err


def test_isaretli_taslak_ve_kusurlu_taslak_sadakat_denetiminden_GECEMEZ(dava):
    kod, out, _ = _kos(KONTROL / "alinti_sadakat.py",
                       ["--taslak", dava / "prova" / "taslak-isaretli.md", "--kok", dava], dava)
    assert kod == 1 and "YERLEŞTİRİLMEMİŞ" in out
    kod, out, _ = _kos(KONTROL / "alinti_sadakat.py",
                       ["--taslak", dava / "prova" / "taslak-kusurlu.md", "--kok", dava], dava)
    assert kod == 1 and "KAYNAKTA-YOK" in out and "karar-kurgusal.md" in out


# ── avukat cetveli (yalnız geçici kopyada onaylı) ───────────────────────────
def _cetvel(dava, taslak):
    kod, out, err = _kos(KONTROL / "olcut_cetveli.py",
                         ["--kok", dava, "--cetvel", dava / "prova" / "cetvel-onayli.json",
                          "--cikti", dava / "prova" / taslak, "--json"], dava)
    return kod, {o["id"]: o["uyum"] for o in json.loads(out)["olcutler"]}


def test_dogru_taslak_avukat_cetveliyle_UYUMLU(dava):
    kod, uyum = _cetvel(dava, "taslak.md")
    assert kod == 0 and all(uyum.values()) and len(uyum) == 6


def test_kusurlu_taslakta_EKILMIS_kusurlar_cetvelde_gorunur(dava):
    kod, uyum = _cetvel(dava, "taslak-kusurlu.md")
    assert kod == 1
    assert uyum == {"Ö1": False,    # zamanaşımı def'i ileri sürülmemiş
                    "Ö2": True,     # ödeme def'i dekonta bağlı
                    "Ö3": False,    # vekalet ücreti istenmemiş
                    "Ö4": False,    # borç ikrarı var
                    "Ö5": False,    # muacceliyet tarihi olaylar bölümünde yok
                    "Ö6": False}    # dava şartı (arabuluculuk) itirazı ileri sürülmemiş


# ── sözleşme: metin denetimi → izli değişiklik ──────────────────────────────
def test_sozlesme_metni_denetimi_ve_bozuk_atif(dava):
    sozlesme = dava / "002_Kira_Sozlesmesi.md"
    kod, out, err = _kos(SOZLESME / "sozlesme_metin_denetim.py", ["--girdi", sozlesme], dava)
    assert kod == 0 and "2 tanımlı terim" in out and "4 madde" in out, out + err
    bozuk = dava / "prova" / "sozlesme-bozuk.md"
    bozuk.write_text(sozlesme.read_text(encoding="utf-8").replace("Madde 3 hükümleri", "Madde 7 hükümleri"),
                     encoding="utf-8")
    kod, out, _ = _kos(SOZLESME / "sozlesme_metin_denetim.py", ["--girdi", bozuk], dava)
    assert kod == 1 and "OLMAYAN MADDEYE ATIF" in out


def test_revize_izli_degisiklik_olarak_cikar(dava):
    cikti = dava / "prova" / "sozlesme-izli.docx"
    kod, _out, err = _kos(SOZLESME / "izli_degisiklik.py",
                          ["--eski", dava / "002_Kira_Sozlesmesi.md", "--yeni",
                           dava / "prova" / "sozlesme-revize.md", "--cikti", cikti,
                           "--tarih", "2099-03-05T10:00:00Z"], dava)
    assert kod == 0 and cikti.is_file(), err
    assert "1 değişti" in err and "2 eklendi" in err, err
