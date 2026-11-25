# -*- coding: utf-8 -*-
"""SÖZLEŞME METNİ DENETİMİ — tanımlı terim tutarlılığı ve iç atıf bütünlüğü.

NEDEN VAR: `sozlesme_denetim.py` kloz kapsamını modelin doldurduğu cetvelden denetler;
sözleşmenin METNİNİ görmez. Oysa revizeden revizeye en sık bozulan iki şey metnin
kendisindedir: (1) tanımlı terim iki kez tanımlanır, hiç kullanılmaz ya da küçük harfle
"sıradan sözcük" gibi kullanılır; (2) madde eklenip çıkarıldıkça "5.2. madde" ya da "Ek-3"
atfı boşa düşer. Dünya taramasındaki sözleşme araçlarında görülen iki denetimin Türk sözleşme
yazımına uyarlanmasıdır: "(bundan böyle "X" olarak anılacaktır)" kalıbı, "Tanımlar" maddesi,
"Madde N" / "N.N" numaralandırması, "Ek-N" ve mevzuat atfının ("6098 sayılı Kanun'un 120.
maddesi", "TBK m. 120") iç atıftan ayrılması.

Taraf vekili için iki kullanım: kendi taslağımız kusursuz çıkar; karşı taraf taslağındaki
boşluk müzakere malzemesidir (nasıl kullanılacağına avukat karar verir). Motor hüküm vermez.

BULGU (çıkış 1): çift tanım · olmayan maddeye ya da eke atıf · mükerrer madde numarası.
UYARI (çıkış 0): kullanılmayan tanım · küçük harfli kullanım · tanımsız tırnaklı terim ·
atlanan madde numarası. Metinler kurgusaldır.
"""
import json
import os
import pathlib
import subprocess
import sys
import zipfile

REPO = pathlib.Path(__file__).resolve().parents[1]
MOTOR = (REPO / "plugins" / "ortak-avukat" / "skills" / "oa-sozlesme" / "scripts"
         / "sozlesme_metin_denetim.py")

TEMIZ = """KURGUSAL HİZMET SÖZLEŞMESİ

Madde 1 – Taraflar
Bir tarafta Kurgusal Yapı A.Ş. (bundan böyle "Yüklenici" olarak anılacaktır) ile diğer tarafta
Kurgusal Ticaret Ltd. Şti. ("İş Sahibi") arasında akdedilmiştir. Yüklenici ve İş Sahibi ayrı
ayrı "Taraf", birlikte "Taraflar" olarak anılacaktır.

Madde 2 – Tanımlar
"Hizmet": Yüklenici'nin Ek-1'de sayılan işlerini ifade eder.
"Bedel": Madde 4'te belirlenen tutarı ifade eder.

Madde 3 – Konu
Yüklenici, Hizmet'i işbu Sözleşme'nin 5.2 maddesindeki sürede tamamlar. Taraflar bu konuda
mutabıktır; her bir Taraf kendi giderine katlanır.

Madde 4 – Bedel
4.1 Bedel, Ek-1'deki cetvele göre İş Sahibi tarafından ödenir.
4.2 Gecikme hâlinde 6098 sayılı Kanun'un 120. maddesi uygulanır; TBK m. 117 saklıdır.

Madde 5 – Süre
5.1 İş süresi altmış gündür.
5.2 Süre, yer tesliminden başlar.

EK-1: İş Listesi
"""


def _kos(args, ortam=None, utf8=True):
    komut = [sys.executable] + (["-X", "utf8"] if utf8 else []) + [str(MOTOR)] + [str(a) for a in args]
    cp = subprocess.run(komut, capture_output=True, text=True, encoding="utf-8",
                        errors="replace", env=ortam)
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def _denetle(tmp_path, metin, *ek):
    yol = tmp_path / "taslak.md"
    yol.write_text(metin, encoding="utf-8")
    return _kos(["--girdi", yol, *ek])


def test_temiz_sozlesmede_bulgu_yok_ve_mevzuat_atfi_ic_atif_SAYILMAZ(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ)
    assert kod == 0, out
    assert "OLMAYAN" not in out and "ÇİFT TANIM" not in out and "MÜKERRER" not in out
    assert "6 tanımlı terim" in out and "5 madde" in out


def test_olmayan_maddeye_atif_BULGU(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace("5.2 maddesindeki", "9. maddesindeki"))
    assert kod == 1 and "OLMAYAN MADDEYE ATIF" in out and "9" in out and "satır 13" in out


def test_olmayan_alt_fikraya_atif_BULGU(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace("5.2 maddesindeki", "5.4 maddesindeki"))
    assert kod == 1 and "OLMAYAN MADDEYE ATIF" in out and "5.4" in out


def test_madde_kisaltmasiyla_atif_da_denetlenir(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace("Madde 4'te belirlenen", "m. 8'de belirlenen"))
    assert kod == 1 and "OLMAYAN MADDEYE ATIF" in out and "8" in out


def test_olmayan_eke_atif_BULGU(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace("Ek-1'deki cetvele", "Ek-3'teki cetvele"))
    assert kod == 1 and "OLMAYAN EKE ATIF" in out and "Ek-3" in out


def test_cift_tanim_BULGU(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace(
        '"Bedel": Madde 4', '"Hizmet": Kurgusal ikinci tanımı ifade eder.\n"Bedel": Madde 4'))
    assert kod == 1 and "ÇİFT TANIM" in out and "Hizmet" in out


