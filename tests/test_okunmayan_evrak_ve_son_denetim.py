# -*- coding: utf-8 -*-
"""Okunmayan evrak ve denetim uyarısı MODELE ulaşır; UYAP evrakı taşıyan klasör tanınır.

NEDEN VAR (2026-11-25 ölçümleri):
  1. 41 kurgusal evrakın 12'si okunmadı; bu bilgi yalnız alımın tek seferlik konsol çıktısında
     ve dizin satırlarında vardı. Durum özeti, her tur akan zincir durumu ve okuma listesi
     taşımıyordu (okuma listesi "0 kar. ⚠OCR" diyordu). Bağlam sıkışınca ya da yeni oturumda
     hiçbir şey modele "şu evrakı hiç okumadın" demiyordu.
  2. Oturum sonu ve yazım sonrası kancalarının denetim raporu düz metindir; bu bilgisayardaki
     146 kayıtlı ateşlemenin hiçbiri modele gitmemişti. Modele ulaştığı kanıtlı kanal her
     turda akan `additionalContext`tir: uyarı oradan taşınır.
  3. Kancalar klasörü yalnız `_oa` varsa ya da kökte `NNN_` adlı üç dosya varsa tanıyordu;
     UDF ve EYP taşıyan ama başka adlandırılmış klasörde yedi kanca da susuyordu.

Bu dosyadaki evrakın tamamı kurgusaldır.
"""
import datetime
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import time
import zipfile

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
INGEST = SKILLS / "oa-ingest" / "scripts" / "oa_ingest.py"
PIPELINE = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
OKUMA = SKILLS / "oa-pipeline" / "scripts" / "okuma_kapisi.py"


def _kos(betik, *args, cwd=None):
    return subprocess.run([sys.executable, str(betik), *map(str, args)], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", cwd=str(cwd) if cwd else None,
                          stdin=subprocess.DEVNULL)


