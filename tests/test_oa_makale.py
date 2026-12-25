# -*- coding: utf-8 -*-
"""2026-12-04 avukat kararı — `oa-makale` (doğrulanmış hukuk makalesi yazım yöntemi) aileye girer.

NEDEN VAR: makale yazımı bir büro sitesinde dört partide aynı sırayla uygulanmış, yöntem
olgunlaşmıştı (yazan ile doğrulayan ayrı; bağımsız okuyucu her önermeyi tam metinden yeniden
doğrular; ENGEL / ÖNEMLİ / KÜÇÜK turları). Avukat bu yöntemin genelleştirilmiş sürümünü açık
depoya almaya karar verdi. Bu dosya parçanın sözleşmesini kilitler:
  - parça dizini, frontmatter, description sınırı (aile_dogrula ile aynı ayrıştırıcı),
    zorunlu referanslar (yazar / okuyucu brifingi kalıbı, değişiklik günlüğü), betik YOK;
  - HAT DIŞI beyanı: `oa-pipeline` dava hattında makale yazmaz; parça `ADIMLAR`
    sözlüğüne girmez, dava hattının işlettiği parça sayısı 19 kalır, aile 22 skill (2026-12-25'te `oa-el-yazisi` katıldı);
  - kanal-bağımsız ve anonim metin: kaynağı olan siteye özgü hiçbir iz (alan adı, barındırma,
    klasör / betik adları), üçüncü taraf araç ya da model adı parça metnine sızmaz;
  - yöntemin çekirdek kuralları metinde durur (bulgu sınıfları, tam metin kuralı, yayının
    avukat onayına bağlı ayrı adım olması, reklam yasağı dayanağı).
Ağsız; yalnız depo metnini okur.
"""
import importlib.util
import json
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parents[1]
EKLENTI = REPO / "plugins" / "ortak-avukat"
SKILLS = EKLENTI / "skills"
PARCA = SKILLS / "oa-makale"
SKILL = PARCA / "SKILL.md"
AILE_DOGRULA = SKILLS / "oa-usta" / "scripts" / "aile_dogrula.py"
KURULUM = SKILLS / "ortak-avukat" / "scripts" / "oa_kurulum.py"
PIPELINE_KAYIT = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"


