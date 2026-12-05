# -*- coding: utf-8 -*-
"""DIŞ GÖNDERİM ONAYI — müvekkil metni dış araca yalnız avukatın izin penceresindeki onayıyla gider.

NEDEN VAR — ölçüm ve karar (2026-12-01, ilk canlı test):
teslim paketi UDF kapısında (Layer 0) durunca model `udf_yaz.py`yi modül olarak içe aktarıp
`npx_ile_udf_uret` / `npx_ile_udf_oku` işlevlerini DOĞRUDAN çağırdı; dilekçenin üç sürümü dış
araca (udf-cli) gitti, istisna kaydı / üretim makbuzu / mühür aynı yoldan basıldı. Yalnız ilk
gönderim için sohbette onay vardı; sonraki ikisinde model o onayı yeni sürüme kendisi genişletti.
Kapı yalnız komut satırındaydı.

Avukat aynı gün 2026-10-05 tarihli "katı engel, onay bayrağı yok" kararını DEĞİŞTİRDİ: onaylı yol
olsun; ama onay modelin beyanına değil izin penceresindeki tıklamaya dayansın, dosyanın özetine
bağlansın (yeni sürüm = yeni onay), makbuz ve mühür yalnız resmî yoldan basılsın.

Bu dosya BETİK tarafını kilitler (kanca tarafı: tests/test_dis_gonderim_kilidi.py):
- İzin defteri (`_oa/defter/dis-gonderim-izinleri.jsonl`, append-only): `istendi` satırını KANCA
  yazar; betik yalnız okur ve `kullanildi` satırı ekler. İzin taslağın sha256'sına bağlıdır,
  tek kullanımlıktır ve kısa ömürlüdür.
- İçerik dış araca çıkan ÜÇ işlev (html2udf, udf2md, docx2udf) Layer 0'ı KENDİSİ koşar; geçerli
  izin yoksa aracı HİÇ çağırmaz. Temiz içerikte davranış değişmez.
- `--dis-gonderim-onayi` bayrağı tek başına YETMEZ: kanca sormadıysa izin kaydı yoktur, betik
  reddeder (fail-closed). Bayrak yoksa eski katı engel aynen sürer.
- Onaylı gönderimde istisna kaydını betik yazar: onay «izin-penceresi», izin numarası ve özetle.

Sentetik fikstür — gerçek müvekkil verisi yok (anayasa m.7). AĞ YOK: dış araç yerine çağrıyı
kaydeden sahte bir komut kullanılır.
"""
import datetime
import hashlib
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
import zipfile

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
UDF_YAZ = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-dilekce" / "scripts" / "udf_yaz.py"

KIRLI = ("KURGU ASLİYE TİCARET MAHKEMESİ'NE\n\nDOSYA NO: 2099/123 Esas\nDAVACI: Kurgu A.Ş.\n"
         "DAVALI: Kurgu Sigorta A.Ş.\n\nAÇIKLAMALAR\n1. Kurgu açıklama.\n\n"
         "NETİCE-İ TALEP: Davanın kabulüne karar verilmesini arz ederiz.\n")
TEMIZ = "Kurgu not\n\nBu metin yalnız genel bir açıklamadır.\n"


@pytest.fixture(scope="module")
def uy():
    spec = importlib.util.spec_from_file_location("_uy_dis_gonderim", UDF_YAZ)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sha(yol):
    return hashlib.sha256(pathlib.Path(yol).read_bytes()).hexdigest()


def _kok(tmp_path, metin=KIRLI):
    kok = tmp_path / "kurgu-dava"
    (kok / "_oa" / "defter").mkdir(parents=True)
    (kok / "_oa" / "cikti").mkdir()
    taslak = kok / "_oa" / "cikti" / "08-dilekce-taslak-v1.md"
    taslak.write_text(metin, encoding="utf-8")
    return kok, taslak


def _defter(kok):
    return kok / "_oa" / "defter" / "dis-gonderim-izinleri.jsonl"


