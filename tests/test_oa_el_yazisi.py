# -*- coding: utf-8 -*-
"""2026-12-25 avukat kararı — `oa-el-yazisi` (el yazısı ve zor taranmış evrakı yerelde okuma) aileye girer.

NEDEN VAR: `oa-ingest` basılı ve taranmış evrakı okur; el yazısında Tesseract boş ya da çöp döner ve sayfa
"GÖRSEL İNCELEME" sınıfında kalırdı. Bu parça o sayfaları yerel bir görme-dil modeline okutur. Böyle bir model
okuyamadığı yeri AKICI biçimde uydurabilir; bu yüzden kilitlenen şey yalnız "çalışıyor" değil, dürüstlüktür:
  - her sayfa iki ayrı boyutta İKİ KEZ okunur; iki okumanın ayrıldığı yer metinde `[?bu veya şu?]` ile görünür;
  - iki okuma büyük ölçüde ayrılıyorsa sayfa okunmuş sayılmaz; çıktı daima TASLAK damgalıdır;
  - kendini tekrar eden (döngüye giren) ve yarıda kesilen sayfa "okundu" sayılmaz;
  - hiçbir görüntü bilgisayardan çıkmaz: betik ağ kitaplığı taşımaz (anayasa m.0 nöbetçisi), motor ağ kapalı kipte koşar;
  - betik hiçbir şey indirmez: komutu yazar, inen dosyayı sabit SHA-256 ile doğrular, tutmayanı kullanmaz;
  - asıl evrak salt okunurdur; dava kökünde üretim `_oa/` altına gider.
Ağsız: model yerine bu dosyadaki küçük taklit motor (ayrı süreç) konuşur.
"""
import hashlib
import importlib.util
import io
import json
import os
import pathlib
import subprocess
import sys
import zipfile

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
EKLENTI = REPO / "plugins" / "ortak-avukat"
SKILLS = EKLENTI / "skills"
PARCA = SKILLS / "oa-el-yazisi"
SKILL = PARCA / "SKILL.md"
BETIK = PARCA / "scripts" / "el_yazisi.py"
AILE_DOGRULA = SKILLS / "oa-usta" / "scripts" / "aile_dogrula.py"


