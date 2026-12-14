# -*- coding: utf-8 -*-
"""AÇILI TIRNAK YASAĞI: dilekçede « » yok (avukat lafzı, 2026-12-08).

NEDEN VAR: Avukat talimatı (2026-12-08): « ve » işaretleri dilekçelerde ASLA kullanılmaz;
alıntı düz çift tırnakla (") verilir, alıntının içindeki tırnak tek tırnak (') olur. İşareti
dilekçeye sokan araç `alinti_kur.py` idi (kilidi `test_alinti_kur.py`'de). Bu dosya elle
yazılanı yakalayan kapıyı kilitler: `dilekce_denetim.py` [Q] — BLOK sınıfı; kural "asla"
olduğu için avukat istisnasıyla da açılmaz (onarım tek hamledir: işaret değiştirilir).

Şapka kuralından farkı: alıntı içi MUAF DEĞİLDİR — işaret alıntının sözü değil
sarmalayıcısıdır; kaynaktaki « » de tek tırnakla aktarılır. Kapı mahkemeye GİDEN metne
bakar: iç iz (HTML yorumu, makine kaynakça bloğu) çıktıya girmez. Neyin ayıklandığının tek
tanımı `md_udf_html.yorumlari_ayikla`'dır; kapı ondan ayrışırsa ya işaret mahkemeye gider
ya da çıktıya hiç girmeyen bir not teslimi durdurur. Bütün metinler kurgudur.
"""
import importlib.util
import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
DD = SKILLS / "oa-dilekce" / "scripts" / "dilekce_denetim.py"
MH = SKILLS / "oa-dilekce" / "scripts" / "md_udf_html.py"
TP = SKILLS / "oa-kontrol" / "scripts" / "teslim_paketi.py"