def _istendi(kok, taslak, no="a1b2c3d4e5f6", saniye_once=5, sha=None):
    """KANCANIN yazdığı satırın aynısı (test, kancayı taklit eder)."""
    zaman = (datetime.datetime.now() - datetime.timedelta(seconds=saniye_once)).isoformat(timespec="seconds")
    kayit = {"zaman": zaman, "tip": "istendi", "no": no, "taslak": "_oa/cikti/" + taslak.name,
             "taslak_sha256": sha or _sha(taslak), "hedef": "udf-cli", "siniflar": "ASK: kurgu"}
    with open(_defter(kok), "a", encoding="utf-8") as f:
        f.write(json.dumps(kayit, ensure_ascii=False) + "\n")
    return no


def _satirlar(kok):
    yol = _defter(kok)
    if not yol.exists():
        return []
    return [json.loads(s) for s in yol.read_text(encoding="utf-8").splitlines() if s.strip()]


@pytest.fixture()
def sahte_npx(tmp_path):
    """Dış aracın yerine geçen komut: çağrıyı `cagri.log`a yazar; `html2udf`ta çıktı dosyasını
    (asgari bir zip) üretir, `udf2md`de kısa bir metin basar. Ağa çıkmaz."""
    dizin = tmp_path / "sahte-arac"
    dizin.mkdir()
    log = dizin / "cagri.log"
    betik = dizin / "sahte_npx.py"
    betik.write_text(
        "import sys, zipfile\n"
        "a = sys.argv[1:]\n"
        "open(%r, 'a', encoding='utf-8').write(' '.join(a) + '\\n')\n"
        "if 'html2udf' in a:\n"
        "    with zipfile.ZipFile(a[-1], 'w') as z:\n"
        "        z.writestr('content.xml', '<template><content><![CDATA[kurgu]]></content></template>')\n"
        "elif 'udf2md' in a:\n"
        "    print('kurgu geri okuma metni ' * 20)\n"
        "elif '-input' in a:\n"
        "    cikti = a[a.index('-output') + 1] if '-output' in a else a[a.index('-input') + 1].rsplit('.', 1)[0] + '.udf'\n"
        "    with zipfile.ZipFile(cikti, 'w') as z:\n"
        "        z.writestr('content.xml', '<template/>')\n" % str(log), encoding="utf-8")
    if os.name == "nt":
        komut = dizin / "sahte-npx.cmd"
        komut.write_text('@echo off\r\n"%s" "%s" %%*\r\n' % (sys.executable, betik), encoding="utf-8")
    else:
        komut = dizin / "sahte-npx"
        komut.write_text('#!/bin/sh\nexec "%s" "%s" "$@"\n' % (sys.executable, betik), encoding="utf-8")
        komut.chmod(0o755)
    return str(komut), log


def _cagrilar(log):
    return log.read_text(encoding="utf-8").splitlines() if log.exists() else []


# ── 1. İzin defteri ──────────────────────────────────────────────────────────

def test_izin_yoksa_bulunmaz_ve_neden_soylenir(uy, tmp_path):
    kok, taslak = _kok(tmp_path)
    no, neden = uy.dis_gonderim_izni_bul(str(kok), _sha(taslak))
    assert no is None and "izin kaydı yok" in neden


def test_taze_izin_bulunur(uy, tmp_path):
    kok, taslak = _kok(tmp_path)
    _istendi(kok, taslak, no="aaaa11112222")
    assert uy.dis_gonderim_izni_bul(str(kok), _sha(taslak))[0] == "aaaa11112222"


def test_izin_baska_surume_gecmez(uy, tmp_path):
    """Canlıdaki genişletme: v1 için alınan onay v2'ye uygulanamaz."""
    kok, taslak = _kok(tmp_path)
    _istendi(kok, taslak)
    taslak.write_text(KIRLI + "\nSonradan eklenen kurgu paragraf.\n", encoding="utf-8")
    no, neden = uy.dis_gonderim_izni_bul(str(kok), _sha(taslak))
    assert no is None and "bu sürüm" in neden


def test_suresi_gecen_izin_gecersiz(uy, tmp_path):
    kok, taslak = _kok(tmp_path)
    _istendi(kok, taslak, saniye_once=uy.DIS_GONDERIM_IZIN_OMRU_SN + 30)
    no, neden = uy.dis_gonderim_izni_bul(str(kok), _sha(taslak))
    assert no is None and "süresi" in neden