def _yukle(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _oku(p):
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


@pytest.fixture()
def ey(tmp_path, monkeypatch):
    monkeypatch.setenv("OA_EL_YAZISI_DIZIN", str(tmp_path / "kurulum"))
    return _yukle(BETIK, "_ey_test")


# ── iki okumanın karşılaştırılması: ayrılan yer görünür ─────────────────────────────────

def test_iki_okumanin_ayrildigi_kelime_iki_olasilikla_gosterilir(ey):
    metin, supheli, toplam = ey.karsilastir("Tanık Mehmet geldi.", "Tanık Ahmet geldi.")
    assert metin == "Tanık [?Mehmet veya Ahmet?] geldi."
    assert (supheli, toplam) == (1, 3)


def test_olumsuzluk_ve_tarih_farki_gorunur(ey):
    metin, supheli, _ = ey.karsilastir("İmzayı kabul ediyorum, 12.03.2024", "İmzayı kabul etmiyorum, 12.08.2024")
    assert metin == "İmzayı kabul [?ediyorum veya etmiyorum?], [?12.03.2024 veya 12.08.2024?]" and supheli == 2


def test_yalniz_bir_okumada_olan_kelime_de_isaretlenir(ey):
    assert ey.karsilastir("borcu ödedi", "borcu ödedi değil")[0] == "borcu ödedi [?(yok) veya değil?]"
    assert ey.karsilastir("borcu hiç ödemedi", "borcu ödemedi")[0] == "borcu [?hiç veya (yok)?] ödemedi"


def test_bicim_farki_supheli_sayilmaz(ey):
    """Satır sonu, noktalama, kalın yazı ve tablo etiketi okuma farkı değildir; Türkçe büyük-küçük harf de değil."""
    a, b = "## TUTANAK\n\n**Tanık** dinlendi.", "Tutanak\nTanık dinlendi"
    assert ey.karsilastir(a, b) == (a, 0, 3)
    assert ey.karsilastir("<td>para</td>", "| para |") == ("<td>para</td>", 0, 1)


# # ── model kusurları okundu sayılmaz ─────────────────────────────────────────────────────

def test_tekrar_dongusu_yakalanir(ey):
    assert ey.tekrar_dongusu("davacı vekili beyan etti. " * 12)
    assert not ey.tekrar_dongusu("Davacı vekili söz aldı. Dava dilekçesini tekrar etti. Tanıkların dinlenmesini istedi. " * 2)


def test_ayni_satirlardan_olusan_kisa_tablo_dongu_degildir(ey):
    assert not ey.tekrar_dongusu("\n".join("<tr><td>%d</td><td>Evrak</td></tr>" % i for i in range(9)))


# ── kurulum: açık komut, sabit özet ─────────────────────────────────────────────────────

def test_indirilecek_her_dosya_sabit_surum_ve_ozet_tasir(ey):
    for d in ey.model_dosyalari() + [m for m in ey.MOTORLAR.values()]:
        assert len(d["sha256"]) == 64 and int(d["sha256"], 16) and d["boyut"] > 1_000_000, d
        assert d["adres"].startswith(("https://huggingface.co/", "https://github.com/ggml-org/llama.cpp/releases/download/"))
        assert "/main/" not in d["adres"] and "/latest/" not in d["adres"], "kayan sürüm indirilemez"


def test_arsiv_disina_yazan_paket_acilmaz(ey, tmp_path):
    z = tmp_path / "kotu.zip"
    with zipfile.ZipFile(z, "w") as f:
        f.writestr("../disari.txt", "x")
    with pytest.raises(ey.ElYazisiHatasi):
        ey.arsiv_ac(z, tmp_path / "ac")
    assert not (tmp_path / "disari.txt").exists()


def test_betik_indirmez_eksik_dosyanin_komutunu_yazar(tmp_path):
    r = subprocess.run([sys.executable, str(BETIK), "kur"], capture_output=True, text=True, encoding="utf-8",
                       env=dict(os.environ, OA_EL_YAZISI_DIZIN=str(tmp_path / "yok")))
    assert r.returncode == 3
    assert r.stdout.count("curl") >= 3 and "MoganOCR-TR-1.5-Q8_0.gguf" in r.stdout and "-C -" in r.stdout


def test_ozeti_tutmayan_dosya_kabul_edilmez_ve_silinmez_adi_soylenir(ey, tmp_path):
    p = tmp_path / "x.bin"
    p.write_bytes(b"degistirilmis")
    d = {"ad": "x.bin", "adres": "https://ornek", "sha256": "0" * 64, "boyut": 13}
    assert ey.denetle(d, tmp_path) == "bozuk" and p.exists()
    assert ey.denetle(d | {"sha256": hashlib.sha256(b"degistirilmis").hexdigest()}, tmp_path) == "tamam"
    assert ey.denetle(d | {"ad": "y.bin"}, tmp_path) == "yok"
    assert ey.denetle(d | {"boyut": 99}, tmp_path) == "yarim"


def test_kurulum_yokken_okuma_durur_ve_ne_yapilacagini_soyler(tmp_path):
    r = subprocess.run([sys.executable, str(BETIK), "oku", str(tmp_path)], capture_output=True, text=True, encoding="utf-8",
                       env=dict(os.environ, OA_EL_YAZISI_DIZIN=str(tmp_path / "yok")))
    assert r.returncode == 3 and "kur" in r.stdout + r.stderr
    assert not (tmp_path / "yok").exists()


# ── sayfa üretimi: asıl evrak salt okunur ───────────────────────────────────────────────

def _tiff(yol, n=2):
    from PIL import Image
    k = [Image.new("L", (900, 1200), 255 - 40 * i) for i in range(n)]
    k[0].save(yol, save_all=True, append_images=k[1:])


def test_cok_sayfali_tiff_ve_pdf_sayfa_sayfa_acilir(ey, tmp_path):
    import pymupdf
    _tiff(tmp_path / "a.tif", 3)
    d = pymupdf.open()
    for _ in range(2):
        d.new_page()
    d.save(tmp_path / "b.pdf")
    once = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in tmp_path.iterdir()}
    assert [n for n, _ in ey.sayfalar(tmp_path / "a.tif")] == [1, 2, 3]
    assert [n for n, _ in ey.sayfalar(tmp_path / "b.pdf", {2})] == [2]
    for _, png in ey.sayfalar(tmp_path / "b.pdf"):
        assert png[:8] == b"\x89PNG\r\n\x1a\n"
    assert once == {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in tmp_path.iterdir()}


