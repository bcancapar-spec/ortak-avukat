# -*- coding: utf-8 -*-
"""ALINTIYI KOD KURAR — `alinti_kur.py` (alıntı metnini model yazmaz, kaynaktan script alır).

NEDEN VAR (anayasa m.4, m.5): alıntı sadakati kapısı (`alinti_sadakat.py`) yanlış aktarılmış
alıntıyı SONRADAN yakalar. Yapısal çözüm bir adım öncesidir: model alıntının metnini hiç
yazmaz; kaynağı ve pasajın baş / son sözcüklerini gösterir, metni script kaynaktan alır.
Yanlış aktarma böylece ifade edilemez hâle gelir. Dünya taramasındaki iki ayrı hukuk
sisteminde görülen desenin Türk dilekçe yazımına uyarlanmasıdır: alıntı yalnız diske
inmiş kaynaktan (resmî kaynak dökümü, alım metni) kurulur; şapka, noktalama ve yazım
kaynaktaki gibi kalır (dilekçedeki şapkasız yazım kuralı birebir alıntıyı kapsamaz).

Sözleşme:
  · `--cikar`: çapalar arasındaki pasaj kaynaktaki karakterlerle basılır (yalnız satır
    kırıkları boşluğa iner); stdout'ta YALNIZ tırnaklı alıntı vardır.
  · Çapa bulunamazsa, birden çok yerde geçiyorsa ya da pasaj çok uzunsa alıntı ÜRETİLMEZ
    (çıkış 1). Kaynak sayılmayan yer (`_oa/cikti`, ikili dosya, olmayan dosya) çıkış 3.
  · `--yerlestir`: taslaktaki `{{ALINTI kaynak="…" bas="…" son="…"}}` işaretleri alıntıya
    çevrilip AYRI dosyaya yazılır; tek işaret bile kurulamazsa çıktı HİÇ yazılmaz.
  · Kurulan her alıntı `alinti_sadakat.py`den BIREBIR geçer; yerleştirilmemiş işaret
    taşıyan taslağı `alinti_sadakat.py` bulgu sayar.

Metinler kurgusaldır; gerçek karar ya da dosya yoktur.
"""
import json
import os
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
BETIKLER = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-kontrol" / "scripts"
KUR = BETIKLER / "alinti_kur.py"
SADAKAT = BETIKLER / "alinti_sadakat.py"
DOKUM = "_oa/teyit/dokum/karar-kurgusal.md"

KARAR = ("KURGUSAL MAHKEME 99. DAİRE\nE. 0000/0 K. 0000/0\n\n"
         "Dava konusu olayda, ilanda aranan ek koşulun hangi ihtiyaçtan doğduğu somut bilgi ve\n"
         "belgeyle ortaya konulamamıştır. Bu durumda ek koşulun kişiyi tarif eder nitelikte\n"
         "olduğu sonucuna varılmıştır.\n\n"
         "Öte yandan hâkim, takdir yetkisini kamu yararı amacıyla kullanmak zorundadır. "
         "Bu durumda işlemin iptali gerekir.\n\n"
         "Mahkeme, davalının \"süre geçmiştir\" yolundaki savunmasına itibar etmemiştir.\n")


def _kok(tmp_path):
    (tmp_path / "_oa" / "teyit" / "dokum").mkdir(parents=True)
    (tmp_path / DOKUM).write_text(KARAR, encoding="utf-8")
    return tmp_path


def _kos(betik, args, ortam=None, utf8=True):
    komut = [sys.executable] + (["-X", "utf8"] if utf8 else []) + [str(betik)] + [str(a) for a in args]
    cp = subprocess.run(komut, capture_output=True, text=True, encoding="utf-8",
                        errors="replace", env=ortam)
    return cp.returncode, cp.stdout or "", cp.stderr or ""


def _cikar(kok, bas, son, *ek, kaynak=DOKUM):
    return _kos(KUR, ["--cikar", "--kok", kok, "--kaynak", kaynak, "--bas", bas, "--son", son, *ek])


def _sadakat(kok, taslak):
    return _kos(SADAKAT, ["--taslak", taslak, "--kok", kok])


def _agac(kok):
    return sorted((str(p.relative_to(kok)), p.stat().st_size) for p in kok.rglob("*") if p.is_file())


# ── --cikar ─────────────────────────────────────────────────────────────────
def test_cikar_pasaji_kaynaktaki_karakterlerle_basar(tmp_path):
    kok = _kok(tmp_path)
    once = _agac(kok)
    kod, out, err = _cikar(kok, "ek koşulun hangi", "ortaya konulamamıştır.")
    assert kod == 0, err
    assert out == ('"ek koşulun hangi ihtiyaçtan doğduğu somut bilgi ve belgeyle ortaya '
                   'konulamamıştır."\n')
    assert "karar-kurgusal.md" in err and "satır" in err
    assert _agac(kok) == once, "--cikar dosya yazmaz"


