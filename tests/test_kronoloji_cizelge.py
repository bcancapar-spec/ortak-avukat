# -*- coding: utf-8 -*-
"""KRONOLOJİ ÇİZELGESİ ve İLİŞKİ CETVELİ — `kronoloji_cizelge.py`.

NEDEN VAR: vakıa matrisi ve illiyet grafı dosyanın olgu yarısını zaten tutuyor, ama mahkemeye
sunulabilecek bir zaman çizelgesi ve ilişki cetveli üretilmiyordu. Dünya taramasındaki dava
görselleştirme deseninin Türk dilekçesine uyarlanmasıdır: çizelge "ek" olarak sunulur, bu
yüzden DIŞ ÇIKTIDIR ve taraf vekilinin iki süzgecinden geçer:
  · DELİL BAĞI: dayanağı olmayan olay çizelgeye GİRMEZ (şema, olgu bağı sağlam değilse yanlışı
    güzelleştirir — anayasa m.4). Dışarıda kalan olay iç raporda sayılır ve çıkış 1 olur.
  · MÜVEKKİL LEHİ: varsayılan çizelgeye yalnız bizim iddialarımızdan birini destekleyen olay
    girer (anayasa m.6/a). Hiçbir iddiayı desteklemeyen olay ancak avukat kararıyla
    (`--tum-olaylar`) eklenir; illiyeti kesen savunma taşıyan kenar cetvele alınmaz.
Motor sıralar ve süzer; olgunun doğruluğuna ya da ispatın yeterliliğine hüküm vermez.

Veriler kurgusaldır; gerçek kişi, kurum ya da dosya yoktur.
"""
import json
import os
import pathlib
import subprocess
import sys
import xml.etree.ElementTree as ET

REPO = pathlib.Path(__file__).resolve().parents[1]
MOTOR = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-vakia" / "scripts" / "kronoloji_cizelge.py"


def _olay(kimlik, tarih, olgu, belge, destekler=("I1",), ispat="belgeli", **ek):
    d = {"id": kimlik, "tarih": tarih, "olgu": olgu, "belge": belge,
         "destekler": list(destekler), "ispat_durumu": ispat}
    d.update(ek)
    return d


O1 = _olay("O1", "2099-01-05", "Kira sözleşmesi imzalandı", "Ek-2 kira sözleşmesi")
O2 = _olay("O2", "2099-03-10", "İhtarname keşide edildi", "Ek-3 ihtarname")
O3 = _olay("O3", "2099-04-01", "Kurgusal ödeme yapılmadı", "", ispat="ispatsiz")
O4 = _olay("O4", "2099-02-01", "Taraflar kurgusal görüşme yaptı", "Ek-9 yazışma", destekler=())
O5 = _olay("O5", "yakında", "Tarihi bozuk kurgusal olay", "Ek-7 tutanak")


def _vakia(tmp_path, olaylar, ad="vakia.json"):
    yol = tmp_path / ad
    yol.write_text(json.dumps({
        "taraflar": ["Kurgusal Kiracı", "Kurgusal Kiraya Veren"],
        "iddialar": [{"id": "I1", "metin": "Kira bedeli ödenmemiştir", "tur": "vakia"}],
        "olaylar": olaylar}, ensure_ascii=False), encoding="utf-8")
    return yol


def _kos(args, ortam=None, utf8=True):
    komut = [sys.executable] + (["-X", "utf8"] if utf8 else []) + [str(MOTOR)] + [str(a) for a in args]
    cp = subprocess.run(komut, capture_output=True, text=True, encoding="utf-8",
                        errors="replace", env=ortam)
    return cp.returncode, cp.stdout or "", cp.stderr or ""


def _satirlar(md):
    """Çizelgenin veri satırları (başlık ve ayraç satırı hariç)."""
    tablo = [s for s in md.splitlines() if s.startswith("|")]
    return tablo[2:]


# ── kronoloji ───────────────────────────────────────────────────────────────
def test_cizelge_tarih_sirasiyla_ve_dayanagiyla_kurulur(tmp_path):
    kod, out, err = _kos(["--vakia", _vakia(tmp_path, [O2, O1])])
    assert kod == 0, err
    satirlar = _satirlar(out)
    assert len(satirlar) == 2
    assert "05.01.2099" in satirlar[0] and "Kira sözleşmesi imzalandı" in satirlar[0]
    assert "Ek-2 kira sözleşmesi" in satirlar[0]
    assert "10.03.2099" in satirlar[1] and "Ek-3 ihtarname" in satirlar[1]
    assert "| Tarih |" in out and "Dayanak" in out


def test_delil_bagi_olmayan_olay_cizelgeye_GIRMEZ_ve_bulgu_sayilir(tmp_path):
    kod, out, err = _kos(["--vakia", _vakia(tmp_path, [O1, O2, O3])])
    assert kod == 1
    assert "Kurgusal ödeme yapılmadı" not in out and len(_satirlar(out)) == 2
    assert "DELİL BAĞI YOK" in err and "O3" in err