def test_buyuk_goruntu_kucultulur(ey, tmp_path):
    from PIL import Image
    Image.new("L", (6000, 4000), 255).save(tmp_path / "x.png")
    _, png = next(iter(ey.sayfalar(tmp_path / "x.png")))
    assert max(Image.open(io.BytesIO(png)).size) <= ey.UZUN_KENAR


def _metinli_pdf(yol, gorselli=False):
    import pymupdf
    d = pymupdf.open()
    p = d.new_page()
    for i in range(12):
        p.insert_text((50, 80 + 20 * i), "Bu satir belgenin kendi metin katmanindadir, sayi %d." % i)
    if gorselli:
        from PIL import Image
        b = io.BytesIO()
        Image.new("L", (595, 842), 230).save(b, "PNG")
        p.insert_image(p.rect, stream=b.getvalue(), overlay=False)
    d.new_page()
    d.save(yol)


def test_metni_zaten_okunan_pdf_sayfasi_modele_gonderilmez(ey, tmp_path):
    """Verim: 1. sayfa metin taşıyor, 2. sayfa taranmış sayılır. Avukat sayfayı adıyla isterse yine okunur
    (metinli sayfanın kenarındaki el yazısı şerh için)."""
    _metinli_pdf(tmp_path / "a.pdf")
    assert [(n, png is None) for n, png in ey.sayfalar(tmp_path / "a.pdf")] == [(1, True), (2, False)]
    assert [(n, png is None) for n, png in ey.sayfalar(tmp_path / "a.pdf", {1})] == [(1, False)]


def test_taranmis_goruntunun_ustundeki_ocr_katmani_metin_sayilmaz(ey, tmp_path):
    """Tarayıcının eklediği görünmez katman el yazısında çöptür; sayfa görüntüyse model okur."""
    _metinli_pdf(tmp_path / "a.pdf", gorselli=True)
    assert [png is None for _, png in ey.sayfalar(tmp_path / "a.pdf")] == [False, False]


def test_klasorde_uretim_dizini_atlanir_gorsel_klasoru_acikca_verilirse_okunur(ey, tmp_path):
    _tiff(tmp_path / "evrak.tif", 1)
    g = tmp_path / "_oa" / "metin" / "gorsel" / "001"
    g.mkdir(parents=True)
    _tiff(g / "p01.tif", 1)
    h = ey.varsayilan_hedef(tmp_path)
    assert [p.name for p in ey.evrak_listesi([tmp_path], h)] == ["evrak.tif"]
    assert [p.name for p in ey.evrak_listesi([tmp_path / "_oa" / "metin" / "gorsel"], h)] == ["p01.tif"]


# ── uçtan uca: taklit sunucu ────────────────────────────────────────────────────────────

TAKLIT = """import json, pathlib, sys
kok = pathlib.Path(sys.argv[1]); sayac = kok / "sayac"
n = int(sayac.read_text()) if sayac.exists() else 0
sayac.write_text(str(n + 1))
assert pathlib.Path(sys.argv[2]).read_bytes()[:4] == b"\\x89PNG"
c = json.loads((kok / "cevap.json").read_text(encoding="utf-8")); c = c[n % len(c)]
if c is None: sys.exit(7)
sys.stdout.buffer.write(c.replace("@UZUN", "").replace("@SAYACSIZ", "").encode("utf-8"))
if "@SAYACSIZ" not in c:
    print("prompt eval time = 9.1 ms / 1500 tokens\\n       eval time = 5.0 ms / %d runs" % (3499 if "@UZUN" in c else 12), file=sys.stderr)
"""


@pytest.fixture()
def motor(ey, tmp_path, monkeypatch):
    """Gerçek süreç: motor komutu yerine cevapları sırayla veren küçük bir betik. cevaplar(...) → çağrı sayısı."""
    d = tmp_path / "motor"
    d.mkdir()
    (d / "m.py").write_text(TAKLIT, encoding="utf-8")
    monkeypatch.setattr(ey, "motor_komutu", lambda m, png, **k: [sys.executable, str(d / "m.py"), str(d), str(png)])

    def cevaplar(*c):
        (d / "cevap.json").write_text(json.dumps(c), encoding="utf-8")
        (d / "sayac").unlink(missing_ok=True)
        return lambda: int((d / "sayac").read_text()) if (d / "sayac").exists() else 0
    return cevaplar


