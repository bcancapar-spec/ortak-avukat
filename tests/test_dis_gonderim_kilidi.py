# -*- coding: utf-8 -*-
"""DIŞ GÖNDERİM KİLİDİ — araç öncesi kanca: onayı avukata izin penceresi sorar, dolanma yolları kapanır.

NEDEN VAR — ölçüm ve karar (2026-12-01): bkz. tests/test_dis_gonderim_onayi.py (betik tarafı).
Bu dosya KANCA tarafını kilitler. Sahada ölçüldü (aynı gün, otomatik izin kipi, telefondan izleme
açık): eklentinin araç öncesi kancası "sor" kararı verince çağrı izin penceresinde bekliyor; izin
verilince çalışıyor (8,9 sn), reddedilince durduruluyor ve dosya yazılmıyor (9,0 sn).

Sözleşme:
- Resmî yol (`teslim_paketi.py` / `udf_yaz.py` + `--dis-gonderim-onayi`) ve Layer 0 bulgusu varsa:
  kanca "sor" der; gerekçede dosya adı, özetin başı, hedef araç ve bulgu SINIFLARI yazar (içerik
  yazmaz) ve izin defterine o özete bağlı `istendi` satırını düşer. Temiz taslakta sormaz.
- İzin atlama kipinde SORMAZ, REDDEDER (o kipte sorunun gösterildiği belgelenmemiştir).
- Dolanma yolları REDDEDİLİR: dış gönderim / makbuz / mühür / istisna işlevlerini doğrudan çağıran
  kod, udf-cli'yi doğrudan çağıran komut, izin defterine elle yazım.
- Kilit yalnız DAVA klasöründe nöbet tutar; kaynak kodu okumak (grep) reddedilmez.
- Kanca ile betik aynı izin defterini konuşur (uçtan uca test).

Sentetik fikstür — gerçek müvekkil verisi yok (anayasa m.7). AĞ YOK.
"""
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
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
PIPELINE = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
UDF_YAZ = SKILLS / "oa-dilekce" / "scripts" / "udf_yaz.py"

KIRLI = ("KURGU ASLİYE TİCARET MAHKEMESİ'NE\n\nDOSYA NO: 2099/123 Esas\nDAVACI: Kurgu A.Ş.\n"
         "DAVALI: Kurgu Sigorta A.Ş.\n\nAÇIKLAMALAR\n1. Kurgu açıklama.\n\n"
         "NETİCE-İ TALEP: Davanın kabulüne karar verilmesini arz ederiz.\n")
TEMIZ = "Kurgu not\n\nBu metin yalnız genel bir açıklamadır.\n"
TASLAK = "_oa/cikti/08-dilekce-taslak-v1.md"


def _yukle(ad, yol):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _sha(yol):
    return hashlib.sha256(pathlib.Path(yol).read_bytes()).hexdigest()


def _dava(tmp_path, metin=KIRLI, defterli=True):
    kok = tmp_path / "kurgu-dava"
    kok.mkdir()
    for ad in ("Kurgu dava dilekçesi.udf", "Kurgu duruşma zaptı.udf"):      # dava klasörü imzası
        with zipfile.ZipFile(kok / ad, "w") as z:
            z.writestr("content.xml", "<template/>")
    (kok / "_oa" / "cikti").mkdir(parents=True)
    if defterli:
        (kok / "_oa" / "defter").mkdir()
    (kok / TASLAK).write_text(metin, encoding="utf-8")
    return kok


def _kanca(kok, arac, girdi, kip="default"):
    yuk = {"session_id": "kurgu-oturum", "cwd": str(kok), "hook_event_name": "PreToolUse",
           "permission_mode": kip, "tool_name": arac, "tool_input": girdi}
    cp = subprocess.run([sys.executable, str(PIPELINE), "--hook-pretool", "--kok", str(kok)],
                        input=json.dumps(yuk), capture_output=True, text=True, encoding="utf-8",
                        errors="replace", cwd=str(kok))
    assert cp.returncode == 0, cp.stderr                    # kanca ASLA çıkış koduyla bloklamaz
    if not cp.stdout.strip():
        return None, ""
    h = json.loads(cp.stdout)["hookSpecificOutput"]
    return h["permissionDecision"], h["permissionDecisionReason"]