def test_tarihi_okunamayan_olay_cizelgeye_GIRMEZ(tmp_path):
    kod, out, err = _kos(["--vakia", _vakia(tmp_path, [O1, O5])])
    assert kod == 1 and "Tarihi bozuk kurgusal olay" not in out
    assert "TARİHİ OKUNAMADI" in err and "O5" in err


def test_hicbir_iddiayi_desteklemeyen_olay_VARSAYILAN_disarida(tmp_path):
    """Dış çıktı müvekkil lehine kurulur: desteklemeyen olay ancak avukat kararıyla girer."""
    vakia = _vakia(tmp_path, [O1, O2, O4])
    kod, out, err = _kos(["--vakia", vakia])
    assert kod == 0, "desteklemeyen olay bulgu değil bilgidir"
    assert "Taraflar kurgusal görüşme yaptı" not in out
    assert "HİÇBİR İDDİAYI DESTEKLEMİYOR" in err and "--tum-olaylar" in err
    kod, out, _ = _kos(["--vakia", vakia, "--tum-olaylar"])
    assert kod == 0 and "Taraflar kurgusal görüşme yaptı" in out and len(_satirlar(out)) == 3


def test_tum_olaylar_bayragi_DELILSIZ_olayi_yine_almaz(tmp_path):
    kod, out, _ = _kos(["--vakia", _vakia(tmp_path, [O1, O3]), "--tum-olaylar"])
    assert kod == 1 and "Kurgusal ödeme yapılmadı" not in out


def test_tablo_ayraci_ve_satir_kirigi_kacislanir(tmp_path):
    olay = _olay("O1", "2099-01-05", "Bedel 100 | 200 arasında\nbelirlendi", "Ek-2 | sözleşme")
    kod, out, _ = _kos(["--vakia", _vakia(tmp_path, [olay])])
    assert kod == 0
    satir = _satirlar(out)[0]
    assert "100 \\| 200 arasında belirlendi" in satir and "Ek-2 \\| sözleşme" in satir
    assert satir.count(" | ") == 3, "kaçışsız ayraç sütunu bölerdi: " + satir


def test_cizilecek_olay_yoksa_TEMIZ_DENMEZ(tmp_path):
    for olaylar in ([], [O3], [O5]):
        kod, out, err = _kos(["--vakia", _vakia(tmp_path, olaylar)])
        assert kod in (1, 3) and "✓" not in out + err, (olaylar, err)
        assert _satirlar(out) == []
    assert _kos(["--vakia", _vakia(tmp_path, [])])[0] == 3


def test_okunamayan_girdi_cikis_3(tmp_path):
    bozuk = tmp_path / "bozuk.json"
    bozuk.write_text("{ bu json değil", encoding="utf-8")
    liste = tmp_path / "liste.json"
    liste.write_text("[1, 2]", encoding="utf-8")
    for yol in (bozuk, liste, tmp_path / "yok.json"):
        kod, out, err = _kos(["--vakia", yol])
        assert kod == 3 and out == "" and "✓" not in err, yol


def test_cikti_dosyaya_yazilir_ve_girdinin_ustune_YAZILMAZ(tmp_path):
    vakia = _vakia(tmp_path, [O1, O2])
    cikti = tmp_path / "ek-kronoloji.md"
    kod, out, _ = _kos(["--vakia", vakia, "--cikti", cikti])
    assert kod == 0 and out == "" and "05.01.2099" in cikti.read_text(encoding="utf-8")
    once = vakia.read_bytes()
    kod, _out, _err = _kos(["--vakia", vakia, "--cikti", vakia])
    assert kod == 3 and vakia.read_bytes() == once
    assert sorted(p.name for p in tmp_path.iterdir()) == ["ek-kronoloji.md", "vakia.json"]


def test_cikti_verilmezse_DOSYA_YAZILMAZ(tmp_path):
    vakia = _vakia(tmp_path, [O1, O2, O3])
    _kos(["--vakia", vakia])
    assert [p.name for p in tmp_path.iterdir()] == ["vakia.json"]


def test_svg_gecerli_xml_ve_betiksiz(tmp_path):
    olay = _olay("O1", "2099-01-05", "Bedel <100> & \"özel\" koşul", "Ek-2 sözleşme")
    svg = tmp_path / "kronoloji.svg"
    kod, _out, err = _kos(["--vakia", _vakia(tmp_path, [olay, O2]), "--svg", svg])
    assert kod == 0, err
    kok = ET.parse(svg).getroot()
    assert kok.tag.endswith("svg")
    metin = "".join(kok.itertext())
    assert "05.01.2099" in metin and "Bedel <100> & \"özel\" koşul" in metin and "Ek-3 ihtarname" in metin
    assert "<script" not in svg.read_text(encoding="utf-8").lower()