def test_oku_taslak_damgali_md_ve_kunye_uretir(ey, tmp_path, motor):
    cagri = motor("Tanık Mehmet dinlendi", "Tanık Ahmet dinlendi")
    _tiff(tmp_path / "tutanak.tif", 2)
    ozet = ey.oku([tmp_path / "tutanak.tif"], tmp_path / "cikti", "islemci")
    md = (tmp_path / "cikti" / "tutanak.tif.el-yazisi.md").read_text(encoding="utf-8")
    assert "TASLAK" in md and "⚠" in md and "[?Mehmet veya Ahmet?]" in md
    assert "<!-- --- sayfa 1 --- -->" in md and "<!-- --- sayfa 2 --- -->" in md
    k = json.loads((tmp_path / "cikti" / "00-el-yazisi.json").read_text(encoding="utf-8"))
    e = k["evrak"][0]
    assert e["teyit_gerek"] is True and e["kaynak_sha256"] == hashlib.sha256((tmp_path / "tutanak.tif").read_bytes()).hexdigest()
    assert [s["durum"] for s in e["sayfalar"]] == ["okundu", "okundu"] and e["sayfalar"][0]["supheli_kelime"] == 1
    assert ozet == {"evrak": 1, "sayfa": 2, "okundu": 2, "okunamadi": 0, "metin_sayfasi": 0, "atlandi": 0}
    assert cagri() == 4, "her sayfa iki kez okunmalı"


@pytest.mark.parametrize("cevaplar,durum", [
    (("aynı satır yine. " * 40,) * 2, "tekrar-dongusu"),
    (("", ""), "bos"),
    ((None, None), "motor-hatasi"),
    (("tanık dinlendi@UZUN",) * 2, "yarida-kesildi"),
    (("tanık dinlendi@SAYACSIZ",) * 2, "motor-hatasi"),
    (("davacı vekili tanık dinletti dün", "senedin arkasında başka yazı görülüyor"), "okumalar-tutmuyor"),
])
def test_guvenilmez_sayfa_okundu_sayilmaz(ey, tmp_path, motor, cevaplar, durum):
    motor(*cevaplar)
    _tiff(tmp_path / "t.tif", 1)
    ozet = ey.oku([tmp_path / "t.tif"], tmp_path / "c", "islemci")
    k = json.loads((tmp_path / "c" / "00-el-yazisi.json").read_text(encoding="utf-8"))
    assert [s["durum"] for s in k["evrak"][0]["sayfalar"]] == [durum]
    assert ozet["okunamadi"] == 1 and "GÖRSEL İNCELEME" in (tmp_path / "c" / "t.tif.el-yazisi.md").read_text(encoding="utf-8")


def test_degismeyen_evrak_ikinci_kosuda_yeniden_okunmaz(ey, tmp_path, motor):
    cagri = motor("metin burada")
    _tiff(tmp_path / "t.tif", 1)
    ey.oku([tmp_path / "t.tif"], tmp_path / "c", "islemci")
    n = cagri()
    assert ey.oku([tmp_path / "t.tif"], tmp_path / "c", "islemci")["atlandi"] == 1 and cagri() == n


def test_gecici_goruntu_is_bitince_silinir(ey, tmp_path, motor, monkeypatch):
    g = tmp_path / "gecici"
    g.mkdir()
    monkeypatch.setattr(ey.tempfile, "tempdir", str(g))
    motor("metin burada")
    _tiff(tmp_path / "t.tif", 1)
    ey.oku([tmp_path / "t.tif"], tmp_path / "c", "islemci")
    assert list(g.iterdir()) == [], "müvekkil evrakının görüntüsü geçici klasörde kalmamalı"