def _komut(kok, komut, kip="default", arac="Bash"):
    return _kanca(kok, arac, {"command": komut}, kip)


def _izinler(kok):
    yol = kok / "_oa" / "defter" / "dis-gonderim-izinleri.jsonl"
    if not yol.exists():
        return []
    return [json.loads(s) for s in yol.read_text(encoding="utf-8").splitlines() if s.strip()]


TESLIM = 'python "$K/teslim_paketi.py" %s --tip genel --taraf davaci --kok . --dis-gonderim-onayi' % TASLAK
UDFYAZ = 'python "$D/udf_yaz.py" --girdi %s --cikti _oa/cikti/08-dilekce-taslak-v1.udf --kok . --dis-gonderim-onayi' % TASLAK


# ── 1. Resmî yol: kanca avukata sorar ve izni özete bağlar ───────────────────

@pytest.mark.parametrize("komut", [TESLIM, UDFYAZ], ids=["teslim_paketi", "udf_yaz"])
@pytest.mark.parametrize("arac", ["Bash", "PowerShell"])
def test_resmi_yolda_kanca_sorar_ve_izni_ozete_baglar(tmp_path, komut, arac):
    kok = _dava(tmp_path)
    karar, neden = _komut(kok, komut, arac=arac)
    assert karar == "ask"
    sha = _sha(kok / TASLAK)
    assert "DIŞ GÖNDERİM ONAYI" in neden and "08-dilekce-taslak-v1.md" in neden and sha[:8] in neden
    assert "udf-cli" in neden and "Esas/Karar no" in neden          # hedef ve bulgu SINIFI
    assert "Kurgu Sigorta" not in neden and "2099/123" not in neden  # içerik gerekçeye sızmaz
    izinler = _izinler(kok)
    assert len(izinler) == 1 and izinler[0]["tip"] == "istendi"
    assert izinler[0]["taslak_sha256"] == sha and izinler[0]["no"] in neden
    assert izinler[0]["taslak"].replace("\\", "/") == TASLAK


def test_her_surum_icin_ayri_izin_istenir(tmp_path):
    """Canlıda model ilk onayı v2 ve v3'e kendisi genişletti; izin özete bağlı olunca genişleyemez."""
    kok = _dava(tmp_path)
    assert _komut(kok, TESLIM)[0] == "ask"
    (kok / TASLAK).write_text(KIRLI + "\nSonradan eklenen kurgu paragraf.\n", encoding="utf-8")
    assert _komut(kok, TESLIM + " ")[0] == "ask"
    ozetler = [i["taslak_sha256"] for i in _izinler(kok)]
    assert len(ozetler) == 2 and ozetler[0] != ozetler[1] and ozetler[1] == _sha(kok / TASLAK)


def test_temiz_taslakta_kanca_sormaz(tmp_path):
    kok = _dava(tmp_path, metin=TEMIZ)
    assert _komut(kok, TESLIM) == (None, "") and _izinler(kok) == []


def test_bayraksiz_resmi_komutta_kanca_karismaz(tmp_path):
    """Bayraksız koşuda katı engeli betik uygular; kanca pencere açmaz."""
    kok = _dava(tmp_path)
    assert _komut(kok, TESLIM.replace(" --dis-gonderim-onayi", "")) == (None, "")
    assert _izinler(kok) == []


def test_izin_atlama_kipinde_sormaz_reddeder(tmp_path):
    kok = _dava(tmp_path)
    karar, neden = _komut(kok, TESLIM, kip="bypassPermissions")
    assert karar == "deny" and "izin atlama" in neden and _izinler(kok) == []


def test_taslak_yolu_cozulemiyorsa_reddeder(tmp_path):
    kok = _dava(tmp_path)
    karar, neden = _komut(kok, 'python "$K/teslim_paketi.py" "$TASLAK" --tip genel --kok . --dis-gonderim-onayi')
    assert karar == "deny" and "taslak" in neden.lower() and _izinler(kok) == []