def test_json_sayimlari_tasir(tmp_path):
    kod, out, _ = _kos(["--vakia", _vakia(tmp_path, [O1, O2, O3, O4, O5]), "--json"])
    veri = json.loads(out)
    assert kod == 1 and veri["sayimlar"] == {
        "olay": 5, "cizelgede": 2, "delilsiz": 1, "zayif_ispat": 0, "ic_not": 0,
        "tarihsiz": 1, "desteklemeyen": 1,
        "kenar": 0, "cetvelde": 0, "dayanaksiz_kenar": 0, "kesmeli_kenar": 0}


def test_cp1254_konsolda_COKMEZ(tmp_path):
    ortam = dict(os.environ, PYTHONIOENCODING="cp1254", PYTHONUTF8="0")
    kod, _out, err = _kos(["--vakia", _vakia(tmp_path, [O1, O2])], ortam=ortam, utf8=False)
    assert kod == 0 and "Traceback" not in err, err


# ── ilişki cetveli ──────────────────────────────────────────────────────────
def _graf(tmp_path, kenarlar):
    yol = tmp_path / "graf.json"
    yol.write_text(json.dumps({
        "dugumler": [
            {"id": "k1", "tip": "gercek_kisi", "usul_rolu": "davali", "ad": "Kurgusal Kiracı"},
            {"id": "s1", "tip": "tuzel_kisi", "ad": "Kurgusal Yapı A.Ş."},
            {"id": "d1", "tip": "delil", "ad": "Ek-4 ticaret sicili kaydı"},
            {"id": "z1", "tip": "olay", "ad": "Kurgusal zarar"}],
        "kenarlar": kenarlar}, ensure_ascii=False), encoding="utf-8")
    return yol


TEMSIL = {"kaynak": "k1", "hedef": "s1", "kategori": "iliski", "tur": "temsil",
          "dayanak_delil": ["d1"], "dogrulama": "teyitli"}
DAYANAKSIZ = {"kaynak": "s1", "hedef": "k1", "kategori": "iliski", "tur": "ortaklik",
              "dayanak_delil": [], "dogrulama": "iddia"}
OLMAYAN_DELIL = {"kaynak": "s1", "hedef": "k1", "kategori": "iliski", "tur": "muvazaa",
                 "dayanak_delil": ["yok9"], "dogrulama": "iddia"}
KESMELI = {"kaynak": "k1", "hedef": "z1", "kategori": "illiyet", "tur": "kusur_zarar",
           "dayanak_delil": ["d1"], "kesme_flag": "medeni:mucbir_sebep"}
ILLIYET = {"kaynak": "k1", "hedef": "z1", "kategori": "illiyet", "tur": "sebep_zarar",
           "dayanak_delil": ["d1"], "dogrulama": "teyitli"}


def test_iliski_cetveli_dayanakli_kenari_adlariyla_yazar(tmp_path):
    kod, out, err = _kos(["--vakia", _vakia(tmp_path, [O1]), "--graf", _graf(tmp_path, [TEMSIL]),
                          "--iliski-dis-cikti"])
    assert kod == 0, err
    assert "İLİŞKİ CETVELİ" in out
    satir = [s for s in out.splitlines() if "temsil" in s][0]
    assert "Kurgusal Kiracı" in satir and "Kurgusal Yapı A.Ş." in satir and "Ek-4 ticaret sicili kaydı" in satir


def test_dayanaksiz_kenar_cetvele_GIRMEZ_ve_bulgu_sayilir(tmp_path):
    for kenar in (DAYANAKSIZ, OLMAYAN_DELIL):
        kod, out, err = _kos(["--vakia", _vakia(tmp_path, [O1]), "--graf",
                              _graf(tmp_path, [TEMSIL, kenar]), "--iliski-dis-cikti"])
        assert kod == 1 and kenar["tur"] not in out and "DAYANAK DELİLİ YOK" in err, kenar


def test_illiyet_kenari_ancak_istenirse_ve_kesmeli_kenar_HIC_girmez(tmp_path):
    vakia = _vakia(tmp_path, [O1])
    graf = _graf(tmp_path, [TEMSIL, ILLIYET, KESMELI])
    kod, out, err = _kos(["--vakia", vakia, "--graf", graf, "--iliski-dis-cikti"])
    assert kod == 0 and "sebep_zarar" not in out and "kusur_zarar" not in out
    kod, out, err = _kos(["--vakia", vakia, "--graf", graf, "--kategori", "hepsi", "--iliski-dis-cikti"])
    assert kod == 0 and "sebep_zarar" in out and "kusur_zarar" not in out
    assert "KESME SAVUNMASI" in err, "kesmeli kenarın dışarıda bırakıldığı söylenmeli"


def test_graf_okunamazsa_cikis_3_ve_cizelge_BASILMAZ(tmp_path):
    bozuk = tmp_path / "graf.json"
    bozuk.write_text("{ bozuk", encoding="utf-8")
    kod, out, _ = _kos(["--vakia", _vakia(tmp_path, [O1]), "--graf", bozuk])
    assert kod == 3 and out == ""