def _yukle(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _oku(p):
    return p.read_text(encoding="utf-8").replace("\r\n", "\n")


def _parca_metinleri():
    metinler = {p.relative_to(PARCA).as_posix(): _oku(p)
                for p in sorted(PARCA.rglob("*")) if p.is_file() and p.suffix == ".md"}
    # boş küme taramayı sessizce "temiz" yapmasın (kilit ölü olmasın)
    assert "SKILL.md" in metinler and len(metinler) >= 4, sorted(metinler)
    return metinler


def _disk_parcalari():
    return sorted(d.name for d in SKILLS.iterdir() if d.is_dir() and (d / "SKILL.md").is_file())


# ── yapı ──────────────────────────────────────────────────────────────────────────────

def test_parca_dizini_ve_zorunlu_dosyalar_var():
    assert SKILL.is_file(), "oa-makale/SKILL.md yok"
    for ad in ("yazar-brifingi.md", "okuyucu-brifingi.md", "degisiklik-gunlugu.md"):
        assert (PARCA / "references" / ad).is_file(), "references/%s yok" % ad
    assert (PARCA / "README.md").is_file(), "parça README'si yok (aile deseni)"


def test_betik_yok_bicim_denetimi_yontem_olarak_anlatilir():
    """Şüphede script koyma (oa-usta): biçim kapısı her büronun kendi aracıdır; parça betik taşımaz."""
    assert not (PARCA / "scripts").exists(), "oa-makale betik taşımamalı"
    metin = _oku(SKILL)
    assert "kapı" in metin and "hukuki isabet" in metin


def test_frontmatter_ve_description_siniri():
    ad, desc = _yukle(AILE_DOGRULA, "_ad_oa_makale").frontmatter(_oku(SKILL))
    assert ad == "oa-makale"
    assert desc and len(desc) < 850, "description %d karakter (<850 olmalı)" % len(desc or "")
    for tetik in ("makale yaz", "site için yazı", "karar notu yaz", "makaleyi denetle"):
        assert tetik in desc, "tetik cümlesi eksik: %r" % tetik


def test_aile_bloklari_var():
    metin = _oku(SKILL)
    for parca in ("Fiziksel aktivasyon — simülasyon yasağı", "references/anayasa.md",
                  "references/degisiklik-gunlugu.md", "Güncel sürüm: **v3.26**",
                  "© 2026 Av. Bayram Can Çapar", "resmi-kaynaklar.md"):
        assert parca in metin, "aile bloğu eksik: %r" % parca


# ── hat dışı: dava hattına girmez, sayımlar tutarlı ─────────────────────────────────

def test_hat_disi_beyani_ve_takim_parcalari():
    metin = _oku(SKILL)
    assert "hat dışı" in metin.lower()
    assert "`oa-pipeline`" in metin and "çağrılmaz" in metin
    for p in ("oa-ictihat", "oa-kontrol", "oa-gizlilik"):
        assert p in metin, "takım parçası anılmıyor: %s" % p


def test_dava_hatti_adimlarina_girmez():
    pk = _oku(PIPELINE_KAYIT)
    assert "oa-makale" not in pk, "oa-makale dava hattının ADIMLAR/KATMANLAR sözlüğüne girmemeli"
    pipeline_skill = _oku(SKILLS / "oa-pipeline" / "SKILL.md")
    assert "19 oa- parçası" in pipeline_skill, "dava hattının işlettiği parça sayısı 19 kalır"
    assert "oa-makale" in pipeline_skill and "hat dışı" in pipeline_skill, (
        "Başbakan metni hat dışı parçayı adıyla dışlamalı (sayım anlamı bozulmasın)")


def test_aile_sayimi_22_ve_kurulum_motoru_ayni_olcumu_bekler():
    disk = _disk_parcalari()
    assert "oa-makale" in disk and len(disk) == 22, disk
    assert _yukle(KURULUM, "_kurulum_oa_makale").BEKLENEN_PARCA == len(disk)
    pj = json.loads(_oku(EKLENTI / ".claude-plugin" / "plugin.json"))
    mj = json.loads(_oku(REPO / ".claude-plugin" / "marketplace.json"))
    for d in (pj["description"], mj["description"], mj["plugins"][0]["description"]):
        assert "21 oa-*" in d, "manifest 'çekirdek + 21 oa-*' demeli: %s" % d[:120]
        assert "19 oa-*" not in d


# ── anonimleştirme + kanal-bağımsız dil ───────────────────────────────────────────────

YASAK = (
    # belirli bir sitenin / makinenin izleri (yöntem genel kalır; liste de genel tutulur:
    # kilit dosyası, dışarıda bırakmak istediği ayrıntıyı kendisi taşımamalı)
    ".av.tr", ".com.tr", "cpanel", "public_html", "onedrive", "c:/users", "c:\\users",
    # üçüncü taraf teyit aracı ve araç adları
    # (adlar parçalı yazılır: bu kilit dosyası canlı metin taramasına —
    # test_kanal_bagimsiz_metin — yasak dizeyi kendisi taşımadan girsin)
    "yarg" + "ı pro", "yarg" + "i pro", "yarg" + "ipro", "mcp__", "kullanici_profili_getir",
    "semantik_ictihat_ara", "betaspace" + "studio",
    # model / ürün adları (model ve efor kullanıcının tercihidir)
    "opus", "sonnet", "haiku", "gemini", "edge-tts", "routine",
)


def test_parca_metninde_yasak_iz_yok():
    bulunan = []
    for ad, metin in _parca_metinleri().items():
        kucuk = metin.lower()
        for y in YASAK:
            if y in kucuk:
                bulunan.append("%s: %r" % (ad, y))
    assert not bulunan, "anonimleştirme / kanal ihlali:\n  " + "\n  ".join(bulunan)


def test_tasarimci_disinda_kisi_adi_yok():
    """Av. dışında unvanlı ad geçmez (tasarımcı istisnası)."""
    for ad, metin in _parca_metinleri().items():
        for m in re.finditer(r"Av\.\s+([A-ZÇĞİÖŞÜ][\wçğıöşü]+)", metin):
            assert m.group(1) == "Bayram", "%s: tasarımcı dışı ad: %s" % (ad, m.group(0))


# ── yöntemin çekirdeği metinde ────────────────────────────────────────────────────────

def test_yontem_cekirdegi_metinde():
    metin = _oku(SKILL)
    for parca in ("ENGEL", "ÖNEMLİ", "KÜÇÜK", "tam metni", "harfi harfine",
                  "ipucu", "SSS", "çeviri", "sonuç vaadi", "tutanak",
                  "avukatın açık onayı", "Avukatlık Kanunu"):
        assert parca in metin, "yöntem kuralı eksik: %r" % parca
    assert "metni düzeltmez" in metin, "bağımsız okuyucu metni düzeltmez kuralı yok"
    # madde numarası yalnız teyitli kanunla birlikte anılır
    for m in re.finditer(r"m\.\s?55\b", metin):
        assert "1136" in metin[max(0, m.start() - 80): m.end()], "m.55 kanun numarasıyla anılmalı"