def _modul(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[ad] = mod
    spec.loader.exec_module(mod)
    return mod


dd = _modul(DD, "_tirnak_kurali_dd")
mh = _modul(MH, "_tirnak_kurali_mh")

TAM_TEMIZ_TASLAK = """İSTANBUL 4. ASLİYE HUKUK MAHKEMESİ HAKİMLİĞİ'NE

DAVACI: Ayşe Yılmaz (T.C. Kimlik No: kurgu-maskeli)
Adres: Örnek Mahallesi No:1 İstanbul

DAVALI: Mehmet Kaya

KONU: Alacağın tahsili talebimizden ibarettir.

AÇIKLAMALAR (VAKIALAR):
1. Taraflar arasındaki ticari ilişkiden doğan alacak vakıası aşağıda özetlenmiştir.
2. Davalı, sözleşme kapsamındaki edimini yerine getirmemiştir.

HUKUKİ SEBEPLER:
İlgili mevzuat hükümleri ve genel hukuk kuralları dayanak alınmıştır.

DELİLLER:
Tanık beyanları, bilirkişi incelemesi ve yazılı belgeler ispat vasıtasıdır.

NETİCE-İ TALEP:
Yukarıda açıklanan nedenlerle davanın kabulüne karar verilmesini saygılarımla talep ederim.

Tarih: 01.07.2026

Av. Ayşe Yılmaz
Vekil
İmza
"""
ACILI_TASLAK = TAM_TEMIZ_TASLAK.replace(
    "edimini yerine getirmemiştir.",
    "edimini yerine getirmemiştir; ihtarnamede «ödeme yapılmayacaktır» denilmiştir.")
KAYNAKCA_BLOGU = ("<!-- kaynakca:v1 -->\n## İÇTİHAT KAYNAKÇASI\n"
                  "- Kurgusal Mahkeme 99. Daire, E. 0000/0, K. 0000/0 «kurgu künye»\n"
                  "<!-- /kaynakca -->\n")


def _cli(yol, kok, *ek):
    cp = subprocess.run([sys.executable, str(DD), str(yol), "--tip", "genel", "--kok", str(kok), *ek],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


# ── kapının kendisi ─────────────────────────────────────────────────────────
def test_govdedeki_acili_tirnak_BLOK_bulgusudur():
    bulgular = dd.acili_tirnak_ihlalleri(ACILI_TASLAK)
    assert len(bulgular) == 1, bulgular
    assert "2 yerde" in bulgular[0] and "ödeme yapılmayacaktır" in bulgular[0], bulgular
    assert "düz çift tırnak" in bulgular[0] and "tek tırnak" in bulgular[0], bulgular


def test_isaret_yoksa_kapi_sessizdir():
    assert dd.acili_tirnak_ihlalleri(TAM_TEMIZ_TASLAK) == []
    assert dd.acili_tirnak_ihlalleri("") == [] and dd.acili_tirnak_ihlalleri(None) == []


def test_alinti_ici_ve_blok_alinti_MUAF_DEGILDIR():
    """Şapka kuralının tersine: işaret sarmalayıcıdır, alıntının sözü değildir."""
    tirnak_ici = 'Kararda "taraflar «ifa» borcu altındadır" denilmiştir.'
    blok_alinti = "Karar şöyledir:\n\n> Taraflar «ifa» borcu altındadır.\n"
    assert dd.acili_tirnak_ihlalleri(tirnak_ici), "tırnak içi muaf sayıldı"
    assert dd.acili_tirnak_ihlalleri(blok_alinti), "blok alıntı muaf sayıldı"


def test_tek_basina_acilis_ya_da_kapanis_isareti_de_yakalanir():
    assert dd.acili_tirnak_ihlalleri("Davalı «ödeme yapılmayacaktır demiştir.")
    assert dd.acili_tirnak_ihlalleri("Davalı ödeme yapılmayacaktır» demiştir.")


# ── kapı mahkemeye GİDEN metne bakar ────────────────────────────────────────
def test_ciktiya_girmeyen_ic_iz_teslimi_DURDURMAZ():
    """İç iz yorumu ve makine kaynakça bloğu UDF'ye girmez; içindeki işaret ihlal değildir."""
    metin = ("<!-- kaynaklar: _oa/metin/001-evrak.md@abcdef12 -->\n" + TAM_TEMIZ_TASLAK
             + "<!-- not: «teyit bekliyor» -->\n" + KAYNAKCA_BLOGU)
    assert "«" not in mh.yorumlari_ayikla(metin), "kurgu bozuk: iç iz çıktıya giriyor"
    assert dd.acili_tirnak_ihlalleri(metin) == []


def test_AYIKLANMAYAN_yorumdaki_isaret_mahkemeye_gider_ve_BLOKtur():
    """Kapanışı olmayan yorum ayıklanmaz, metinde görünür kalır; kapı onu görmek zorundadır."""
    metin = TAM_TEMIZ_TASLAK + "<!-- kapanmamış not: davalı «ödeme yapılmayacaktır» demiştir.\n"
    assert "«" in mh.yorumlari_ayikla(metin), "kurgu bozuk: yorum ayıklanıyor"
    assert dd.acili_tirnak_ihlalleri(metin)


def test_kapi_ile_cikti_AYRISAMAZ():
    """Sözleşme: bulgu VAR ⇔ işaret, çıktı hattının ayıkladığı metinde VAR."""
    kurgular = [
        TAM_TEMIZ_TASLAK,
        ACILI_TASLAK,
        TAM_TEMIZ_TASLAK + KAYNAKCA_BLOGU,
        ACILI_TASLAK + KAYNAKCA_BLOGU,
        TAM_TEMIZ_TASLAK + "<!-- not: «iç iz» -->\n",
        TAM_TEMIZ_TASLAK + "<!-- kaynakca:v1 -->\n## İÇTİHAT KAYNAKÇASI\n- «kapanışı silinmiş blok»\n",
        TAM_TEMIZ_TASLAK + "<!-- çok satırlı\n\nDAVALI «beyanı» şöyledir:\n\n1. Madde.\n-->\n",
        TAM_TEMIZ_TASLAK.replace("\n", "\r\n") + "<!-- not: «iç iz» -->\r\n«gövde»\r\n",
    ]
    for i, metin in enumerate(kurgular):
        ciktida = any(c in mh.yorumlari_ayikla(metin) for c in "«»")
        assert bool(dd.acili_tirnak_ihlalleri(metin)) == ciktida, (i, ciktida)


# ── komut satırı: BLOK çıkış 1'dir, avukat istisnası bu kapıyı açmaz ────────
def test_cli_acili_tirnak_teslimi_ENGELLER(tmp_path):
    temiz, acili = tmp_path / "temiz.md", tmp_path / "acili.md"
    temiz.write_text(TAM_TEMIZ_TASLAK, encoding="utf-8")
    acili.write_text(ACILI_TASLAK, encoding="utf-8")
    kod_t, out_t = _cli(temiz, tmp_path)
    kod_a, out_a = _cli(acili, tmp_path)
    assert kod_t == 0, out_t
    assert "[Q] AÇILI TIRNAK" in out_t and "« » işareti yok" in out_t, out_t
    assert kod_a == 1, out_a
    assert "[Q] AÇILI TIRNAK" in out_a and "[BLOK] « » işareti 2 yerde" in out_a, out_a


def test_cli_avukat_istisnasi_BU_KAPIYI_ACMAZ(tmp_path):
    """Kural "asla"dır: [Y]/[T] için tanınan onaylı istisna yolu bu kapıya uzanmaz."""
    acili = tmp_path / "acili.md"
    acili.write_text(ACILI_TASLAK, encoding="utf-8")
    kod, out = _cli(acili, tmp_path, "--istisna-gerekce", "kurgu: üslup tercihi",
                    "--istisna-onay", "avukat")
    assert kod == 1 and "[BLOK] « » işareti" in out, out
    assert not (tmp_path / "_oa" / "defter" / "istisna-kayitlari.jsonl").exists(), \
        "bu kapı için istisna kaydı açılmaz"


def test_hizli_denetim_bulguyu_BLOK_sinifinda_tasir():
    bulgular = dd.hizli_denetim(ACILI_TASLAK)
    q = [i for i, b in enumerate(bulgular) if b.startswith("[Q] ")]
    assert len(q) == 1, bulgular
    uyari_sinifi = [i for i, b in enumerate(bulgular) if b[:3] in ("[M]", "[N]", "[P]", "[Ş]", "[L]")]
    assert all(q[0] < i for i in uyari_sinifi), "BLOK sınıfı uyarılardan önce basılır"
    assert not any(b.startswith("[Q] ") for b in dd.hizli_denetim(TAM_TEMIZ_TASLAK))


# ── teslim zinciri: işaretli taslak TESLİME HAZIR olamaz ────────────────────
def _teslim(taslak, kok):
    cp = subprocess.run([sys.executable, str(TP), str(taslak), "--tip", "genel", "--kok", str(kok),
                         "--udf-yok"], capture_output=True, text=True, encoding="utf-8",
                        errors="replace")
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def test_teslim_paketi_acili_tirnakli_taslaga_MAKBUZ_VERMEZ(tmp_path):
    kontrol, deney = tmp_path / "kontrol", tmp_path / "deney"
    kontrol.mkdir()
    deney.mkdir()
    (kontrol / "dilekce.md").write_text(TAM_TEMIZ_TASLAK, encoding="utf-8")
    (deney / "dilekce.md").write_text(ACILI_TASLAK, encoding="utf-8")

    kod_k, out_k = _teslim(kontrol / "dilekce.md", kontrol)
    assert kod_k == 0 and (kontrol / "_oa" / "defter" / "teslim-makbuz.json").is_file(), out_k

    kod_d, out_d = _teslim(deney / "dilekce.md", deney)
    assert kod_d == 1, out_d
    assert "« » işareti 2 yerde" in out_d, out_d
    assert not (deney / "_oa" / "defter" / "teslim-makbuz.json").exists()
    red = json.loads((deney / "_oa" / "defter" / "teslim-makbuz-RED.json").read_text(encoding="utf-8"))
    assert red["exit_kodu"] == 1


# ── kural beceri metninde, sıkıştırmadan sonra da geri gelen bölümde ────────
def test_kural_oa_dilekce_beceri_metninin_BASINDA_yazilidir():
    """Sıkıştırmada beceri başına yaklaşık ilk 20.000 karakter geri gelir; kural orada durmalı."""
    bas = (SKILLS / "oa-dilekce" / "SKILL.md").read_text(encoding="utf-8")[:20000]
    assert "AÇILI TIRNAK YOK" in bas, "kural beceri metninin başında yok"
    i = bas.index("AÇILI TIRNAK YOK")
    paragraf = bas[i:bas.index("\n\n", i)]
    for parca in ("« »", "düz çift tırnak", "tek tırnak", "`dilekce_denetim.py` **[Q]**",
                  "alinti_kur.py"):
        assert parca in paragraf, (parca, paragraf)


def test_kural_buro_yazim_seklinde_ve_mekanik_goz_listesinde_yazilidir():
    metin = (SKILLS / "oa-dilekce" / "references" / "buro-yazim-sekli.md").read_text(encoding="utf-8")
    assert "« » işaretleri dilekçede kullanılmaz" in metin
    assert "düz çift tırnak" in metin and "tek tırnak" in metin and "[Q]" in metin
