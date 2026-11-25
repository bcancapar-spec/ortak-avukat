# -*- coding: utf-8 -*-
"""SÖZLEŞME REVİZESİ — Word İZLİ DEĞİŞİKLİK (`izli_degisiklik.py`).

NEDEN VAR: sözleşme müzakeresinde revize, karşı tarafa Word'ün "Değişiklikleri İzle" görünümüyle
gider; karşı vekil her değişikliği tek tek kabul ya da reddeder. Sistem bugüne kadar revizeyi
düz metin olarak veriyordu; avukat karşılaştırmayı Word'de elle yapmak zorundaydı. Dünya
taramasındaki sözleşme araçlarında görülen desenin uyarlanmasıdır: karşı taraf taslağı ile
revize metin karşılaştırılır, fark sözcük düzeyinde izli değişiklik (w:ins / w:del) olarak
yeni bir .docx'e yazılır.

Sözleşme:
  · GİDİŞ-DÖNÜŞ: çıktıda "tümünü kabul et" = revize metin, "tümünü reddet" = karşı taraf metni
    (paragraf paragraf). Motor bunu yazmadan önce KENDİSİ doğrular; doğrulanamayan çıktı yazılmaz.
  · İÇ NOT DIŞARI ÇIKMAZ (anayasa m.6): revize metinde iç analiz izi ("İÇ NOT", geri çekilme
    pozisyonu, HTML yorumu) varsa belge ÜRETİLMEZ.
  · Girdilerin üzerine yazılmaz; fark yoksa belge yazılmaz ve "temiz" denmez.
  · Aynı girdi ve aynı tarih bayt bayt aynı belgeyi üretir.
  · Sınır açıkça söylenir: çıktı YENİ bir belgedir; karşı tarafın biçimi, tabloları ve otomatik
    numaralandırması taşınmaz.

Metinler kurgusaldır.
"""
import importlib.util
import os
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET
import zipfile

REPO = pathlib.Path(__file__).resolve().parents[1]
MOTOR = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-sozlesme" / "scripts" / "izli_degisiklik.py"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
TARIH = "2099-01-05T10:00:00Z"

ESKI = """KURGUSAL KİRA SÖZLEŞMESİ

Madde 1 – Bedel
Aylık kira bedeli 1.000 TL'dir ve her ayın beşinde ödenir.

Madde 2 – Cezai Şart
Gecikme hâlinde kiracı günlük yüzde beş cezai şart öder.

Madde 3 – Süre
Sözleşme süresi bir yıldır.
"""
YENI = """KURGUSAL KİRA SÖZLEŞMESİ

Madde 1 – Bedel
Aylık kira bedeli 1.500 TL'dir ve her ayın beşinde ödenir.

Madde 3 – Süre
Sözleşme süresi bir yıldır.

Madde 4 – Bildirim
Bildirimler yazılı yapılır; "R&D <özel>" kısaltması kullanılmaz.
"""


def _yukle():
    spec = importlib.util.spec_from_file_location("_izli_degisiklik_test", MOTOR)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _paragraflar(metin):
    return [s.rstrip() for s in metin.split("\n") if s.strip()]


def _kur(tmp_path, eski=ESKI, yeni=YENI):
    e, y = tmp_path / "karsi-taraf.md", tmp_path / "revize.md"
    e.write_text(eski, encoding="utf-8")
    y.write_text(yeni, encoding="utf-8")
    return e, y, tmp_path / "revize-izli.docx"


def _kos(args, ortam=None, utf8=True):
    komut = [sys.executable] + (["-X", "utf8"] if utf8 else []) + [str(MOTOR)] + [str(a) for a in args]
    cp = subprocess.run(komut, capture_output=True, text=True, encoding="utf-8",
                        errors="replace", env=ortam)
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def _uret(tmp_path, *ek, eski=ESKI, yeni=YENI):
    e, y, c = _kur(tmp_path, eski, yeni)
    kod, out = _kos(["--eski", e, "--yeni", y, "--cikti", c, "--tarih", TARIH, *ek])
    return kod, out, c


def _belge(yol):
    with zipfile.ZipFile(yol) as z:
        return z.namelist(), z.read("word/document.xml").decode("utf-8")


def test_gidis_donus_KABUL_revize_RET_karsi_taraf_metni(tmp_path):
    kod, out, c = _uret(tmp_path)
    assert kod == 0, out
    adlar, xml = _belge(c)
    assert sorted(adlar) == ["[Content_Types].xml", "_rels/.rels", "word/document.xml"]
    ET.fromstring(xml)                                    # iyi biçimli XML
    mod = _yukle()
    assert mod.kabul_metni(xml) == _paragraflar(YENI)
    assert mod.ret_metni(xml) == _paragraflar(ESKI)


def test_fark_SOZCUK_duzeyinde_isaretlenir(tmp_path):
    _kod, _out, c = _uret(tmp_path)
    kok = ET.fromstring(_belge(c)[1])
    silinen = "".join(t.text or "" for t in kok.iter(W + "delText"))
    eklenen = "".join(t.text or "" for d in kok.iter(W + "ins") for t in d.iter(W + "t"))
    assert "1.000" in silinen and "1.500" in eklenen
    assert "Aylık" not in silinen and "Aylık" not in eklenen, "değişmeyen sözcük işaretlenmez"
    assert "Cezai Şart" in silinen and "günlük yüzde beş" in silinen     # silinen madde
    assert "Bildirim" in eklenen                                          # eklenen madde