def test_cikar_sapkayi_KORUR(tmp_path):
    kod, out, _ = _cikar(_kok(tmp_path), "Öte yandan hâkim", "zorundadır.")
    assert kod == 0 and "hâkim" in out and "hakim," not in out


def test_kurulan_alinti_sadakat_denetiminden_BIREBIR_gecer(tmp_path):
    kok = _kok(tmp_path)
    _, out, _ = _cikar(kok, "Öte yandan hâkim", "zorundadır.")
    taslak = kok / "taslak.md"
    taslak.write_text("Karar şöyledir:\n\n" + out, encoding="utf-8")
    kod, rapor, _ = _sadakat(kok, taslak)
    assert kod == 0 and "BIREBIR" in rapor, rapor


def test_bas_capasi_yoksa_alinti_URETILMEZ(tmp_path):
    kod, out, err = _cikar(_kok(tmp_path), "kaynakta hiç geçmeyen söz", "zorundadır.")
    assert kod == 1 and out == "" and "BAŞ ÇAPASI" in err


def test_yazim_farki_ipucu_verilir(tmp_path):
    kod, out, err = _cikar(_kok(tmp_path), "ÖTE YANDAN HÂKİM", "zorundadır.")
    assert kod == 1 and out == ""
    assert "yazım" in err, "çapa yalnız büyük-küçük harf yönünden ayrışıyorsa bu söylenmeli"


def test_capa_birden_cok_yerdeyse_SIRA_ister(tmp_path):
    kok = _kok(tmp_path)
    kod, out, err = _cikar(kok, "Bu durumda", "gerekir.")
    assert kod == 1 and out == "" and "2 yerde" in err and "--sira" in err
    kod, out, err = _cikar(kok, "Bu durumda", "gerekir.", "--sira", "2")
    assert kod == 0 and out == '"Bu durumda işlemin iptali gerekir."\n', err


def test_son_capasi_bastan_sonra_yoksa_URETILMEZ(tmp_path):
    kod, out, err = _cikar(_kok(tmp_path), "Öte yandan hâkim", "ek koşulun hangi")
    assert kod == 1 and out == "" and "SON ÇAPASI" in err


def test_cok_uzun_pasaj_URETILMEZ(tmp_path):
    kod, out, err = _cikar(_kok(tmp_path), "Dava konusu olayda", "gerekir.", "--azami-kelime", "10")
    assert kod == 1 and out == "" and "ÇOK UZUN" in err


def test_kaynak_sayilmayan_yerden_alinti_KURULMAZ(tmp_path):
    kok = _kok(tmp_path)
    (kok / "_oa" / "cikti").mkdir()
    (kok / "_oa" / "cikti" / "taslak-kopya.md").write_text(KARAR, encoding="utf-8")
    (kok / "ek.pdf").write_bytes(b"%PDF-1.4 kurgusal")
    for kaynak in ("_oa/cikti/taslak-kopya.md", "ek.pdf", "yok.md"):
        kod, out, err = _cikar(kok, "Öte yandan hâkim", "zorundadır.", kaynak=kaynak)
        assert kod == 3 and out == "", (kaynak, err)


# ── tırnak: dış tırnak HEP düz çift tırnak, iç tırnak tek tırnak ─────────────
# NEDEN VAR (avukat talimatı, 2026-12-08): « ve » işaretleri dilekçede ASLA kullanılmaz.
# Bu motor, içinde " geçen pasajı « » ile sarıyor ve işareti dilekçeye kendisi sokuyordu.
# Sarmalayıcı artık hep düz çift tırnaktır; pasajın içindeki çift tırnak türevleri (kaynakta
# « » ya da kıvrık tırnak olsa bile) tek tırnağa iner. `alinti_sadakat.py` tırnak
# türevlerini tek sınıfa indirdiği için alıntı yine BİREBİR sayılır.
ACILI_DOKUM = "_oa/teyit/dokum/karar-kurgusal-tirnakli.md"
ACILI_KARAR = ("KURGUSAL MAHKEME 98. DAİRE\nE. 0000/1 K. 0000/1\n\n"
               "Daire, sözleşmedeki «cezai şart» kaydını ve “fahiş” nitelemesini birlikte\n"
               "değerlendirmiş, davacının „ifa imkânsızdır‟ yolundaki savunmasını yerinde "
               "görmemiştir.\n")
IC_TIRNAKLI_ALINTI = ("\"Mahkeme, davalının 'süre geçmiştir' yolundaki savunmasına itibar "
                      "etmemiştir.\"")
