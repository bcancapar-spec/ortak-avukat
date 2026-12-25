# -*- coding: utf-8 -*-
"""2026-12-25 avukat kararı — YEREL KARAR ARŞİVİ KÖPRÜSÜ (`oa-ictihat/scripts/yerel_arsiv.py`).

NEDEN VAR: keşif bugüne kadar web aramasıydı ve `WebFetch` portal sayfasının İŞLENMİŞ metnini veriyordu; kelimesi
kelimesine tam metin garanti değildi (heyet 2026-10-17 ESAS E-1). Avukatın kendi yerel karar arşivi (hukuk-mcp) olayla
arama yapar ve resmî metni ham verir. Köprü ikisini bağlar; bağlarken teyit disiplinini gevşetmemelidir:
  - arşivden gelen karar ADAYDIR: köprü kütüğe ve döküm evrenine yazmaz, damga atamaz (tek yazar `oa_hafiza.py`);
  - olay anlatımı Layer 0 taramasından geçmeden arşive bile gitmez (hukuki terimler resmî siteye gider);
  - `getir` metni sayfa sayfa toplar; uzunluk, belge özeti ve adres tutmazsa dosya YAZILMAZ;
  - köprü ağ kitaplığı taşımaz; resmî siteye giden yalnız arşiv programının kendisidir;
  - arşiv kurulu değilse Ortak Avukat eskisi gibi çalışır (eklenti hiçbir MCP sunucusu ilan etmez).
Ağsız: arşiv yerine bu dosyadaki küçük taklit sunucu (ayrı süreç, aynı satır protokolü) konuşur. Künyeler kurgudur.
"""
import importlib.util
import json
import os
import pathlib
import re
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
BETIK = SKILLS / "oa-ictihat" / "scripts" / "yerel_arsiv.py"
OA_HAFIZA = SKILLS / "oa-pipeline" / "scripts" / "oa_hafiza.py"
KUNYE_TEYIT = SKILLS / "oa-kontrol" / "scripts" / "kunye_teyit.py"

YAPIMCI = "hukuk-mcp © 2026 Bayram Can Çapar (MIT), https://github.com/bcancapar-spec/cancapar"
OLAY = "Üst kattaki dairenin banyosundan iki yıldır su sızıyor, malik tamir ettirmiyor; zararın giderilmesi isteniyor."
ALINTI = "Davalının bağımsız bölümünden sızan suyun davacının tavanına zarar verdiği bilirkişi raporuyla sabittir."
KARAR = ("**20. Hukuk Dairesi         2099/3819 E.  ,  2099/6665 K.**\n\n" + ALINTI + "\n\n"
         + "Kat maliki kusurlu davranışından doğan zararı gidermekle yükümlüdür. " * 60 + "\nSONUÇ: Hükmün ONANMASINA.")

