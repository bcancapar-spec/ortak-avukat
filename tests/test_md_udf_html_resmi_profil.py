# -*- coding: utf-8 -*-
"""md_udf_html.py — seçmeli RESMÎ YAZIŞMA biçim profili (avukat kararı 2026-12-15).

Profil yalnız taslakta `<!-- oa:bicim resmi-yazisma -->` işareti varsa açılır;
işaretsiz taslağın çıktısı bayt bayt eskisidir. Ölçütler Resmî Yazışmalarda
Uygulanacak Usul ve Esaslar Hakkında Yönetmelik'ten (CB Yönetmeliği 2646;
resmî metin mevzuat.gov.tr, 2026-12-15'te okundu):
  m.7    Times New Roman 12 punto (başlıklar dahil büyütülmez)
  m.14   muhatap büyük harfle ve ortalanarak
  m.15/3 yan başlıklardan sonraki iki nokta aynı hizada
  m.16/4 paragrafa 1,25 cm içeriden başlanır, iki yana yaslanır,
         paragraflar arasında satır boşluğu bırakılmaz
  m.16/9 alıntı tırnak içinde ve/veya italik
  m.17/1-2 imza: metinden 2-4 satır sonra, yazı alanının en sağında
         ortalanarak; önce ad soyad, altında unvan
Satır aralığı Yönetmelikte düzenlenmez; aile standardı 1,5 korunur.
Tamamen çevrimdışı/deterministik.
"""
import importlib.util
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = (REPO / "plugins" / "ortak-avukat" / "skills" / "oa-dilekce"
          / "scripts" / "md_udf_html.py")


def _load():
    spec = importlib.util.spec_from_file_location("md_udf_html_ry", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


mh = _load()

ISARET = "<!-- oa:bicim resmi-yazisma -->\n\n"

TASLAK = (
    "# DANIŞTAY 2. DAİRE BAŞKANLIĞINA\n\n"
    "**DOSYA NO** : 2026/1 Esas\n\n"
    "**KARŞI TARAF (DAVACI)** : Ad SOYAD – adres\n\n"
    "**AÇIKLAMALAR**\n\n"
    "### GİRİŞ: TEZ CÜMLESİ\n\n"
    "Birinci paragraf metni.\n\n"
    "\"birebir alıntı metni.\"\n\n"
    "şeklinde değerlendirme yapılmıştır.\n\n"
    "1. Birinci bent,\n\n"
    "2. İkinci bent,\n\n"
    "karar verilmesini saygıyla arz ederiz.\n\n"
    "<!-- oa:imza -->\n"
    "14.12.2026\n"
    "Av. Ad SOYAD\n"
    "Davacı Vekili\n"
)


def _p_stilleri(html):
    return re.findall(r'<p style="([^"]*)">(.*?)</p>', html, flags=re.S)


def _bul(html, parca):
    for stil, govde in _p_stilleri(html):
        if parca in govde:
            return stil, govde
    raise AssertionError("paragraf bulunamadı: %r" % parca)


# ── işaretsiz taslak: davranış değişmez ──────────────────────────────────

def test_isaretsiz_taslak_bayt_bayt_ayni():
    sade = TASLAK.replace("<!-- oa:imza -->\n", "")
    assert mh.donustur(sade) == mh.donustur(TASLAK), \
        "imza işareti profil kapalıyken çıktıyı değiştirmemeli"
    html = mh.donustur(sade)
    assert "35.43pt" not in html and "<tab/>" not in html


# ── profil açık ──────────────────────────────────────────────────────────

def test_isaret_ve_sentinel_ciktiya_sizmaz():
    html = mh.donustur(ISARET + TASLAK)
    assert "oa:bicim" not in html and "oa:imza" not in html
    assert "" not in html


def test_govde_paragrafi_125cm_girinti_bosluksuz():
    stil, _ = _bul(mh.donustur(ISARET + TASLAK), "Birinci paragraf metni.")
    assert "text-indent:35.43pt" in stil          # 1,25 cm
    assert "text-align:justify" in stil
    assert "margin-bottom:0pt" in stil and "margin-top:0pt" in stil
    assert "line-height:1.5" in stil


def test_muhatap_ortali_12_punto():
    html = mh.donustur(ISARET + TASLAK)
    stil, govde = _bul(html, "DANIŞTAY 2. DAİRE BAŞKANLIĞINA")
    assert "text-align:center" in stil
    assert "<strong>" in govde
    assert "font-size:14pt" not in govde and "font-size:13pt" not in govde


def test_kunye_satiri_iki_nokta_ayni_hizada():
    stil, govde = _bul(mh.donustur(ISARET + TASLAK), "KARŞI TARAF (DAVACI)")
    assert "tab-stops:155pt 165pt" in stil
    assert "margin-left:165pt" in stil and "text-indent:-165pt" in stil
    assert govde.startswith("<strong>KARŞI TARAF (DAVACI)</strong><tab/>:<tab/>")
    assert "Ad SOYAD – adres" in govde


def test_baslik_12_punto_kalin_girintili():
    html = mh.donustur(ISARET + TASLAK)
    for parca in ("AÇIKLAMALAR", "GİRİŞ: TEZ CÜMLESİ"):
        stil, govde = _bul(html, parca)
        assert "<strong>" in govde
        assert "font-size:13pt" not in govde
        assert "text-indent:35.43pt" in stil


def test_alinti_tirnakli_italik_iki_yandan_girintili():
    stil, govde = _bul(mh.donustur(ISARET + TASLAK), "birebir alıntı metni.")
    assert govde.startswith("<em>") and govde.endswith("</em>")
    assert "\"birebir alıntı metni.\"" in govde        # tırnak korunur
    assert "margin-left:35.43pt" in stil and "margin-right:35.43pt" in stil


def test_kucuk_harfle_baslayan_devam_cumlesi_girintisiz():
    stil, _ = _bul(mh.donustur(ISARET + TASLAK), "şeklinde değerlendirme")
    assert "text-indent:0pt" in stil


def test_numarali_bentler_paragraf_olur_numara_korunur():
    html = mh.donustur(ISARET + TASLAK)
    assert "<ol" not in html and "<li>" not in html
    stil, govde = _bul(html, "Birinci bent,")
    assert govde.startswith("1. ")
    assert "text-indent:35.43pt" in stil
    _, govde2 = _bul(html, "İkinci bent,")
    assert govde2.startswith("2. ")


def test_imza_blogu_sagda_ortali_ad_sonra_unvan():
    html = mh.donustur(ISARET + TASLAK)
    stiller = _p_stilleri(html)
    son3 = stiller[-3:]
    assert [g for _, g in son3] == ["14.12.2026", "Av. Ad SOYAD", "Davacı Vekili"]
    for stil, _ in son3:
        assert "text-align:center" in stil and "margin-left:255pt" in stil
    assert "margin-top:36pt" in son3[0][0]             # metinden iki satır sonra


def test_ham_kip_profili_yok_sayar():
    assert mh.donustur(ISARET + TASLAK, ham=True) == mh.donustur(TASLAK, ham=True)