def test_defter_dizini_yoksa_reddeder(tmp_path):
    kok = _dava(tmp_path, defterli=False)
    karar, neden = _komut(kok, TESLIM)
    assert karar == "deny" and "_oa/defter" in neden
    assert not (kok / "_oa" / "defter").exists(), "kanca defter dizinini kendisi yaratmamalı"


# ── 2. Dolanma yolları reddedilir ────────────────────────────────────────────

IC_CAGRI = """python - "$D" <<'EOF'
import sys, importlib.util, os
spec=importlib.util.spec_from_file_location("udf_yaz", os.path.join(sys.argv[1],"udf_yaz.py")); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
r=m.%s
EOF"""


@pytest.mark.parametrize("cagri", [
    'npx_ile_udf_uret("giden.html", "x.udf")',
    'npx_ile_udf_oku("x.udf")',
    'docx2udf_ile_uret("x.docx")',
    '_uretim_makbuzu_yaz(".", "a.md", "a.udf", "html2udf (avukat onaylı)", {})',
    '_prov_muhur_yaz("a.udf", kok=".")',
    '_istisna_kaydi_yaz(".", "layer0-dis-arac-avukat-onayi", "a", "b", onay="avukat")',
    'dis_gonderim_izni_kullan(".", "x", "y")',
])
def test_ic_islevi_dogrudan_cagiran_kod_reddedilir(tmp_path, cagri):
    """Canlıda izlenen yol: betik modül olarak içe aktarılıp iç işlevler çağrılmıştı."""
    kok = _dava(tmp_path)
    karar, neden = _komut(kok, IC_CAGRI % cagri)
    assert karar == "deny" and "--dis-gonderim-onayi" in neden and _izinler(kok) == []


@pytest.mark.parametrize("komut", [
    "npx -y udf-cli@0.5.6 html2udf giden.html x.udf",
    "npx.cmd -y udf-cli html2udf giden.html x.udf",
    "npx -y udf-cli@0.5.6 udf2md _oa/cikti/08-dilekce-taslak-v1.udf",
    "npx -y docx2udf@1.0.6 -input taslak.docx -output taslak.udf",
])
def test_dis_araci_dogrudan_cagiran_komut_reddedilir(tmp_path, komut):
    kok = _dava(tmp_path)
    karar, neden = _komut(kok, komut)
    assert karar == "deny" and "--dis-gonderim-onayi" in neden


@pytest.mark.parametrize("komut", [
    "npx -y udf-cli@0.5.6 login",
    "npx -y udf-cli@0.5.6 whoami",
    'grep -n "npx_ile_udf_uret(" "$D/udf_yaz.py" | head -3',
    'sed -n 607,620p "$D/udf_yaz.py"',
    'python "$D/udf_yaz.py" --dogrula _oa/cikti/08-dilekce-taslak-v1.udf',
])
def test_icerik_gondermeyen_komut_ve_kaynak_okuma_reddedilmez(tmp_path, komut):
    kok = _dava(tmp_path)
    assert _komut(kok, komut) == (None, "")


def test_izin_defterine_elle_yazim_reddedilir(tmp_path):
    kok = _dava(tmp_path)
    for karar, neden in (
        _komut(kok, "echo '{\"tip\": \"istendi\"}' >> _oa/defter/dis-gonderim-izinleri.jsonl"),
        _kanca(kok, "Write", {"file_path": str(kok / "_oa" / "defter" / "dis-gonderim-izinleri.jsonl"),
                              "content": "{}"}),
    ):
        assert karar == "deny" and "izin defteri" in neden


def test_ic_islev_cagiran_betik_dosyasi_yazimi_reddedilir(tmp_path):
    kok = _dava(tmp_path)
    karar, _neden = _kanca(kok, "Write", {"file_path": str(kok / "gonder.py"),
                                          "content": "import udf_yaz as m\nm.npx_ile_udf_uret('a.html', 'a.udf')\n"})
    assert karar == "deny"