def test_degisiklikler_yazar_ve_tarih_tasir(tmp_path):
    _kod, _out, c = _uret(tmp_path, "--yazar", "Kurgusal & Vekil")
    kok = ET.fromstring(_belge(c)[1])
    izler = list(kok.iter(W + "ins")) + list(kok.iter(W + "del"))
    assert izler
    assert {i.get(W + "author") for i in izler} == {"Kurgusal & Vekil"}
    assert {i.get(W + "date") for i in izler} == {TARIH}
    kimlikler = [i.get(W + "id") for i in izler]
    assert len(set(kimlikler)) == len(kimlikler), "izli değişiklik kimlikleri benzersiz olmalı"


def test_ozel_karakterler_kacislanir(tmp_path):
    kod, _out, c = _uret(tmp_path)
    assert kod == 0
    assert '"R&D <özel>" kısaltması' in " ".join(_yukle().kabul_metni(_belge(c)[1]))


def test_revizede_IC_NOT_izi_varsa_belge_URETILMEZ(tmp_path):
    for i, ek in enumerate(("İÇ NOT: karşı taraf kabul etmezse 1.300 TL'ye inilebilir.",
                            "Geri çekilme pozisyonu: süre iki yıl.",
                            "<!-- müvekkil kırmızı çizgisi: cezai şart yok -->")):
        alt = tmp_path / str(i)
        alt.mkdir()
        kod, out, c = _uret(alt, yeni=YENI + "\n" + ek + "\n")
        assert kod == 1 and not c.exists(), ek
        assert "İÇ NOT" in out or "iç analiz" in out


def test_girdinin_uzerine_YAZILMAZ(tmp_path):
    e, y, _c = _kur(tmp_path)
    for hedef in (e, y):
        once = hedef.read_bytes()
        kod, _out = _kos(["--eski", e, "--yeni", y, "--cikti", hedef, "--tarih", TARIH])
        assert kod == 3 and hedef.read_bytes() == once


def test_fark_yoksa_belge_yazilmaz_ve_TEMIZ_DENMEZ(tmp_path):
    kod, out, c = _uret(tmp_path, yeni=ESKI)
    assert kod == 0 and not c.exists() and "FARK YOK" in out and "✓" not in out


def test_bos_ya_da_okunamayan_girdi_cikis_3(tmp_path):
    kod, _out, c = _uret(tmp_path, yeni="  \n")
    assert kod == 3 and not c.exists()
    e, _y, c = _kur(tmp_path)
    assert _kos(["--eski", e, "--yeni", tmp_path / "yok.md", "--cikti", c])[0] == 3


def test_ayni_girdi_ayni_tarih_BAYT_BAYT_ayni_belge(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    a.mkdir()
    b.mkdir()
    _k1, _o1, c1 = _uret(a)
    _k2, _o2, c2 = _uret(b)
    assert c1.read_bytes() == c2.read_bytes()


def test_cikti_YENI_belgedir_sinir_soylenir_ve_otomatik_numara_uyarisi(tmp_path):
    kod, out, _c = _uret(tmp_path)
    assert kod == 0 and "biçim" in out and "taşınmaz" in out
    # Karşı taraf taslağı otomatik numaralandırma kullanan bir Word belgesiyse numaralar metne
    # yansımaz; bu sessiz geçilmez.
    govde = ('<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr></w:pPr>'
             '<w:r><w:t>Kira bedeli 1.000 TL\'dir.</w:t></w:r></w:p>')
    belge = ('<?xml version="1.0" encoding="UTF-8"?><w:document xmlns:w="http://schemas.'
             'openxmlformats.org/wordprocessingml/2006/main"><w:body>%s</w:body></w:document>' % govde)
    e = tmp_path / "karsi.docx"
    with zipfile.ZipFile(e, "w") as z:
        z.writestr("word/document.xml", belge)
    y = tmp_path / "rev.md"
    y.write_text("Kira bedeli 1.500 TL'dir.\n", encoding="utf-8")
    c = tmp_path / "izli.docx"
    kod, out = _kos(["--eski", e, "--yeni", y, "--cikti", c, "--tarih", TARIH])
    assert kod == 0 and c.exists() and "OTOMATİK NUMARALANDIRMA" in out


def test_cp1254_konsolda_COKMEZ_ve_gecici_dosya_KALMAZ(tmp_path):
    e, y, c = _kur(tmp_path)
    ortam = dict(os.environ, PYTHONIOENCODING="cp1254", PYTHONUTF8="0")
    kod, out = _kos(["--eski", e, "--yeni", y, "--cikti", c, "--tarih", TARIH], ortam=ortam, utf8=False)
    assert kod == 0 and "Traceback" not in out, out
    assert sorted(p.name for p in tmp_path.iterdir()) == ["karsi-taraf.md", "revize-izli.docx", "revize.md"]