ACILI_KAYNAKTAN_ALINTI = ("\"Daire, sözleşmedeki 'cezai şart' kaydını ve 'fahiş' nitelemesini "
                          "birlikte değerlendirmiş, davacının 'ifa imkânsızdır' yolundaki "
                          "savunmasını yerinde görmemiştir.\"")


def test_ic_tirnak_tasiyan_pasaj_DUZ_CIFT_TIRNAKLA_sarilir_ic_tirnak_TEK_tirnaga_iner(tmp_path):
    kok = _kok(tmp_path)
    kod, out, err = _cikar(kok, "Mahkeme, davalının", "itibar etmemiştir.")
    assert kod == 0, err
    assert out == IC_TIRNAKLI_ALINTI + "\n", out
    taslak = kok / "taslak.md"
    taslak.write_text(out, encoding="utf-8")
    kod, rapor, _ = _sadakat(kok, taslak)
    assert kod == 0 and "BIREBIR" in rapor, rapor


def test_kaynaktaki_ACILI_ve_kivrik_tirnak_alintida_TEK_tirnaga_iner(tmp_path):
    kok = _kok(tmp_path)
    (kok / ACILI_DOKUM).write_text(ACILI_KARAR, encoding="utf-8")
    kod, out, err = _cikar(kok, "Daire, sözleşmedeki", "görmemiştir.", kaynak=ACILI_DOKUM)
    assert kod == 0, err
    assert out == ACILI_KAYNAKTAN_ALINTI + "\n", out
    taslak = kok / "taslak.md"
    taslak.write_text(out, encoding="utf-8")
    kod, rapor, _ = _sadakat(kok, taslak)
    assert kod == 0 and "BIREBIR" in rapor, rapor


def test_json_metin_KAYNAGIN_SOZUDUR_tirnakli_dilekceye_girecek_bicimdir(tmp_path):
    kod, out, _ = _cikar(_kok(tmp_path), "Mahkeme, davalının", "itibar etmemiştir.", "--json")
    veri = json.loads(out)
    assert kod == 0 and veri["durum"] == "tamam", veri
    assert '"süre geçmiştir"' in veri["metin"], "metin alanı kaynağın sözüdür; çevrilmez"
    assert veri["tirnakli"] == IC_TIRNAKLI_ALINTI
    assert veri["surum"] == 2, "tirnakli alanının biçimi değişti; şema sürümü artmalı"


def test_alim_metninden_kurulan_alintida_OCR_notu(tmp_path):
    kok = _kok(tmp_path)
    (kok / "_oa" / "metin").mkdir()
    (kok / "_oa" / "metin" / "001-evrak.md").write_text(KARAR, encoding="utf-8")
    kod, _out, err = _cikar(kok, "Öte yandan hâkim", "zorundadır.", kaynak="_oa/metin/001-evrak.md")
    assert kod == 0 and "OCR" in err


def test_cikar_json_asil_alanlari_tasir(tmp_path):
    kod, out, _ = _cikar(_kok(tmp_path), "Öte yandan hâkim", "zorundadır.", "--json")
    veri = json.loads(out)
    assert kod == 0 and veri["durum"] == "tamam" and veri["kaynak"].endswith("karar-kurgusal.md")
    assert veri["metin"].startswith("Öte yandan hâkim") and veri["satir_bas"] >= 1


def test_cp1254_konsolda_COKMEZ(tmp_path):
    ortam = dict(os.environ, PYTHONIOENCODING="cp1254", PYTHONUTF8="0")
    kok = _kok(tmp_path)
    kod, _out, err = _kos(KUR, ["--cikar", "--kok", kok, "--kaynak", DOKUM, "--bas",
                                "Öte yandan hâkim", "--son", "zorundadır."], ortam=ortam, utf8=False)
    assert kod == 0 and "Traceback" not in err, err


# ── --yerlestir ─────────────────────────────────────────────────────────────
ISARET_1 = '{{ALINTI kaynak="%s" bas="ek koşulun hangi" son="ortaya konulamamıştır."}}' % DOKUM
ISARET_2 = '{{ALINTI kaynak="%s" bas="Bu durumda" son="gerekir." sira=2}}' % DOKUM
TASLAK = ("1. Karar şöyledir:\n\n" + ISARET_1 + "\n\n2. Sonuç bölümünde:\n\n" + ISARET_2
          + "\n\nBu karara göre işlem iptal edilmelidir.\n")


def _yerlestir(kok, taslak, cikti, *ek):
    return _kos(KUR, ["--yerlestir", "--kok", kok, "--taslak", taslak, "--cikti", cikti, *ek])