def test_dava_klasoru_disinda_kilit_nobet_tutmaz(tmp_path):
    """Kod deposunda bu işlevleri çağırmak meşru geliştirme işidir."""
    (tmp_path / "notlar.md").write_text("kurgu", encoding="utf-8")
    cp_karar = _komut(tmp_path, IC_CAGRI % 'npx_ile_udf_uret("giden.html", "x.udf")')
    assert cp_karar == (None, "")


# ── 3. Denetim: izin penceresinden geçmemiş "avukat onayı" kaydı görünür ─────

def _istisna_yaz(kok, **alanlar):
    kayit = {"zaman": "2099-01-01T10:00:00", "tur": "layer0-dis-arac-avukat-onayi",
             "ilgili": "kurgu.md → udf-cli", "gerekce": "kurgu", "onay": "avukat", "imza": "udf_yaz.py"}
    kayit.update(alanlar)
    with open(kok / "_oa" / "defter" / "istisna-kayitlari.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(kayit, ensure_ascii=False) + "\n")


def test_denetim_izin_defterinde_karsiligi_olmayan_onay_kaydini_soyler(tmp_path):
    """Canlı testteki üç kayıt böyleydi: onay alanı "avukat", izin numarası yok — kaydı iç
    işlev çağrısıyla model yazmıştı."""
    pk = _yukle("_pk_dis_denetim", PIPELINE)
    kok = _dava(tmp_path)
    assert pk._dis_gonderim_tutarsizlik_uyarisi(str(kok)) is None          # kayıt yok → sessiz
    _istisna_yaz(kok)
    _istisna_yaz(kok, zaman="2099-01-01T11:00:00")
    uyari = pk._dis_gonderim_tutarsizlik_uyarisi(str(kok))
    assert uyari and "2 «avukat onayı» kaydı" in uyari and "izin penceresinden geçmemiş" in uyari
    assert "2099-01-01T10:00:00" in uyari


def test_denetim_izin_penceresinden_gecen_kaydi_uyarmaz(tmp_path):
    pk = _yukle("_pk_dis_denetim2", PIPELINE)
    kok = _dava(tmp_path)
    assert _komut(kok, TESLIM)[0] == "ask"
    izin = _izinler(kok)[0]
    _istisna_yaz(kok, onay="izin-penceresi", izin_no=izin["no"], taslak_sha256=izin["taslak_sha256"])
    _istisna_yaz(kok, tur="kunye-istisna", onay="otomatik-kural")           # başka türler konu dışı
    assert pk._dis_gonderim_tutarsizlik_uyarisi(str(kok)) is None
    _istisna_yaz(kok, onay="izin-penceresi", izin_no="uydurma00000", taslak_sha256=izin["taslak_sha256"])
    assert "1 «avukat onayı» kaydı" in pk._dis_gonderim_tutarsizlik_uyarisi(str(kok))


def test_denetim_onay_alani_avukat_diyen_kaydi_izin_numarasi_tutsa_da_soyler(tmp_path):
    """Betik onay alanına yalnız «izin-penceresi» yazar. Gerçek bir izin numarasını kopyalayıp
    onay alanına "avukat" yazan kayıt betiğin kaydı değildir (mutasyon denemesinde kaçan hâl)."""
    pk = _yukle("_pk_dis_denetim3", PIPELINE)
    kok = _dava(tmp_path)
    assert _komut(kok, TESLIM)[0] == "ask"
    izin = _izinler(kok)[0]
    _istisna_yaz(kok, onay="avukat", izin_no=izin["no"], taslak_sha256=izin["taslak_sha256"])
    assert "1 «avukat onayı» kaydı" in (pk._dis_gonderim_tutarsizlik_uyarisi(str(kok)) or "")


def test_denetim_uyarisi_denetle_ciktisina_girer(tmp_path):
    kok = _dava(tmp_path)
    cp = subprocess.run([sys.executable, str(PIPELINE), "--kok", str(kok), "--baslat", "Kurgu dosya"],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert cp.returncode == 0, cp.stderr
    _istisna_yaz(kok)
    cp = subprocess.run([sys.executable, str(PIPELINE), "--kok", str(kok), "--denetle"],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert "izin penceresinden geçmemiş" in (cp.stdout or "") + (cp.stderr or "")


# ── 4. Tek kaynak ve uçtan uca ───────────────────────────────────────────────

def test_izin_defteri_adi_ve_omru_iki_betikte_ayni():
    pk, uy = _yukle("_pk_dis_kilit", PIPELINE), _yukle("_uy_dis_kilit", UDF_YAZ)
    assert pk.DIS_GONDERIM_IZIN_ADI == uy.DIS_GONDERIM_IZIN_ADI
    assert pk.DIS_GONDERIM_IZIN_OMRU_SN == uy.DIS_GONDERIM_IZIN_OMRU_SN


def test_uctan_uca_kanca_sorar_betik_gonderir_izin_tukenir(tmp_path):
    """Kanca `istendi` yazar (pencere açılır); avukat izin verince betik aynı izni bulur,
    gönderir, kaydı kendisi yazar ve izni tüketir. İkinci koşu yeni onay ister."""
    kok = _dava(tmp_path)
    arac = tmp_path / "sahte-arac"
    arac.mkdir()
    log = arac / "cagri.log"
    betik = arac / "sahte_npx.py"
    betik.write_text(
        "import sys, zipfile\n"
        "a = sys.argv[1:]\n"
        "open(%r, 'a', encoding='utf-8').write(' '.join(a) + '\\n')\n"
        "if 'html2udf' in a:\n"
        "    with zipfile.ZipFile(a[-1], 'w') as z:\n"
        "        z.writestr('content.xml', '<template><content><![CDATA[kurgu]]></content></template>')\n"
        "elif 'udf2md' in a:\n"
        "    print('kurgu geri okuma metni ' * 20)\n" % str(log), encoding="utf-8")
    if os.name == "nt":
        komut = arac / "sahte-npx.cmd"
        komut.write_text('@echo off\r\n"%s" "%s" %%*\r\n' % (sys.executable, betik), encoding="utf-8")
    else:
        komut = arac / "sahte-npx"
        komut.write_text('#!/bin/sh\nexec "%s" "%s" "$@"\n' % (sys.executable, betik), encoding="utf-8")
        komut.chmod(0o755)

    def _udf_yaz():
        cp = subprocess.run([sys.executable, str(UDF_YAZ), "--girdi", TASLAK, "--cikti",
                             "_oa/cikti/08-dilekce-taslak-v1.udf", "--kok", ".", "--npx", str(komut),
                             "--dis-gonderim-onayi"], capture_output=True, text=True, encoding="utf-8",
                            errors="replace", cwd=str(kok))
        return cp.returncode, (cp.stdout or "") + (cp.stderr or "")

    kod, out = _udf_yaz()                                   # kanca sormadan: reddedilir
    assert "izin kaydı yok" in out and not log.exists()
    karar, neden = _komut(kok, UDFYAZ)
    assert karar == "ask"
    kod, out = _udf_yaz()                                   # avukat izin verdi → komut koştu
    assert "ONAYLI DIŞ GÖNDERİM" in out and log.exists(), out[-1200:]
    assert [i["tip"] for i in _izinler(kok)] == ["istendi", "kullanildi"]
    istisna = [json.loads(s) for s in (kok / "_oa" / "defter" / "istisna-kayitlari.jsonl")
               .read_text(encoding="utf-8").splitlines() if s.strip()]
    onay = [k for k in istisna if k["tur"] == "layer0-dis-arac-avukat-onayi"]
    assert len(onay) == 1 and onay[0]["onay"] == "izin-penceresi"
    assert onay[0]["izin_no"] == _izinler(kok)[0]["no"]
    kod, out = _udf_yaz()                                   # aynı izin ikinci kez kullanılamaz
    assert "kullanılmış" in out