def test_motor_ag_kapali_kipte_ve_deterministik_calisir(ey, tmp_path):
    k = ey.motor_komutu("vulkan", tmp_path / "s.png", program=tmp_path / "m.exe")
    assert "--perf" in k and k[k.index("-lv") + 1] == "4", "sayaç satırı yoksa yarım sayfa anlaşılamaz (gerçek motorda ölçüldü)"
    assert "--no-mmproj-offload" in k, "görüntü bölümü grafik biriminde takılıyor (Intel, 2026-12-25)"
    assert "--offline" in k and k[k.index("--temp") + 1] == "0" and k[k.index("-ngl") + 1] == "99"
    assert not any(a in k for a in ("--host", "--port", "-hf", "-mu")), "sunucu ya da indirme bayrağı olmamalı"
    assert ey.motor_komutu("islemci", tmp_path / "s.png", program=tmp_path / "m.exe")[k.index("-ngl") + 1] == "0"


@pytest.mark.parametrize("boy", [(564, 564), (640, 911), (1080, 1350), (1224, 1632), (1414, 2000), (2000, 2000)])
def test_iki_okuma_her_sayfa_boyunda_farkli_goruntu_gorur(ey, tmp_path, monkeypatch, boy):
    """NEDEN VAR: ilk ayar iki okumaya sabit iki TAVAN veriyordu; küçük sayfa ikisinin de altında kaldığı için motor aynı
    görüntüyü iki kez okudu ve gerçek sayfalarda yanlışların hiçbiri işaretlenmedi (2026-12-25)."""
    from PIL import Image

    gorulen = []
    monkeypatch.setattr(ey, "bir_okuma", lambda m, png, gorsel_jeton: gorulen.append(gorsel_jeton) or ("metin burada", None))
    b = io.BytesIO()
    Image.new("L", boy, 255).save(b, "PNG")
    ey.oku_sayfa("vulkan", b.getvalue())
    assert len(gorulen) == 2 and gorulen[1] <= 0.7 * gorulen[0] and 1024 <= gorulen[0] <= 2048
    k = ey.motor_komutu("vulkan", tmp_path / "s.png", gorsel_jeton=gorulen[1], program=tmp_path / "m.exe")
    assert k[k.index("--image-min-tokens") + 1] == k[k.index("--image-max-tokens") + 1] == str(gorulen[1]), \
        "alt sınır tavandan ayrı kalırsa motor küçük sayfayı yine aynı boya getirir"


def test_betik_ag_kitapligi_tasimaz():
    metin = _oku(BETIK)
    for ad in ("urllib.request", "socket", "http.client", "requests", "__import__", "importlib"):
        assert ad not in metin, "ağ yasağı dolanılmamalı: %r" % ad


def test_dava_kokunde_uretim_oa_altina_gider(ey, tmp_path):
    (tmp_path / "_oa").mkdir()
    assert ey.varsayilan_hedef(tmp_path / "evrak.tif") == tmp_path / "_oa" / "metin" / "el-yazisi"
    assert ey.varsayilan_hedef(tmp_path) == tmp_path / "_oa" / "metin" / "el-yazisi"


# ── parça sözleşmesi ────────────────────────────────────────────────────────────────────

def test_frontmatter_aile_bloklari_ve_durust_sinirlar():
    metin = _oku(SKILL)
    ad, desc = _yukle(AILE_DOGRULA, "_ad_oa_ey").frontmatter(metin)
    assert ad == "oa-el-yazisi" and desc and len(desc) < 850
    for t in ("el yazısı", "taranmış", "okunmuyor"):
        assert t in desc, "tetik eksik: %r" % t
    for p in ("Fiziksel aktivasyon — simülasyon yasağı", "references/anayasa.md", "references/degisiklik-gunlugu.md",
              "Güncel sürüm: **v3.26**", "© 2026 Av. Bayram Can Çapar", "oa-ingest", "oa-gizlilik", "TASLAK", "[?"):
        assert p in metin, "eksik: %r" % p
    assert "Apache" in metin and "MIT" in metin, "üçüncü taraf lisansları anılmalı"


def test_hat_disi_ve_sayim():
    assert "oa-el-yazisi" not in _oku(SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py")
    p = _oku(SKILLS / "oa-pipeline" / "SKILL.md")
    assert "19 oa- parçası" in p and "oa-el-yazisi" in p
    disk = [d for d in SKILLS.iterdir() if (d / "SKILL.md").is_file()]
    assert len(disk) == 22 == _yukle(SKILLS / "ortak-avukat" / "scripts" / "oa_kurulum.py", "_kur_ey").BEKLENEN_PARCA