def test_izin_tek_kullanimliktir(uy, tmp_path):
    kok, taslak = _kok(tmp_path)
    no = _istendi(kok, taslak)
    uy.dis_gonderim_izni_kullan(str(kok), no, _sha(taslak))
    assert [s["tip"] for s in _satirlar(kok)] == ["istendi", "kullanildi"]
    no2, neden = uy.dis_gonderim_izni_bul(str(kok), _sha(taslak))
    assert no2 is None and "kullanılmış" in neden


def test_bozuk_satir_izin_sayilmaz_ve_cokertmez(uy, tmp_path):
    kok, taslak = _kok(tmp_path)
    _defter(kok).write_text("{bozuk json\n\n" + json.dumps({"tip": "istendi", "no": "x"}) + "\n"
                            + json.dumps([1, 2]) + "\n", encoding="utf-8")
    assert uy.dis_gonderim_izni_bul(str(kok), _sha(taslak))[0] is None
    assert uy.dis_gonderim_izni_bul(str(tmp_path / "yok"), "0" * 64)[0] is None


# ── 2. İşlev düzeyinde kapı: canlıdaki yol ───────────────────────────────────

def _html(uy, tmp_path, metin):
    html = tmp_path / "giden.html"
    html.write_text(uy.md_html_uret(metin), encoding="utf-8")
    return str(html)


def test_ic_islev_dogrudan_cagrilinca_kirli_metni_gondermez(uy, tmp_path, sahte_npx):
    """Canlıda model tam bunu yaptı. Araç HİÇ çağrılmamalı, dosya yazılmamalı."""
    komut, log = sahte_npx
    cikti = tmp_path / "x.udf"
    sonuc = uy.npx_ile_udf_uret(_html(uy, tmp_path, KIRLI), str(cikti), npx_yolu=komut)
    assert sonuc["basarili"] is False and "LAYER 0" in sonuc["hata"]
    assert _cagrilar(log) == [] and not cikti.exists()


def test_ic_islev_temiz_metni_eskisi_gibi_gonderir(uy, tmp_path, sahte_npx):
    komut, log = sahte_npx
    cikti = tmp_path / "x.udf"
    sonuc = uy.npx_ile_udf_uret(_html(uy, tmp_path, TEMIZ), str(cikti), npx_yolu=komut)
    assert sonuc["basarili"] is True and cikti.exists()
    assert len(_cagrilar(log)) == 1 and "html2udf" in _cagrilar(log)[0]


def test_ic_islev_gecerli_izinle_gonderir_gecersiz_izinle_gondermez(uy, tmp_path, sahte_npx):
    komut, log = sahte_npx
    kok, taslak = _kok(tmp_path)
    html = _html(uy, tmp_path, KIRLI)
    izin = {"kok": str(kok), "taslak_yol": str(taslak)}
    assert uy.npx_ile_udf_uret(html, str(tmp_path / "a.udf"), npx_yolu=komut, izin=izin)["basarili"] is False
    assert _cagrilar(log) == [], "izin defterinde kayıt yokken uydurma izin nesnesi yetmemeli"
    _istendi(kok, taslak)
    assert uy.npx_ile_udf_uret(html, str(tmp_path / "a.udf"), npx_yolu=komut, izin=izin)["basarili"] is True
    assert len(_cagrilar(log)) == 1


def test_resmi_okuyucu_islevi_de_kirli_icerigi_gondermez(uy, tmp_path, sahte_npx):
    komut, log = sahte_npx
    udf = tmp_path / "kirli.udf"
    with zipfile.ZipFile(udf, "w") as z:
        z.writestr("content.xml", "<template><content><![CDATA[%s]]></content></template>" % KIRLI)
    r = uy.npx_ile_udf_oku(str(udf), npx_yolu=komut)
    assert r["calisti"] is False and "LAYER 0" in r["hata"] and _cagrilar(log) == []


def test_docx_islevi_de_kirli_belgeyi_gondermez(uy, tmp_path, sahte_npx):
    komut, log = sahte_npx
    docx = tmp_path / "kirli.docx"
    with zipfile.ZipFile(docx, "w") as z:
        z.writestr("word/document.xml", "<w:document>" + "".join(
            "<w:p><w:r><w:t>%s</w:t></w:r></w:p>" % s for s in KIRLI.splitlines() if s) + "</w:document>")
    sonuc = uy.docx2udf_ile_uret(str(docx), str(tmp_path / "kirli.udf"), npx_yolu=komut)
    assert sonuc["basarili"] is False and "LAYER 0" in sonuc["aciklama"] and _cagrilar(log) == []