def _modul(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _dosya(kok, okunmayan=True):
    """Üç okunur evrak (+ istenirse iki okunamayan) taşıyan, hattı açılmış kurgusal dosya."""
    for i in (1, 2, 3):
        (kok / f"00{i}_evrak.txt").write_text(f"kurgusal evrak {i}", encoding="utf-8")
    if okunmayan:
        (kok / "004_eposta.msg").write_bytes(b"\xd0\xcf\x11\xe0 kurgusal")
        (kok / "005_ses-kaydi.mp3").write_bytes(b"ID3\x03\x00")
    assert _kos(INGEST, kok, "--ocr", "kapali", "--isci", "1").returncode == 0
    assert _kos(PIPELINE, "--kok", kok, "--baslat", "kurgusal-gorunurluk").returncode == 0


def _prompt_baglami(kok):
    cp = _kos(PIPELINE, "--hook-prompt", "--kok", kok, cwd=kok)
    assert cp.returncode == 0
    if not cp.stdout.strip():
        return ""
    return json.loads(cp.stdout)["hookSpecificOutput"]["additionalContext"]


# ───────────────────────── 1) okunmayan evrak görünür ─────────────────────────

def test_durum_ozeti_okunmayan_evraki_ADIYLA_tasir(tmp_path):
    _dosya(tmp_path)
    _kos(PIPELINE, "--kok", tmp_path, "--denetle")           # DURUM.md'yi tazeler
    durum = (tmp_path / "_oa" / "DURUM.md").read_text(encoding="utf-8")
    assert "Okunmayan Evrak" in durum, "durum özeti okunmayan evrak için ayrı bölüm taşımalı"
    assert "004_eposta.msg" in durum and "005_ses-kaydi.mp3" in durum


def test_temiz_dosyada_okunmayan_evrak_bolumu_YOK(tmp_path):
    _dosya(tmp_path, okunmayan=False)
    _kos(PIPELINE, "--kok", tmp_path, "--denetle")
    assert "Okunmayan Evrak" not in (tmp_path / "_oa" / "DURUM.md").read_text(encoding="utf-8")


def test_zincir_durumu_okunmayan_evrak_sayisini_HER_TUR_tasir(tmp_path):
    _dosya(tmp_path)
    baglam = _prompt_baglami(tmp_path)
    assert "OKUNMAYAN: 2" in baglam, baglam


def test_temiz_dosyada_zincir_durumu_evrak_satiri_TASIMAZ(tmp_path):
    """Gürültü disiplini: söylenecek şey yokken satır eklenmez."""
    _dosya(tmp_path, okunmayan=False)
    assert "OKUNMAYAN" not in _prompt_baglami(tmp_path)


def test_okuma_listesi_okunmayan_evraki_OKUNMADI_diye_etiketler(tmp_path):
    _dosya(tmp_path)
    cp = _kos(OKUMA, "--kok", tmp_path)
    satir = next(s for s in cp.stdout.splitlines() if "eposta" in s)
    assert "OKUNMADI" in satir and "004_eposta.msg" in satir, satir
    assert "OCR" not in satir, "okunmayan evrak 'OCR' etiketiyle boş okuma gibi gösterilmemeli"


def test_dizin_okunmayan_evrakin_KAYNAK_adini_tasir(tmp_path):
    """Dizin satırında dosyanın adı ve uzantısı yoksa model hangi dosyanın okunmadığını bilemez."""
    _dosya(tmp_path)
    index = (tmp_path / "_oa" / "metin" / "00-INDEX.md").read_text(encoding="utf-8")
    assert "004_eposta.msg" in index and "005_ses-kaydi.mp3" in index


def test_okunmayan_yontem_listesi_UC_motorda_AYNI():
    ing = _modul(INGEST, "_ing_gorunurluk")
    assert _modul(PIPELINE, "_pk_gorunurluk").OKUNMAYAN_YONTEMLER == ing.OKUNMAYAN_YONTEMLER
    assert _modul(OKUMA, "_ok_gorunurluk").OKUNMAYAN_YONTEMLER == ing.OKUNMAYAN_YONTEMLER


# ───────────────────────── 2) denetim uyarısı sonraki turda modele gider ─────────────────────────

def _udf(yol):
    with zipfile.ZipFile(yol, "w") as zf:
        zf.writestr("content.xml", "<template><content><![CDATA[kurgusal]]></content></template>")


def test_son_denetim_uyarisi_sonraki_turda_modele_tasinir(tmp_path):
    _dosya(tmp_path, okunmayan=False)
    _udf(tmp_path / "elden-uretilmis.udf")                  # makbuzsuz UDF → denetim uyarısı
    cp = _kos(PIPELINE, "--hook-denetle", "--kok", tmp_path, cwd=tmp_path)
    assert "makbuzsuz UDF" in cp.stdout, "sınamanın ön koşulu: oturum sonu denetimi uyarı üretmeli"
    baglam = _prompt_baglami(tmp_path)
    assert "SON DENETİM" in baglam and "makbuzsuz UDF" in baglam, baglam
    assert "DURUM.md" in baglam, "ayrıntının nerede olduğu söylenmeli"


def test_uyarisiz_denetimde_son_denetim_blogu_YOK(tmp_path):
    _dosya(tmp_path, okunmayan=False)
    _kos(PIPELINE, "--hook-denetle", "--kok", tmp_path, cwd=tmp_path)
    assert "SON DENETİM" not in _prompt_baglami(tmp_path)


def test_uyari_giderilince_son_denetim_blogu_KALKAR(tmp_path):
    _dosya(tmp_path, okunmayan=False)
    _udf(tmp_path / "elden-uretilmis.udf")
    _kos(PIPELINE, "--hook-denetle", "--kok", tmp_path, cwd=tmp_path)
    assert "SON DENETİM" in _prompt_baglami(tmp_path)
    (tmp_path / "elden-uretilmis.udf").unlink()
    _kos(PIPELINE, "--hook-denetle", "--kok", tmp_path, cwd=tmp_path)
    time.sleep(1.2)                                           # aynı saniye kısa devresi
    assert "SON DENETİM" not in _prompt_baglami(tmp_path)


# ───────────────────────── 3) dava klasörü tanıma ─────────────────────────

def test_uyap_evraki_tasiyan_klasor_dava_klasoru_SAYILIR(tmp_path):
    _udf(tmp_path / "Dava dilekçesi.udf")
    _udf(tmp_path / "Cevap dilekçesi.udf")
    (tmp_path / "Ek-1 sözleşme.pdf").write_bytes(b"%PDF-1.4 kurgusal")
    pk = _modul(PIPELINE, "_pk_klasor")
    assert pk._dosya_klasoru_mu(str(tmp_path)) is True
    assert "DEVİR YÜKÜMLÜLÜĞÜ" in _prompt_baglami(tmp_path), \
        "hat açılmamış dava klasöründe devir hatırlatması akmalı"


def test_uyap_paketi_tasiyan_klasor_dava_klasoru_SAYILIR(tmp_path):
    for ad in ("gelen-1.eyp", "gelen-2.EYP"):
        with zipfile.ZipFile(tmp_path / ad, "w") as zf:
            zf.writestr("a.txt", "kurgusal")
    assert _modul(PIPELINE, "_pk_klasor2")._dosya_klasoru_mu(str(tmp_path)) is True


def test_tek_udf_ya_da_siradan_belge_klasoru_dava_klasoru_SAYILMAZ(tmp_path):
    """Yanlış-pozitif disiplini: masaüstünde tek bir UDF ya da birkaç PDF devir metnini tetiklemez."""
    _udf(tmp_path / "tek.udf")
    for ad in ("rapor.pdf", "notlar.txt", "tablo.xlsx"):
        (tmp_path / ad).write_bytes(b"kurgusal")
    pk = _modul(PIPELINE, "_pk_klasor3")
    assert pk._dosya_klasoru_mu(str(tmp_path)) is False
    assert _prompt_baglami(tmp_path) == ""


def test_ust_klasordeki_udf_yigini_altindaki_dosyayi_dava_kokune_BAGLAMAZ(tmp_path):
    """İndirilenler ya da geçici dizin gibi bir yığın, altındaki her dosyanın "dava kökü" olamaz:
    UYAP uzantısı imzası yalnız oturumun açıldığı klasöre uygulanır, yukarı doğru aramaya değil."""
    for i in range(3):
        _udf(tmp_path / f"yigin-{i}.udf")
    alt = tmp_path / "baska-is"
    alt.mkdir()
    (alt / "notlar.txt").write_text("kurgusal", encoding="utf-8")
    pk = _modul(PIPELINE, "_pk_klasor4")
    assert pk._dosya_klasoru_mu(str(tmp_path)) is True          # oturum burada açılırsa tanınır
    assert pk._dava_koku_yukari_ara(str(alt / "notlar.txt")) is None


def _eskit(yol, saniye=3600):
    """Değişiklik zamanını geçmişe alır: gelen evrak hat açılmadan önce klasördedir. Uyku yerine
    zaman damgası kullanılır ki sınama saniye çözünürlüklü açılış damgasıyla yarışmasın."""
    t = time.time() - saniye
    os.utime(yol, (t, t))


def test_gelen_udf_evraki_makbuzsuz_URETIM_diye_uyarilmaz(tmp_path):
    """Kökteki GELEN UDF evrakı (künyede kayıtlı, hat açılmadan önce klasörde) sistemin ürettiği
    bir UDF değildir. Uyarı artık her tur modele taşındığı için yanlış alarm gelen evrakı ürün
    sandırır ve "teslim zincirini koş" der."""
    for i in (1, 2, 3):
        (tmp_path / f"00{i}_evrak.txt").write_text(f"kurgusal evrak {i}", encoding="utf-8")
    _udf(tmp_path / "004_durusma-zapti.udf")                # gelen evrak: alımdan ÖNCE klasörde
    _eskit(tmp_path / "004_durusma-zapti.udf")
    assert _kos(INGEST, tmp_path, "--ocr", "kapali", "--isci", "1").returncode == 0
    assert _kos(PIPELINE, "--kok", tmp_path, "--baslat", "kurgusal-gelen-udf").returncode == 0
    cp = _kos(PIPELINE, "--hook-denetle", "--kok", tmp_path, cwd=tmp_path)
    assert "makbuzsuz UDF" not in cp.stdout, cp.stdout
    assert "SON DENETİM" not in _prompt_baglami(tmp_path)


def test_hat_acikken_koke_giren_udf_yeniden_alimla_AKLANMAZ(tmp_path):
    """Ölçüldü (2026-11-27): yalnız künye kaydına bakan süzgeç, hat açıkken elle üretilip kökte
    bırakılan UDF'i alım yeniden koşulunca "gelen evrak" sayıyor, uyarı sessizce düşüyordu. Künye
    bayat kapısı kökteki mühürsüz dosya için alımı yenilemeyi de önerdiğinden yol açıktı. Hat
    açılışından sonra köke giren UDF künyeye girse de aday kalır."""
    _dosya(tmp_path, okunmayan=False)
    _udf(tmp_path / "elden-uretilmis.udf")                  # hat açıldıktan SONRA, makbuzsuz
    assert _kos(INGEST, tmp_path, "--ocr", "kapali", "--isci", "1").returncode == 0   # alım yeniden
    kunye = json.loads((tmp_path / "_oa" / "metin" / "00-kunye.json").read_text(encoding="utf-8"))
    assert any(str(k.get("kaynak", "")).endswith("elden-uretilmis.udf") for k in kunye["kayitlar"]), \
        "sınamanın ön koşulu: yeniden alım dosyayı künyeye evrak diye yazmalı"
    cp = _kos(PIPELINE, "--hook-denetle", "--kok", tmp_path, cwd=tmp_path)
    assert "makbuzsuz UDF" in cp.stdout, cp.stdout
    assert "makbuzsuz UDF" in _prompt_baglami(tmp_path)


def test_acilis_damgasi_berabere_ya_da_okunamazsa_udf_ADAY_KALIR(tmp_path):
    """Fail-closed: açılış damgası saniye çözünürlüklüdür. Beraberlikte, okunamayan damgada ve
    açılış hiç bilinmiyorken süzgeç "gelen evrak" demez; yalnız kesin önce gelen evrak sayılır."""
    _udf(tmp_path / "004_zabit.udf")
    assert _kos(INGEST, tmp_path, "--ocr", "kapali", "--isci", "1").returncode == 0
    t = int(time.time()) - 600
    os.utime(tmp_path / "004_zabit.udf", (t, t))
    berabere = datetime.datetime.fromtimestamp(t).isoformat(timespec="seconds")
    sonra = datetime.datetime.fromtimestamp(t + 1).isoformat(timespec="seconds")
    pk = _modul(PIPELINE, "_pk_berabere")
    kok = str(tmp_path)
    assert pk._udf_makbuzsuz_uyarisi(kok, hat_acilis=berabere), "beraberlik: aday kalmalı"
    assert pk._udf_makbuzsuz_uyarisi(kok, hat_acilis="bozuk-damga"), "okunamayan damga: aday kalmalı"
    assert pk._udf_makbuzsuz_uyarisi(kok), "açılış bilinmiyor: aday kalmalı"
    assert pk._udf_makbuzsuz_uyarisi(kok, hat_acilis=sonra) is None, "kesin önce: gelen evrak"