TAKLIT = r'''
import json, os, sys
sys.stdin.reconfigure(encoding="utf-8"); sys.stdout.reconfigure(encoding="utf-8")
KARAR = open(os.environ["TAKLIT_KARAR"], encoding="utf-8").read()
KIP = os.environ.get("TAKLIT_KIP", "")
YAPIMCI = "hukuk-mcp © 2026 Bayram Can Çapar (MIT), https://github.com/bcancapar-spec/cancapar"
def yaz(d): sys.stdout.write(json.dumps(d) + "\n"); sys.stdout.flush()
def getir(a):
    if KIP == "basliktan":
        return dict(getir_(a), kunye="Danıştay Danıştay 8. Daire Başkanlığı, E. 2099/3819, K. 2099/6665",
                    kunye_kaynagi="metin_basligi", kimlik_capraz_kontrol={"durum": "kunye_yok"})
    return dict(getir_(a), **({"kimlik_capraz_kontrol": {"durum": "kismi"}} if KIP == "kismi" else {}))
def getir_(a):
    if a["belge_id"] != "555000100":
        return {"hata": "bulunamadi", "kaynak": "bedesten", "mesaj": "Karar bulunamadi."}
    n = 1000; s = a.get("sayfa", 1); top = -(-len(KARAR) // n)
    return {"id": a["belge_id"], "kunye": "Yargıtay 20. Hukuk Dairesi, E. 2099/3819, K. 2099/6665, T. 21.09.2099",
            "kunye_kaynagi": "veriseti", "sayfa": s, "toplam_sayfa": top, "karakter": len(KARAR) + (7 if KIP == "eksik" else 0),
            "sha256": ("b" if KIP == "degisti" and s > 1 else "a") * 64, "cekim_zamani": "2026-12-25T10:00:00+03:00",
            "kaynak_url": "https://ornek.example.com/x" if KIP == "yabanci" else "https://mevzuat.adalet.gov.tr/ictihat/555000100",
            "kimlik_capraz_kontrol": {"durum": "celisti" if KIP == "celisti" else "eslesti"},
            "metin": KARAR[(s - 1) * n: s * n], "yapimci": YAPIMCI}
def ara(a):
    with open(os.environ["TAKLIT_IZ"], "a", encoding="utf-8") as f: f.write(json.dumps(a, ensure_ascii=False) + "\n")
    k = {"kaynak": "veriseti", "teyit": False, "alt_kume": "yargitay", "mahkeme_birim": "20. Hukuk Dairesi", "esas_no": "2099/3819",
         "karar_no": "2099/6665", "karar_tarihi": "21.09.2099", "id": "555000100", "parca": "Üst kattan sızan su " * 40,
         "kaynak_url": "https://mevzuat.adalet.gov.tr/ictihat/555000100"}
    r = dict(k, id="555000200", karar_no="2099/7000", karar_tarihi="2099-06-04", parca="ğu anlaşılan dilekçede su sızıntısı", kaynak_url="https://mevzuat.adalet.gov.tr/ictihat/555000200")
    b = {x: k[x] for x in k if x not in ("id", "kaynak_url")}
    return {"sonuc_sayisi": 2, "sonuclar": [k, dict(b, esas_no="2099/1")], "resmi": {"durum": "tamam" if a["resmi"] else "kapali",
            "sonuclar": [r] if a["resmi"] else []}, "notlar": ["Anlatima en yakin kararlar; ilgili olmayabilir."],
            "maddeler": {"oneriler": [{"kanun_no": "634", "madde": "19", "kanun": "KAT MÜLKİYETİ KANUNU", "karar_sayisi": 34,
            "yururlukte": "evet", "kaynak_url": "https://mevzuat.adalet.gov.tr/mevzuat/1"}]}, "yapimci": YAPIMCI}
def dogrula(a):
    var = " ".join(a["alinti"].split()) in " ".join(KARAR.split())
    return {"sonuc": "TEYIT_EDILDI" if var else "HATALI", "alinti_durumu": "birebir" if var else "yok", "kanit": "KANIT", "yapimci": YAPIMCI}
def durum(a):
    return {"surum": "0.4.0", "yetenekler": {"veriseti": {"durum": "kapali" if KIP == "arsivsiz" else "acik", "sebep": "dizin yok",
            "kunye_sayisi": 11045085}, "ictihat_bedesten": {"durum": "acik"}}, "yapimci": YAPIMCI}
ARAC = {"ictihat_getir": getir, "ictihat_onbellekte_ara": ara, "ictihat_dogrula": dogrula, "kaynak_durumu": durum}
if KIP == "olu": sys.exit(3)
for satir in sys.stdin:
    m = json.loads(satir)
    if "id" not in m: continue
    if KIP == "suskun": continue
    if m["method"] == "initialize":
        yaz({"jsonrpc": "2.0", "method": "notifications/message", "params": {"level": "info", "data": "ara bildirim"}})
        yaz({"jsonrpc": "2.0", "id": m["id"], "result": {"protocolVersion": m["params"]["protocolVersion"], "capabilities": {},
             "serverInfo": {"name": "hukuk-mcp", "version": "0.4.0"}}}); continue
    p = m["params"]; d = ARAC[p["name"]](p["arguments"])
    yaz({"jsonrpc": "2.0", "id": m["id"], "result": {"content": [{"type": "text", "text": json.dumps(d)}], "isError": False}})
'''


def _oku(p):
    return pathlib.Path(p).read_text(encoding="utf-8")