# ── 3. Komut satırı: bayrak tek başına yetmez ────────────────────────────────

def _cli(kok, taslak, komut, *ek):
    cp = subprocess.run([sys.executable, str(UDF_YAZ), "--girdi", str(taslak), "--cikti",
                         str(taslak.with_suffix(".udf")), "--kok", str(kok), "--npx", komut, *ek],
                        capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=str(kok))
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def test_bayraksiz_kati_engel_aynen_surer(uy, tmp_path, sahte_npx):
    komut, log = sahte_npx
    kok, taslak = _kok(tmp_path)
    _istendi(kok, taslak)                                  # izin olsa bile: bayrak yoksa gönderilmez
    kod, out = _cli(kok, taslak, komut)
    assert kod == uy.LAYER0_CIKIS and "GÖNDERİLMEDİ" in out
    assert _cagrilar(log) == [] and not taslak.with_suffix(".udf").exists()


def test_bayrak_var_izin_yok_reddedilir(uy, tmp_path, sahte_npx):
    """Kanca çalışmıyorsa ya da avukata hiç sorulmadıysa izin kaydı yoktur → fail-closed."""
    komut, log = sahte_npx
    kok, taslak = _kok(tmp_path)
    kod, out = _cli(kok, taslak, komut, "--dis-gonderim-onayi")
    assert kod == uy.LAYER0_CIKIS and "izin kaydı yok" in out
    assert _cagrilar(log) == []


def test_bayrak_ve_izinle_gonderilir_kayit_betikce_yazilir_izin_tuketilir(uy, tmp_path, sahte_npx):
    komut, log = sahte_npx
    kok, taslak = _kok(tmp_path)
    no = _istendi(kok, taslak, no="feedc0de1234")
    kod, out = _cli(kok, taslak, komut, "--dis-gonderim-onayi")
    cagrilar = _cagrilar(log)
    assert any("html2udf" in c for c in cagrilar), out[-1200:]
    assert taslak.with_suffix(".udf").exists()
    assert "ONAYLI DIŞ GÖNDERİM" in out and no in out
    istisna = [json.loads(s) for s in (kok / "_oa" / "defter" / "istisna-kayitlari.jsonl")
               .read_text(encoding="utf-8").splitlines() if s.strip()]
    onay = [k for k in istisna if k["tur"] == "layer0-dis-arac-avukat-onayi"]
    assert len(onay) == 1
    assert onay[0]["onay"] == "izin-penceresi" and onay[0]["izin_no"] == no
    assert onay[0]["taslak_sha256"] == _sha(taslak) and onay[0]["imza"] == "udf_yaz.py"
    assert [s["tip"] for s in _satirlar(kok)] == ["istendi", "kullanildi"]
    # aynı izinle ikinci gönderim yok
    kod2, out2 = _cli(kok, taslak, komut, "--dis-gonderim-onayi")
    assert kod2 == uy.LAYER0_CIKIS and "kullanılmış" in out2
    assert len(_cagrilar(log)) == len(cagrilar)


def test_temiz_taslakta_bayrak_gereksiz_ve_davranis_degismez(uy, tmp_path, sahte_npx):
    komut, log = sahte_npx
    kok, taslak = _kok(tmp_path, metin=TEMIZ)
    kod, out = _cli(kok, taslak, komut)
    assert any("html2udf" in c for c in _cagrilar(log)), out[-800:]
    assert not (kok / "_oa" / "defter" / "istisna-kayitlari.jsonl").exists() or \
        "layer0-dis-arac-avukat-onayi" not in (kok / "_oa" / "defter" / "istisna-kayitlari.jsonl").read_text(encoding="utf-8")


def test_yonlendirme_metni_yeni_karari_soyler(uy):
    """2026-10-05 «onay bayrağı yok» kararı 2026-12-01'de değişti; metin bayat kalmasın."""
    assert "onay bayrağı yok" not in uy._LAYER0_YOL
    assert "--dis-gonderim-onayi" in uy._LAYER0_YOL and "izin penceresi" in uy._LAYER0_YOL