def test_mukerrer_madde_numarasi_BULGU(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace("Madde 5 – Süre", "Madde 4 – Süre"))
    assert kod == 1 and "MÜKERRER MADDE" in out


def test_atlanan_numara_UYARI_ama_bulgu_degil(tmp_path):
    metin = TEMIZ.replace("Madde 3 – Konu", "Madde 3 – Konu\nKurgusal ek cümle.\n\nMadde 7 – Kurgusal")
    kod, out = _denetle(tmp_path, metin)
    assert kod == 0, out
    assert "ATLANAN NUMARA" in out


def test_kullanilmayan_tanim_UYARI(tmp_path):
    metin = TEMIZ.replace('"Bedel": Madde 4', '"Gizli Bilgi": Kurgusal bilgiyi ifade eder.\n"Bedel": Madde 4')
    kod, out = _denetle(tmp_path, metin)
    assert kod == 0 and "KULLANILMAYAN TANIM" in out and "Gizli Bilgi" in out


def test_kucuk_harfli_kullanim_UYARI(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace("5.1 İş süresi", "5.1 İşi yüklenici yapar; iş süresi"))
    assert kod == 0 and "KÜÇÜK HARFLİ KULLANIM" in out and "yüklenici" in out


def test_tanimsiz_tirnakli_terim_UYARI(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace(
        "5.2 Süre, yer", '5.2 Teslim "Kabul Tutanağı" ile belgelenir. Süre, yer'))
    assert kod == 0 and "TANIMSIZ TIRNAKLI TERİM" in out and "Kabul Tutanağı" in out


def test_ekli_ve_kesmeli_kullanim_KULLANIM_sayilir(tmp_path):
    """"Hizmet'i", "Yüklenici'nin", "Taraflar" → tanım kullanılmış sayılır (Türkçe çekim)."""
    kod, out = _denetle(tmp_path, TEMIZ)
    assert "KULLANILMAYAN TANIM" not in out, out


def test_bos_ya_da_yapisiz_metin_DENETLENEMEZ(tmp_path):
    for metin in ("", "   \n", "Bu metinde madde de tanım da yok. Düz bir paragraf."):
        kod, out = _denetle(tmp_path, metin)
        assert kod == 3 and "✓" not in out, (metin, out)
    assert _kos(["--girdi", tmp_path / "yok.md"])[0] == 3


def test_json_sayimlari_ve_bulgulari_tasir(tmp_path):
    kod, out = _denetle(tmp_path, TEMIZ.replace("Ek-1'deki cetvele", "Ek-3'teki cetvele"), "--json")
    veri = json.loads(out)
    assert kod == 1 and veri["cikis_kodu"] == 1
    assert veri["sayimlar"]["tanim"] == 6 and veri["sayimlar"]["madde"] == 5
    assert [b["tur"] for b in veri["bulgular"]] == ["olmayan-ek"]


def test_docx_okunur_silinmis_metin_SAYILMAZ_eklenen_metin_sayilir(tmp_path):
    """Karşı taraf taslağı çoğunlukla Word'dür. İzli değişiklikte SİLİNMİŞ metin (w:delText)
    sözleşmenin parçası değildir; EKLENEN metin (w:ins) parçasıdır."""
    def p(icerik):
        return "<w:p>%s</w:p>" % icerik

    def r(metin):
        return '<w:r><w:t xml:space="preserve">%s</w:t></w:r>' % metin

    govde = "".join([
        p(r("Madde 1 – Taraflar")),
        p(r('Kurgusal Yapı A.Ş. ("Yüklenici") ile Kurgusal Ticaret Ltd. Şti. ("İş Sahibi").')),
        p(r("Madde 2 – Konu")),
        p(r("Yüklenici işi İş Sahibi için yapar.")
          + '<w:del w:id="1" w:author="k"><w:r><w:delText>Madde 9 uygulanır.</w:delText></w:r></w:del>'
          + '<w:ins w:id="2" w:author="k">' + r(" Madde 7 uygulanır.") + "</w:ins>"),
    ])
    belge = ('<?xml version="1.0" encoding="UTF-8"?><w:document xmlns:w="http://schemas.'
             'openxmlformats.org/wordprocessingml/2006/main"><w:body>%s</w:body></w:document>' % govde)
    yol = tmp_path / "taslak.docx"
    with zipfile.ZipFile(yol, "w") as z:
        z.writestr("word/document.xml", belge)
    kod, out = _kos(["--girdi", yol])
    assert kod == 1, out
    assert "OLMAYAN MADDEYE ATIF" in out and "7" in out
    assert "Madde 9" not in out, "silinmiş metindeki atıf denetlenmez"


def test_dosya_yazmaz_ve_cp1254_konsolda_COKMEZ(tmp_path):
    yol = tmp_path / "taslak.md"
    yol.write_text(TEMIZ, encoding="utf-8")
    ortam = dict(os.environ, PYTHONIOENCODING="cp1254", PYTHONUTF8="0")
    kod, out = _kos(["--girdi", yol], ortam=ortam, utf8=False)
    assert kod == 0 and "Traceback" not in out, out
    assert [p.name for p in tmp_path.iterdir()] == ["taslak.md"]