def test_yerlestir_isaretleri_alintiya_cevirir_ve_AYRI_dosyaya_yazar(tmp_path):
    kok = _kok(tmp_path)
    taslak, cikti = kok / "taslak.md", kok / "taslak-alintili.md"
    taslak.write_text(TASLAK, encoding="utf-8")
    kod, _out, err = _yerlestir(kok, taslak, cikti)
    assert kod == 0, err
    metin = cikti.read_text(encoding="utf-8")
    assert "{{ALINTI" not in metin
    assert '"ek koşulun hangi ihtiyaçtan doğduğu somut bilgi ve belgeyle ortaya konulamamıştır."' in metin
    assert '"Bu durumda işlemin iptali gerekir."' in metin
    assert metin.startswith("1. Karar şöyledir:") and metin.endswith("iptal edilmelidir.\n")
    assert taslak.read_text(encoding="utf-8") == TASLAK, "taslağın üzerine yazılmaz"
    assert _sadakat(kok, cikti)[0] == 0, "yerleştirilen alıntılar sadakat denetiminden geçmeli"


def test_tek_isaret_kurulamazsa_cikti_HIC_yazilmaz(tmp_path):
    kok = _kok(tmp_path)
    taslak, cikti = kok / "taslak.md", kok / "taslak-alintili.md"
    taslak.write_text(TASLAK + '\n{{ALINTI kaynak="%s" bas="hiç geçmeyen söz" son="gerekir."}}\n' % DOKUM,
                      encoding="utf-8")
    kod, _out, err = _yerlestir(kok, taslak, cikti)
    assert kod == 1 and not cikti.exists(), "yarım yerleştirilmiş taslak üretilmez"
    assert "satır" in err and "BAŞ ÇAPASI" in err


def test_bicimi_bozuk_isaret_bulgu_sayilir(tmp_path):
    kok = _kok(tmp_path)
    taslak, cikti = kok / "taslak.md", kok / "c.md"
    taslak.write_text('Karar:\n\n{{ALINTI kaynak="%s" bas="Bu durumda"}}\n' % DOKUM, encoding="utf-8")
    kod, _out, err = _yerlestir(kok, taslak, cikti)
    assert kod == 1 and not cikti.exists() and "BİÇİMİ BOZUK" in err


def test_cikti_taslakla_ayni_olamaz(tmp_path):
    kok = _kok(tmp_path)
    taslak = kok / "taslak.md"
    taslak.write_text(TASLAK, encoding="utf-8")
    kod, _out, _err = _yerlestir(kok, taslak, taslak)
    assert kod == 3 and taslak.read_text(encoding="utf-8") == TASLAK


def test_isaret_yoksa_cikti_yazilmaz_ve_TEMIZ_DENMEZ(tmp_path):
    kok = _kok(tmp_path)
    taslak, cikti = kok / "taslak.md", kok / "c.md"
    taslak.write_text("İşaretsiz düz metin.\n", encoding="utf-8")
    kod, _out, err = _yerlestir(kok, taslak, cikti)
    assert kod == 0 and not cikti.exists() and "İŞARET YOK" in err


def test_sadakat_denetimi_yerlestirilmemis_isareti_BULGU_sayar(tmp_path):
    """İşaretli taslak teslim edilemez: `alinti_sadakat.py` onu görünce çıkış 1 verir."""
    kok = _kok(tmp_path)
    taslak = kok / "taslak.md"
    taslak.write_text(TASLAK, encoding="utf-8")
    kod, rapor, _ = _sadakat(kok, taslak)
    assert kod == 1 and "YERLEŞTİRİLMEMİŞ" in rapor, rapor


def test_yerlestirilen_taslakta_ACILI_TIRNAK_YOK(tmp_path):
    """Toplu yol da aynı kurala bağlıdır: çıktı dosyasına « » girmez, alıntılar BİREBİR kalır."""
    kok = _kok(tmp_path)
    (kok / ACILI_DOKUM).write_text(ACILI_KARAR, encoding="utf-8")
    taslak, cikti = kok / "taslak.md", kok / "taslak-alintili.md"
    taslak.write_text(
        'Karar şöyledir:\n\n{{ALINTI kaynak="%s" bas="Mahkeme, davalının" son="itibar etmemiştir."}}'
        '\n\nBir başka kararda:\n\n{{ALINTI kaynak="%s" bas="Daire, sözleşmedeki" son="görmemiştir."}}\n'
        % (DOKUM, ACILI_DOKUM), encoding="utf-8")
    kod, _out, err = _yerlestir(kok, taslak, cikti)
    assert kod == 0, err
    metin = cikti.read_text(encoding="utf-8")
    assert IC_TIRNAKLI_ALINTI in metin and ACILI_KAYNAKTAN_ALINTI in metin, metin
    assert not set(metin) & set("«»“”„‟"), metin
    kod, rapor, _ = _sadakat(kok, cikti)
    assert kod == 0, rapor
