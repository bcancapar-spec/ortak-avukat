# -*- coding: utf-8 -*-
"""BAĞIMSIZ KARŞI GÖRÜŞ TURU (2026-11-24) — sözleşme motorlarında bulunan kusurların kilitleri.

NEDEN VAR: anayasa m.0 devşirme protokolü dış desen alımında bağımsız bir karşı görüş turu
ister. Tur, `izli_degisiklik.py` ve `sozlesme_metin_denetim.py` üzerinde deneyle kanıtlanmış
kusurlar buldu; bu dosya onların geri dönmesini önler:
  · İÇ NOT SÜZGECİ yalnız paragraf başındaki dost yazımı tanıyordu; kalın yazılmış, alıntı
    imli, madde imli, satır içi, şapkasız / ASCII yazılmış ve yabancı dildeki iç not karşı
    tarafa giden belgeye "eklenen metin" olarak giriyordu (anayasa m.6).
  · Aynı cümlede mevzuat atfından SONRA gelen iç atıf denetlenmiyordu (yanlış "bulgu yok").
  · Tanımlar maddesinde başka terime yapılan gönderme ÇİFT TANIM sayılıyordu (yanlış bulgu).
  · Word'ün otomatik numaraladığı taslakta madde atıfları yanlış bulgu veriyordu.
  · Karşı taraf belgesinde dipnot / taşınmış metin sessizce kayboluyor ya da iki kez okunuyordu.
  · Bozuk girdi ve denetim karakteri motoru çökertiyor, çöken motor "bulgu" kodu veriyordu.
Metinler kurgusaldır.
"""
import importlib.util
import pathlib
import subprocess
import sys
import zipfile

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
BETIKLER = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-sozlesme" / "scripts"
IZLI, DENETIM = BETIKLER / "izli_degisiklik.py", BETIKLER / "sozlesme_metin_denetim.py"
TARIH = "2099-01-05T10:00:00Z"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _yukle(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _kos(betik, args):
    cp = subprocess.run([sys.executable, "-X", "utf8", str(betik)] + [str(a) for a in args],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def _docx(yol, govde, ekler=()):
    belge = ('<?xml version="1.0" encoding="UTF-8"?><w:document xmlns:w="%s"><w:body>%s</w:body>'
             '</w:document>' % (W_NS, govde))
    with zipfile.ZipFile(yol, "w") as z:
        z.writestr("word/document.xml", belge)
        for ad, icerik in ekler:
            z.writestr(ad, icerik)
    return yol


def _p(metin, on=""):
    return '<w:p>%s<w:r><w:t xml:space="preserve">%s</w:t></w:r></w:p>' % (on, metin)


# ── izli değişiklik: iç not süzgeci ─────────────────────────────────────────
IC_NOTLAR = [
    "**İÇ NOT:** müvekkil 60 güne kadar razı; alt sınırımız budur.",
    "> İÇ NOT: karşı taraf kabul etmezse 1.300 TL'ye inilebilir.",
    "- İç not: süre iki yıla çıkabilir.",
    "Süre bir yıldır. (İç not: iki yıla kadar razıyız.)",
    "IC NOT: cezai sart pazarlik payidir.",
    "[AVUKATA NOT: bu maddeyi karşı tarafa söylemeyin]",
    "Fall-back: 60 gün. Red line: 90 gün.",
    "Kırmızı çizgimiz cezai şartın kaldırılmasıdır.",
    "Müzakere notu — bedel 1.300 TL'ye inebilir.",
]


@pytest.mark.parametrize("ic_not", IC_NOTLAR, ids=[s[:24] for s in IC_NOTLAR])
def test_ic_not_HER_yaziminda_belgeyi_durdurur(tmp_path, ic_not):
    e, y, c = tmp_path / "eski.md", tmp_path / "yeni.md", tmp_path / "izli.docx"
    e.write_text("Madde 1 – Süre\nSözleşme süresi bir yıldır.\n", encoding="utf-8")
    y.write_text("Madde 1 – Süre\nSözleşme süresi iki yıldır.\n\n" + ic_not + "\n", encoding="utf-8")
    kod, out = _kos(IZLI, ["--eski", e, "--yeni", y, "--cikti", c, "--tarih", TARIH])
    assert kod == 1 and not c.exists(), out


def test_sozlesme_dili_IC_NOT_SANILMAZ(tmp_path):
    """Süzgeç genişlerken olağan sözleşme cümlelerini durdurmamalı."""
    mod = _yukle(IZLI, "_kg_izli")
    for temiz in ("Taraflar hiç not almadan görüşmüştür.", "Teknik notlar Ek-2'dedir.",
                  "İç mekân tadilatı Kiracı'ya aittir.", "Bildirimler yazılı yapılır.",
                  "Geri ödeme pozisyonu Ek-1'de gösterilmiştir."):
        assert not mod.ic_not_izleri([temiz]), temiz


def test_markdown_imleri_belgeye_HARFIYEN_girmez(tmp_path):
    e, y, c = tmp_path / "eski.md", tmp_path / "yeni.md", tmp_path / "izli.docx"
    e.write_text("# KURGUSAL SÖZLEŞME\n\n## Madde 1 – Süre\nSüre **bir** yıldır.\n", encoding="utf-8")
    y.write_text("# KURGUSAL SÖZLEŞME\n\n## Madde 1 – Süre\nSüre **iki** yıldır.\n", encoding="utf-8")
    kod, out = _kos(IZLI, ["--eski", e, "--yeni", y, "--cikti", c, "--tarih", TARIH])
    assert kod == 0, out
    with zipfile.ZipFile(c) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    kabul = _yukle(IZLI, "_kg_izli2").kabul_metni(xml)
    assert kabul == ["KURGUSAL SÖZLEŞME", "Madde 1 – Süre", "Süre iki yıldır."]


def test_karsi_taraf_belgesinde_dipnot_ve_tasinmis_metin_ADIYLA_uyarilir(tmp_path):
    govde = (_p("Madde 1 – Süre")
             + '<w:p><w:r><w:t>Süre bir yıldır.</w:t></w:r><w:r><w:footnoteReference w:id="2"/></w:r></w:p>'
             + '<w:p><w:moveFrom w:id="5" w:author="k"><w:r><w:t>Taşınan cümle.</w:t></w:r></w:moveFrom></w:p>'
             + '<w:p><w:moveTo w:id="6" w:author="k"><w:r><w:t>Taşınan cümle.</w:t></w:r></w:moveTo></w:p>')
    e = _docx(tmp_path / "karsi.docx", govde)
    y, c = tmp_path / "yeni.md", tmp_path / "izli.docx"
    y.write_text("Madde 1 – Süre\nSüre iki yıldır.\nTaşınan cümle.\n", encoding="utf-8")
    kod, out = _kos(IZLI, ["--eski", e, "--yeni", y, "--cikti", c, "--tarih", TARIH])
    assert kod == 0, out
    assert "DİPNOT" in out and "TAŞINMIŞ METİN" in out
    with zipfile.ZipFile(c) as z:
        ret = _yukle(IZLI, "_kg_izli3").ret_metni(z.read("word/document.xml").decode("utf-8"))
    assert ret.count("Taşınan cümle.") == 1, "taşınmış metin iki kez okunmamalı"


def test_kesmesiz_tire_KAYBOLMAZ(tmp_path):
    govde = ('<w:p><w:r><w:t>Madde 1 – e</w:t><w:noBreakHyphen/><w:t>posta ile bildirim</w:t></w:r></w:p>')
    satirlar = _yukle(DENETIM, "_kg_denetim").metin_oku(str(_docx(tmp_path / "k.docx", govde)))
    assert satirlar == ["Madde 1 – e-posta ile bildirim"]


def test_denetim_karakteri_ve_uzun_paragraf_motoru_COKERTMEZ(tmp_path):
    e, y, c = tmp_path / "eski.md", tmp_path / "yeni.md", tmp_path / "izli.docx"
    uzun = " ".join("sözcük%d" % i for i in range(6000))
    e.write_text("Madde 1\nSüre bir" + chr(12) + " yıldır.\n" + uzun + "\n", encoding="utf-8")
    y.write_text("Madde 1\nSüre iki yıldır.\n" + uzun + " eklenen\n", encoding="utf-8")
    kod, out = _kos(IZLI, ["--eski", e, "--yeni", y, "--cikti", c, "--tarih", TARIH])
    assert kod == 0 and c.exists() and "Traceback" not in out, out[-400:]


# ── sözleşme metni denetimi ─────────────────────────────────────────────────
GOVDE = """Madde 1 – Taraflar
Kurgusal Satıcı ("Satıcı") ile Kurgusal Alıcı ("Alıcı") arasında akdedilmiştir.

Madde 2 – Tanımlar
"Hizmet": Satıcı'nın işbu "Sözleşme" kapsamında sunduğu, aşağıda belirtilen "Hizmet" kalemlerini ifade eder.
"Sözleşme": İşbu metni ifade eder.

Madde 3 – Bedel
%s
"""


def _denetle(tmp_path, metin):
    yol = tmp_path / "taslak.md"
    yol.write_text(metin, encoding="utf-8")
    return _kos(DENETIM, ["--girdi", yol])


def test_mevzuat_atfindan_SONRA_gelen_ic_atif_denetlenir(tmp_path):
    kod, out = _denetle(tmp_path, GOVDE % "Alıcı, TBK m. 179 uyarınca ve işbu Sözleşme'nin 9. maddesi "
                                          "gereğince cezai şart öder.")
    assert kod == 1 and "OLMAYAN MADDEYE ATIF" in out and "9" in out, out


def test_mevzuat_atfi_yine_ic_atif_SAYILMAZ(tmp_path):
    kod, out = _denetle(tmp_path, GOVDE % "Alıcı, 6098 sayılı Kanun'un 179. maddesi ve TBK m. 182 "
                                          "uyarınca cezai şart öder.")
    assert kod == 0 and "OLMAYAN" not in out, out


def test_tanim_satirinda_baska_terime_gonderme_CIFT_TANIM_degildir(tmp_path):
    kod, out = _denetle(tmp_path, GOVDE % "Alıcı, Hizmet bedelini Satıcı'ya öder.")
    assert kod == 0 and "ÇİFT TANIM" not in out, out


def test_gercek_cift_tanim_yine_BULGU(tmp_path):
    metin = (GOVDE % "Alıcı, Hizmet bedelini Satıcı'ya öder.").replace(
        '"Sözleşme": İşbu metni', '"Hizmet": Kurgusal ikinci tanımı ifade eder.\n"Sözleşme": İşbu metni')
    kod, out = _denetle(tmp_path, metin)
    assert kod == 1 and "ÇİFT TANIM" in out and "Hizmet" in out


def test_otomatik_numarali_word_taslaginda_madde_atfi_BULGU_degil_UYARI(tmp_path):
    num = '<w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr></w:pPr>'
    govde = (_p("Taraflar", num) + _p('Kurgusal Satıcı ("Satıcı") ile Kurgusal Alıcı ("Alıcı").')
             + _p("Bedel", num) + _p("Alıcı, Madde 2.1 uyarınca Satıcı'ya ödeme yapar."))
    kod, out = _kos(DENETIM, ["--girdi", _docx(tmp_path / "t.docx", govde)])
    assert kod == 0, out
    assert "OTOMATİK NUMARALANDIRMA" in out and "✗" not in out
    assert "doğrulanamadı" in out


def test_bozuk_sikistirma_ve_utf16_govde_DENETLENEMEZ(tmp_path):
    bozuk = tmp_path / "bozuk.docx"
    _docx(bozuk, _p("Madde 1 – Süre"))
    ham = bytearray(bozuk.read_bytes())
    i = ham.find(b"word/document.xml") + 40
    ham[i:i + 12] = b"\x00" * 12
    bozuk.write_bytes(bytes(ham))
    kod, out = _kos(DENETIM, ["--girdi", bozuk])
    assert kod == 3 and "Traceback" not in out, out[-300:]
    utf16 = tmp_path / "utf16.docx"
    with zipfile.ZipFile(utf16, "w") as z:
        z.writestr("word/document.xml",
                   ('<?xml version="1.0" encoding="UTF-16"?><!DOCTYPE d [<!ENTITY e "Madde 1 – X">]>'
                    '<w:document xmlns:w="%s"><w:body><w:p><w:r><w:t>&e;</w:t></w:r></w:p></w:body>'
                    '</w:document>' % W_NS).encode("utf-16"))
    kod, out = _kos(DENETIM, ["--girdi", utf16])
    assert kod == 3, out