def _yukle(yol, ad):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture()
def ortam(tmp_path):
    """Avukatın gerçek kurulumundan yalıtılmış ortam: ev dizini boş, arşiv yalnız taklit sunucu."""
    ev = tmp_path / "ev"
    ev.mkdir()
    (tmp_path / "karar.txt").write_text(KARAR, encoding="utf-8", newline="\n")
    (tmp_path / "taklit.py").write_text(TAKLIT, encoding="utf-8")
    e = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_CONFIG_DIR", "OA_YEREL_ARSIV", "HUKUK_MCP_HOME")}
    e |= {"HOME": str(ev), "USERPROFILE": str(ev), "PATH": str(ev), "PYTHONIOENCODING": "utf-8",
          "TAKLIT_KARAR": str(tmp_path / "karar.txt"), "TAKLIT_IZ": str(tmp_path / "iz.jsonl"),
          "OA_YEREL_ARSIV": str(tmp_path / "taklit.py")}
    if os.environ.get("SYSTEMROOT"):
        e["SYSTEMROOT"] = os.environ["SYSTEMROOT"]
    kok = tmp_path / "dava"
    kok.mkdir()
    return tmp_path, kok, e


def _kos(e, *args, betik=BETIK, **ek):
    return subprocess.run([sys.executable, str(betik)] + [str(a) for a in args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=dict(e, **ek), timeout=60)


def _dava_ac(e, kok):
    cp = _kos(e, "init", "--kok", kok, betik=OA_HAFIZA)
    assert cp.returncode == 0, cp.stdout + cp.stderr


# ── arşiv bulunamazsa: aile eskisi gibi çalışır, köprü bunu açıkça söyler ───────────────

def test_arsiv_kurulu_degilse_ne_yapilacagini_soyler_ve_cokmez(ortam):
    _t, kok, e = ortam
    e.pop("OA_YEREL_ARSIV")
    cp = _kos(e, "durum")
    assert cp.returncode == 3 and "Traceback" not in cp.stderr
    assert "KURULU DEĞİL" in cp.stdout and "https://github.com/bcancapar-spec/cancapar" in cp.stdout
    assert "resmî portal" in cp.stdout, "arşivsiz yol (web araçları) gösterilmeli"


def test_claude_code_kaydindaki_komut_ve_ortam_bulunur(ortam):
    """Köprü arşivi avukatın uygulamasının başlattığı komutla başlatır; başka sunucu kaydına dokunmaz."""
    t, _kok, e = ortam
    betik = t / "hukuk-mcp-taklit.py"
    betik.write_text(TAKLIT, encoding="utf-8")
    (t / "ev" / ".claude.json").write_text(json.dumps({"mcpServers": {
        "baska": {"command": "npx", "args": ["baska-sunucu"], "env": {"GIZLI": "deger"}},
        "hukuk": {"type": "stdio", "command": sys.executable, "args": [str(betik)], "env": {"HUKUK_ORNEK": "1"}}}}), encoding="utf-8")
    e.pop("OA_YEREL_ARSIV")
    cp = _kos(e, "durum")
    assert cp.returncode == 0, cp.stdout + cp.stderr
    assert "11.045.085" in cp.stdout and "GIZLI" not in cp.stdout + cp.stderr


@pytest.mark.parametrize("kip", ["olu", "suskun"])
def test_cevap_vermeyen_sunucu_sonsuza_kadar_beklenmez(ortam, kip):
    _t, _kok, e = ortam
    cp = _kos(e, "durum", TAKLIT_KIP=kip, OA_YEREL_ARSIV_BEKLEME="2")
    assert cp.returncode == 3 and "Traceback" not in cp.stderr and "yanıt vermedi" in cp.stdout


def test_program_var_arsiv_inmemisse_bu_soylenir(ortam):
    _t, _kok, e = ortam
    cp = _kos(e, "durum", TAKLIT_KIP="arsivsiz")
    assert cp.returncode == 0 and "karar arşivini kur" in cp.stdout


# ── ara: aday listeler, teyit üretmez ───────────────────────────────────────────────────

def test_ara_adaylari_kunye_ve_resmi_adresle_listeler(ortam):
    t, _kok, e = ortam
    cp = _kos(e, "ara", "--olay", OLAY, "--terimler", "su sızıntısı kat mülkiyeti", "--en-eski-yil", "2015")
    assert cp.returncode == 0, cp.stdout + cp.stderr
    assert "Yargıtay 20. Hukuk Dairesi, E. 2099/3819, K. 2099/6665, T. 21.09.2099" in cp.stdout
    assert "https://mevzuat.adalet.gov.tr/ictihat/555000100" in cp.stdout and "getir 555000100" in cp.stdout
    assert "2099/7000" in cp.stdout, "resmî siteden gelen yeni karar da listelenmeli"
    assert "634" in cp.stdout and "m.19" in cp.stdout
    assert "ADAY" in cp.stdout and "teyit değildir" in cp.stdout
    assert YAPIMCI in cp.stdout
    giden = json.loads(_oku(t / "iz.jsonl"))
    assert giden["olay"] == OLAY and giden["sorgu"] == "su sızıntısı kat mülkiyeti" and giden["resmi"] is True
    assert giden["kaynak"] == "veriseti" and giden["en_eski_yil"] == 2015


def test_ara_yalniz_yerel_secilirse_resmi_siteye_gidilmez(ortam):
    t, _kok, e = ortam
    cp = _kos(e, "ara", "--olay", OLAY, "--terimler", "su sızıntısı", "--yalniz-yerel")
    assert cp.returncode == 0 and json.loads(_oku(t / "iz.jsonl"))["resmi"] is False and "2099/7000" not in cp.stdout


def test_resmi_adresi_olmayan_aday_getirilemez_diye_yazilir(ortam):
    _t, _kok, e = ortam
    cp = _kos(e, "ara", "--olay", OLAY, "--terimler", "su sızıntısı")
    satir = next(s for s in cp.stdout.splitlines() if "E. 2099/1," in s)
    assert "resmî adresi yok" in cp.stdout[cp.stdout.index(satir):].split("\n\n")[0]


def test_gercek_yanit_bicimleri_avukata_duzgun_gorunur(ortam):
    """2026-12-25 gerçek arşiv denemesi: resmî sonuç tarihi YYYY-AA-GG, parça sözcük ortasından başlıyor geliyordu."""
    _t, _kok, e = ortam
    cp = _kos(e, "ara", "--olay", OLAY, "--terimler", "su sızıntısı")
    assert "K. 2099/7000, T. 04.06.2099" in cp.stdout and "2099-06-04" not in cp.stdout
    assert "olay: … anlaşılan dilekçede su sızıntısı" in cp.stdout


@pytest.mark.parametrize("alan,metin", [
    ("--olay", "Müvekkil Mehmet Örnekoğlu aleyhine su sızıntısı davası açıldı, zarar isteniyor."),
    ("--olay", "Kiracı 10000000146 numaralı kişi kirayı ödemiyor, tahliyesi isteniyor."),
    ("--terimler", "örnek@ornek.com su sızıntısı"),
    ("--terimler", "0532 000 00 00 kira"),
])
def test_layer0_kimlik_tasiyan_metin_arsive_gitmez(ortam, alan, metin):
    t, _kok, e = ortam
    a = {"--olay": OLAY, "--terimler": "su sızıntısı"}
    a[alan] = metin
    cp = _kos(e, "ara", "--olay", a["--olay"], "--terimler", a["--terimler"])
    assert cp.returncode == 2 and "Layer 0" in cp.stderr and not (t / "iz.jsonl").exists()
    assert "10000000146" not in cp.stderr and "Örnekoğlu" not in cp.stderr, "gerekçe veriyi tekrar etmez"


def test_layer0_bilincli_gecis_gorunur_uyari_basar(ortam):
    t, _kok, e = ortam
    cp = _kos(e, "ara", "--olay", "Müvekkil Mehmet Örnekoğlu aleyhine dava açıldı, zarar isteniyor.", "--terimler", "zarar", "--sorgu-onayli")
    assert cp.returncode == 0 and (t / "iz.jsonl").exists() and "UYARI" in cp.stderr


def test_ara_hicbir_dosya_yazmaz(ortam):
    """Aday künye döküm evrenine düşerse `kunye_teyit.py` onu TEYİTLİ sayabilirdi."""
    _t, kok, e = ortam
    _dava_ac(e, kok)
    once = sorted(p.relative_to(kok).as_posix() for p in kok.rglob("*"))
    assert _kos(e, "ara", "--olay", OLAY, "--terimler", "su sızıntısı").returncode == 0
    assert sorted(p.relative_to(kok).as_posix() for p in kok.rglob("*")) == once


# ── getir: resmî metin kelimesi kelimesine, denetlenmiş ─────────────────────────────────

def test_getir_tam_metni_kelimesi_kelimesine_yazar(ortam):
    _t, kok, e = ortam
    _dava_ac(e, kok)
    cp = _kos(e, "getir", "555000100", "--kok", kok)
    assert cp.returncode == 0, cp.stdout + cp.stderr
    dosya = kok / "_oa" / "teyit" / "ham" / "yerel-arsiv-555000100.md"
    metin = dosya.read_bytes().decode("utf-8")
    assert metin.endswith(KARAR), "metin sayfa birleşiminden sonra kelimesi kelimesine aynı olmalı"
    assert "https://mevzuat.adalet.gov.tr/ictihat/555000100" in metin and "a" * 64 in metin
    assert "Yargıtay 20. Hukuk Dairesi, E. 2099/3819, K. 2099/6665" in cp.stdout and YAPIMCI in cp.stdout
    assert not list((kok / "_oa" / "teyit" / "dokum").glob("*")), "köprü teyit evrenine kendisi yazmaz"


@pytest.mark.parametrize("kip,soz", [("eksik", "uzunluğu tutmuyor"), ("degisti", "değişti"), ("yabanci", "beyaz liste"),
                                     ("celisti", "künyesi metinle çelişiyor")])
def test_getir_supheli_metni_yazmaz(ortam, kip, soz):
    _t, kok, e = ortam
    _dava_ac(e, kok)
    cp = _kos(e, "getir", "555000100", "--kok", kok, TAKLIT_KIP=kip)
    assert cp.returncode == 2 and soz in cp.stderr, cp.stderr
    assert not list((kok / "_oa" / "teyit").rglob("yerel-arsiv-*"))


def test_getir_kunyeyi_metnin_basligindan_okuduysa_bosuna_uyarmaz(ortam):
    """Gerçek arşiv denemesi: mahkeme adı iki kez yazılıyor, künye metnin kendisinden okunduğu hâlde uyarı basılıyordu."""
    _t, kok, e = ortam
    _dava_ac(e, kok)
    cp = _kos(e, "getir", "555000100", "--kok", kok, TAKLIT_KIP="basliktan")
    assert cp.returncode == 0 and "Danıştay Danıştay" not in cp.stdout and "UYARI" not in cp.stdout
    assert '--sonuc "Danıştay 8. Daire Başkanlığı, E. 2099/3819, K. 2099/6665"' in cp.stdout
    kismi = _kos(e, "getir", "555000100", "--kok", kok, TAKLIT_KIP="kismi")
    assert kismi.returncode == 0 and "UYARI" in kismi.stdout, "yarım tutan künye uyarısız geçmez"


def test_getir_bulunamayan_kararda_hatayi_soyler(ortam):
    _t, kok, e = ortam
    _dava_ac(e, kok)
    cp = _kos(e, "getir", "999", "--kok", kok)
    assert cp.returncode == 2 and "Karar bulunamadi" in cp.stderr and "Traceback" not in cp.stderr


@pytest.mark.parametrize("kimlik", ["../../x", "555000100/..", "a b", ""])
def test_getir_kimlik_dosya_yoluna_donusemez(ortam, kimlik):
    _t, kok, e = ortam
    _dava_ac(e, kok)
    assert _kos(e, "getir", kimlik, "--kok", kok).returncode == 2


def test_getir_dava_klasoru_acilmamissa_yazmaz(ortam):
    _t, kok, e = ortam
    cp = _kos(e, "getir", "555000100", "--kok", kok)
    assert cp.returncode == 2 and "init" in cp.stderr and not (kok / "_oa").exists()


def test_getir_alinti_sinamasi(ortam):
    _t, kok, e = ortam
    _dava_ac(e, kok)
    tamam = _kos(e, "getir", "555000100", "--kok", kok, "--alinti", ALINTI)
    assert tamam.returncode == 0 and "birebir" in tamam.stdout
    yok = _kos(e, "getir", "555000100", "--kok", kok, "--alinti", "Bu cümle kararda hiç geçmiyor.")
    assert yok.returncode == 1 and "ALINTI TUTMADI" in yok.stdout


# ── uçtan uca: köprünün yazdığı komut kütüğün kapısından gerçekten geçer ────────────────

def test_getirilen_karar_teyit_kutugune_ve_kunye_kapisina_gecer(ortam):
    _t, kok, e = ortam
    _dava_ac(e, kok)
    taslak = kok / "taslak.md"
    taslak.write_text("Yargıtay 20. HD, E. 2099/3819, K. 2099/6665 sayılı kararı uyarınca zarar giderilmelidir.\n", encoding="utf-8")
    cp = _kos(e, "getir", "555000100", "--kok", kok)
    assert _kos(e, taslak, "--kok", kok, betik=KUNYE_TEYIT).returncode == 1, "getirmek teyit değildir: kütüksüz künye geçmemeli"
    adres = re.search(r"--kaynak-url (\S+)", cp.stdout).group(1)
    ham = re.search(r'--dokum-icerik "@([^"]+)"', cp.stdout).group(1)
    sonuc = re.search(r'--sonuc "([^"]+)"', cp.stdout).group(1)
    t = _kos(e, "teyit", "--kok", kok, "--arac", "ictihat_getir", "--sorgu", "su sızıntısı kat mülkiyeti", "--sonuc", sonuc,
             "--kaynak-url", adres, "--dokum-icerik", "@" + ham, "--dokum-sinifi", "tam-metin", "--damga", "LEHE",
             "--ilgili-kisim", ALINTI, "--bag", "Somut olayda da üst kattan sızan su zarar vermiştir; doğrudan uygulanır.", betik=OA_HAFIZA)
    assert t.returncode == 0, t.stdout + t.stderr
    k = _kos(e, taslak, "--kok", kok, betik=KUNYE_TEYIT)
    assert k.returncode == 0, k.stdout + k.stderr


def test_arsiv_aramasi_kutukte_arama_sinifidir():
    """Aday listesi damga taşıyamaz: tam metin okunmadan LEHE denemez."""
    oh = _yukle(OA_HAFIZA, "_oh_yerel_arsiv")
    for ad in ("ictihat_onbellekte_ara", "ictihat_ara_coklu"):
        assert ad in oh.ARAMA_ARACLARI and ad not in oh.GETIR_ARACLARI
        assert oh.ARAC_TUR_UYUMU[ad] == oh.ARAC_TUR_UYUMU["ictihat_ara"]


# ── sözleşme ────────────────────────────────────────────────────────────────────────────

def test_kopru_ag_kitapligi_tasimaz_ve_sabit_kisisel_yol_icermez():
    metin = _oku(BETIK)
    for ad in ("urllib.request", "import socket", "http.client", "requests", "__import__"):
        assert ad not in metin, "ağ kitaplığı: %r" % ad
    assert "__OA_UTF8_GUARD__" in metin and "Users\\" not in metin and "/Users/" not in metin


def test_beceri_metni_koprunun_yerini_ve_sinirini_soyler():
    s = _oku(SKILLS / "oa-ictihat" / "SKILL.md")
    bolum = s[s.index("## Yerel karar arşivi"):].split("\n## ")[0]
    for p in ("yerel_arsiv.py", "ictihat_onbellekte_ara", "olay", "ADAY", "--dokum-icerik", "Layer 0", "kurulu değilse",
              "yapimci", "https://github.com/bcancapar-spec/cancapar", "teyit"):
        assert p in bolum, "eksik: %r" % p
    r = _oku(SKILLS / "ortak-avukat" / "references" / "resmi-kaynaklar.md")
    assert "yerel_arsiv.py" in r and "yol\nharitasındadır" not in r
    assert "yerel_arsiv.py" in _oku(SKILLS / "oa-ictihat" / "README.md")
