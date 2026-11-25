# -*- coding: utf-8 -*-
"""Alım tamlığı ve metin sadakati kilitleri (2026-11-25 kurgusal karma klasör sınaması).

NEDEN VAR: her türden 39 kurgusal dosyalık bir klasörde her evraka bir iz konup `_oa/metin`
çıktısında arandı. Dört yerde evrak ya da içerik, hiçbir uyarı vermeden kayboluyordu:

  1. ARŞİV İÇİ desteklenmeyen dosya (ZIP içinde `.doc`, `.wav`, `.heic`): ne kayıt ne uyarı.
     Aynı türler klasörde dursa "OKUNMADI" diye görünür oluyordu (anayasa m.1: "bakamadım"
     ile "temiz" aynı şey değildir).
  2. UTF-8 olmayan düz metin (Not Defteri'nin eski ANSI kaydı, Windows-1254 CSV/HTML, UTF-16,
     RTF): Türkçe harfler U+FFFD oluyor, metin "temiz düz metin" damgası alıyordu.
  3. Kısa taranmış sayfa (50 anlamlı karakterin altı: kaşe, şerh, kısa mesaj görüntüsü):
     doğru okunan ilk deneme atılıp 180° çevrilmiş son denemenin çöpü yazılıyordu.
  4. Künye, hiçbir evrak değişmeden ikinci koşuda bayt bayt aynı kalmıyordu (önbellekten gelen
     kaydın alan sırası farklı); tazelik denetimi sağlam ürüne "BAYAT" diyordu.

Bu dosyadaki evrakın tamamı kurgusaldır; gerçek kişi, dosya ya da evrak içermez.
"""
import importlib.util
import json
import pathlib
import subprocess
import sys
import zipfile

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-ingest" / "scripts" / "oa_ingest.py"
TURKCE = "Ödeme yapılmıştır; İğdır'da şöför çağrıldı, üç gün içinde."


def _kos(klasor, *ek):
    cp = subprocess.run([sys.executable, str(SCRIPT), str(klasor), "--ocr", "kapali", "--isci", "1", *ek],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert cp.returncode == 0, f"oa_ingest.py hata:\nSTDOUT:\n{cp.stdout}\nSTDERR:\n{cp.stderr}"
    return cp


def _metin(klasor):
    return pathlib.Path(klasor) / "_oa" / "metin"


def _kunye(klasor):
    return json.loads((_metin(klasor) / "00-kunye.json").read_text(encoding="utf-8"))


def _kayit(klasor, kaynak):
    es = [k for k in _kunye(klasor)["kayitlar"] if str(k.get("kaynak")).replace("\\", "/") == kaynak]
    assert len(es) == 1, f"'{kaynak}' için tek kayıt beklenir, bulunan: {len(es)}"
    return es[0]


def _govde(klasor, kayit):
    """Kaydın Markdown dosyasının GÖVDESİ (başlık bloğundan sonraki kısım)."""
    md = (_metin(klasor) / kayit["md"]).read_text(encoding="utf-8")
    return md.split("\n---\n", 1)[1]


def _modul():
    spec = importlib.util.spec_from_file_location("_oa_ingest_tamlik_test", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ───────────────────────── 1) ARŞİV İÇİ DESTEKLENMEYEN GİRDİ ─────────────────────────

def _karma_arsiv(kok):
    with zipfile.ZipFile(kok / "010-paket.zip", "w") as zf:
        zf.writestr("oku.txt", "arsiv ici okunabilir evrak")
        zf.writestr("eski-yazi.doc", b"\xd0\xcf\x11\xe0 eski word")
        zf.writestr("alt/ses-kaydi.wav", b"RIFF\x00\x00\x00\x00WAVE")


def test_arsiv_ici_desteklenmeyen_girdi_GORUNUR_kayit_alir(tmp_path):
    _karma_arsiv(tmp_path)
    cp = _kos(tmp_path)
    for ic in ("eski-yazi.doc", "alt/ses-kaydi.wav"):
        k = _kayit(tmp_path, "010-paket.zip::" + ic)
        assert k["yontem"] == "bilinmeyen", "arşiv içi desteklenmeyen tür 'bilinmeyen' sınıfında görünmeli"
        assert k["teyit_gerek"] is True
        assert "desteklenmeyen" in (k.get("hata") or "")
    assert _kunye(tmp_path)["bilinmeyen"] == 2, "özet sayacı arşiv içini de saymalı"
    assert "DESTEKLENMEYEN TÜR" in cp.stderr and ".doc" in cp.stderr and ".wav" in cp.stderr, \
        "konsolu okuyan model okunmayan arşiv içi türleri adıyla görmeli"


def test_arsiv_ici_desteklenmeyen_girdi_dizinde_de_GORUNUR(tmp_path):
    _karma_arsiv(tmp_path)
    _kos(tmp_path)
    index = (_metin(tmp_path) / "00-INDEX.md").read_text(encoding="utf-8")
    assert "eski-yazi.doc" in index and "ses-kaydi.wav" in index


def test_arsiv_ici_uyap_imza_kaydi_evrak_SAYILMAZ(tmp_path):
    """`sign.sgn` UYAP e-imza kaydıdır, evrak değildir: bilinçli ve adıyla tek istisna."""
    with zipfile.ZipFile(tmp_path / "011-imzali.eyp", "w") as zf:
        zf.writestr("oku.txt", "imzali paket ici evrak")
        zf.writestr("sign.sgn", b"\x30\x82 imza")
    _kos(tmp_path)
    kaynaklar = [str(k["kaynak"]) for k in _kunye(tmp_path)["kayitlar"]]
    assert kaynaklar == ["011-imzali.eyp::oku.txt"]


def test_eski_surumun_onbellegi_arsiv_icini_GIZLEYEMEZ(tmp_path):
    """Onarımdan ÖNCE işlenmiş arşivin önbellek kaydında iç desteklenmeyen girdi yoktur; imza
    aynı diye isabet sayılırsa o girdi sonsuza dek görünmez kalır."""
    _karma_arsiv(tmp_path)
    _kos(tmp_path)
    onb_yol = _metin(tmp_path) / ".ingest-onbellek.json"
    onb = json.loads(onb_yol.read_text(encoding="utf-8"))
    giris = onb["010-paket.zip"]
    giris["kayitlar"] = [k for k in giris["kayitlar"] if k.get("yontem") != "bilinmeyen"]
    assert len(giris["kayitlar"]) == 1
    onb_yol.write_text(json.dumps(onb, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    _kos(tmp_path)
    assert _kayit(tmp_path, "010-paket.zip::eski-yazi.doc")["yontem"] == "bilinmeyen"
    assert _kayit(tmp_path, "010-paket.zip::alt/ses-kaydi.wav")["yontem"] == "bilinmeyen"


# ───────────────────────── 2) DÜZ METİNDE KODLAMA ─────────────────────────

@pytest.mark.parametrize("ad", ["012-not.txt", "013-veri.csv", "014-sayfa.html"])
def test_windows1254_duz_metin_TURKCE_harfleri_korur(tmp_path, ad):
    (tmp_path / ad).write_bytes(TURKCE.encode("cp1254"))
    _kos(tmp_path)
    k = _kayit(tmp_path, ad)
    govde = _govde(tmp_path, k)
    assert TURKCE in govde, "Windows-1254 ile kaydedilmiş Türkçe metin bozulmadan çıkmalı"
    assert chr(0xFFFD) not in govde
    assert k["teyit_gerek"] is True, "kodlama VARSAYILDI: orijinalden teyit damgası şart"
    assert "1254" in (k.get("hata") or ""), "hangi kodlamanın varsayıldığı künyede yazmalı"


def test_utf16_duz_metin_okunur(tmp_path):
    (tmp_path / "015-not.txt").write_bytes(TURKCE.encode("utf-16"))
    _kos(tmp_path)
    govde = _govde(tmp_path, _kayit(tmp_path, "015-not.txt"))
    assert TURKCE in govde
    assert "\x00" not in govde, "UTF-16 metin NUL baytlarıyla dağılmış hâlde modele gitmemeli"


def test_isaretsiz_utf16_duz_metin_okunur(tmp_path):
    (tmp_path / "016-not.txt").write_bytes(TURKCE.encode("utf-16-le"))
    _kos(tmp_path)
    k = _kayit(tmp_path, "016-not.txt")
    govde = _govde(tmp_path, k)
    assert TURKCE in govde and "\x00" not in govde
    assert k["teyit_gerek"] is True, "işaretsiz UTF-16 bir çıkarımdır: teyit damgası şart"


def test_utf8_imzasi_metne_gorunmez_karakter_BIRAKMAZ(tmp_path):
    (tmp_path / "017-not.txt").write_bytes(TURKCE.encode("utf-8-sig"))
    _kos(tmp_path)
    k = _kayit(tmp_path, "017-not.txt")
    govde = _govde(tmp_path, k)
    assert TURKCE in govde and chr(0xFEFF) not in govde
    assert k["teyit_gerek"] is False


def test_gecerli_utf8_duz_metin_teyit_ISTEMEZ(tmp_path):
    (tmp_path / "018-not.txt").write_bytes(TURKCE.encode("utf-8"))
    _kos(tmp_path)
    k = _kayit(tmp_path, "018-not.txt")
    assert TURKCE in _govde(tmp_path, k)
    assert k["teyit_gerek"] is False and not k.get("hata"), "sağlam UTF-8'e gereksiz teyit damgası gürültüdür"


def test_rtf_bicim_kodlari_metne_SIZMAZ(tmp_path):
    rtf = ("{\\rtf1\\ansi\\ansicpg1254\\deff0{\\fonttbl{\\f0 Times New Roman;}}\\f0\\fs24 "
           "KURGUSAL YAZI\\par \\'d6deme yap\\'fdlm\\'fd\\'fet\\'fdr; \\u304?\\'f0d\\'fdr.\\par}")
    (tmp_path / "019-yazi.rtf").write_bytes(rtf.encode("ascii"))
    _kos(tmp_path)
    k = _kayit(tmp_path, "019-yazi.rtf")
    govde = _govde(tmp_path, k)
    assert "KURGUSAL YAZI" in govde and "Ödeme yapılmıştır; İğdır." in govde
    assert "\\rtf1" not in govde and "\\'" not in govde and "fonttbl" not in govde
    assert "Times New Roman" not in govde, "yazı tipi tablosu belge metni değildir"
    assert k["teyit_gerek"] is True, "biçim dönüştürmesi: orijinalden teyit damgası şart"


def test_onbellekteki_eski_duz_metin_BIR_KEZ_yeniden_okunur(tmp_path):
    """Onarımdan önce bozuk çıkarılmış düz metin, dosya değişmedi diye önbellekten servis edilemez."""
    (tmp_path / "020-not.txt").write_bytes(TURKCE.encode("cp1254"))
    _kos(tmp_path)
    onb_yol = _metin(tmp_path) / ".ingest-onbellek.json"
    onb = json.loads(onb_yol.read_text(encoding="utf-8"))
    onb["020-not.txt"].pop("duz_cikarim", None)             # eski sürümün kaydı işaret taşımaz
    md_yol = _metin(tmp_path) / onb["020-not.txt"]["kayit"]["md"]
    bozuk = chr(0xFFFD)                                      # eski sürümün bıraktığı bozuk metin
    md_yol.write_text("# eski\n\n---\n" + bozuk + "deme yap" + bozuk + "lm" + bozuk * 2 + "t"
                      + bozuk + "r\n", encoding="utf-8")
    onb_yol.write_text(json.dumps(onb, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    cp = _kos(tmp_path)
    assert "yeni: 1" in cp.stdout, "işaretsiz düz metin kaydı önbellek isabeti sayılmamalı"
    assert TURKCE in _govde(tmp_path, _kayit(tmp_path, "020-not.txt"))


# ───────────────────────── 3) KISA TARANMIŞ SAYFA ─────────────────────────

DUZ_KISA = "FOTOGRAF IZ13 Teslim tutanagi imzalandi"                       # < 50 anlamlı karakter
TERS_COP = "IipuejezLui 1OBUesns W1S9J NLNNNO9 ELZI AVU9OLOJ"  # 180° okuma çöpü: düzden UZUN, eşiğin altında


def test_kabul_edilmeyen_kisa_sayfada_DUZ_okuma_ve_DUZ_gorsel_saklanir():
    mod = _modul()

    def sayfa_render(i, ayar, deneme_i):
        if ayar["rotate"] == 180:
            return TERS_COP, b"PNG-TERS"
        return DUZ_KISA, ("PNG-DUZ-%d" % deneme_i).encode()

    metin, png, _guven, yeterli, asim = mod._ocr_tek_sayfa(0, sayfa_render)
    assert yeterli is False and asim is False, "kısa sayfa yine görsel incelemeye düşer"
    assert metin == DUZ_KISA, "evrakın düz hâlinden okunan metin, çevrilmiş denemenin çöpüyle ezilmemeli"
    assert png == b"PNG-DUZ-0", "inceleme görseli evrakın taranmış hâli olmalı, 180° çevrilmişi değil"


def test_kisa_sayfada_en_cok_anlamli_DUZ_deneme_secilir():
    mod = _modul()
    iyi = "Karar 12.03.2025 tarihinde kesinlesmistir"

    def sayfa_render(i, ayar, deneme_i):
        if ayar["rotate"] == 180:
            return TERS_COP, b"PNG-TERS"
        return (iyi if ayar["dpi_delta"] else ""), ("PNG-%d" % deneme_i).encode()

    metin, png, _g, yeterli, _a = mod._ocr_tek_sayfa(0, sayfa_render)
    assert yeterli is False
    assert metin == iyi
    assert png == b"PNG-0"


def test_ters_taranmis_sayfa_180_denemesiyle_KABUL_edilir():
    """Mevcut davranışın kilidi: çevrilmiş deneme kalite kapısını GEÇERSE o kullanılır."""
    mod = _modul()
    uzun = "Bu sayfa ters taranmis; yuz seksen derece cevrilince duzgun okunan uzun bir metin tasiyor."

    def sayfa_render(i, ayar, deneme_i):
        return (uzun, b"PNG-TERS") if ayar["rotate"] == 180 else ("x1 |", b"PNG-DUZ")

    metin, _png, _g, yeterli, _a = mod._ocr_tek_sayfa(0, sayfa_render)
    assert yeterli is True and metin == uzun


# ───────────────────────── 4) KÜNYE BAYT DETERMİNİZMİ ─────────────────────────

def test_kunye_soguk_ve_sicak_kosuda_BAYT_BAYT_ayni(tmp_path):
    """Yapısal eşitlik yetmez: ürünlerin kaynak bloğu künyenin HAM BAYT özetine bağlanır
    (`kaynak_blogu.sha8`); alan sırası değişirse tazelik denetimi sağlam ürüne BAYAT der."""
    (tmp_path / "021-dilekce.txt").write_text("davaci beyani", encoding="utf-8")
    (tmp_path / "022-cevap.txt").write_text("davali cevabi", encoding="utf-8")
    with zipfile.ZipFile(tmp_path / "023-paket.zip", "w") as zf:
        zf.writestr("a.txt", "arsiv ici bir")
        zf.writestr("b.txt", "arsiv ici iki")
    (tmp_path / "024-bilinmeyen.xyz").write_bytes(b"desteklenmeyen")
    _kos(tmp_path)
    soguk = (_metin(tmp_path) / "00-kunye.json").read_bytes()
    cp = _kos(tmp_path)
    assert "yeni: 0" in cp.stdout, "ikinci koşu tamamen önbellekten gelmeli (sınamanın ön koşulu)"
    assert (_metin(tmp_path) / "00-kunye.json").read_bytes() == soguk, \
        "künye, evrak değişmeden yeniden üretildiğinde bayt bayt aynı kalmalı"
