# -*- coding: utf-8 -*-
"""AÇILIŞ BAĞLAMI — süre nöbeti oturum açılırken modelin önüne gelir.

NEDEN VAR: anayasa m.2 — süre, dosyadaki telafisi olmayan tek hatadır. Süre nöbetçisi
(`sure_nobetci.py`) vardı ama hiçbir kancaya bağlı değildi: çalışması modelin onu
hatırlayıp koşmasına kalmıştı ("disk pasiftir, kimseyi dürtmez"). Açılış kancası
(SessionStart) ise yalnız script envanterini veriyordu. Sonuç: son günü geçmiş ya da
bugün dolan bir kayıt defterde dururken oturum hiçbir uyarı almadan açılabiliyordu.

Sözleşme:
  (1) `sure_nobetci.nobet_ozeti(kok)` YAN ETKİSİZ özet döndürür (basmaz, çıkmaz,
      yazmaz) ve nöbetçinin komut satırıyla AYNI ayrıştırmayı kullanır.
  (2) Açılış kancası dava klasöründe `_oa` varsa bağlama SÜRE NÖBETİ bloğu ekler:
      geçmiş/bugün ve 7 gün içinde dolan kayıtlar tarihleriyle; defter okunamıyorsa
      "nöbet kör" uyarısı; acil kayıt yoksa tek satır ve nöbetin sınırı (yalnız deftere
      işlenmiş süreyi görür). `_oa` yoksa süre satırı YOKTUR (gürültü yok).
  (3) Kanca ASLA bloklamaz (çıkış 0) ve envanter enjeksiyonu aynen sürer.
  (4) Bağlam sıkıştırıldıktan sonraki açılışta (source=compact) model dosya durumunu
      diskten kurmaya yönlendirilir (anayasa m.5: künye ve tarih özetten alınmaz).

Fikstürler kurgusaldır; müvekkil verisi yoktur.
"""
import datetime
import importlib.util
import json
import os
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
PK = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
NOBETCI = SKILLS / "oa-sure" / "scripts" / "sure_nobetci.py"
BUGUN = datetime.date.today()


def _gun(fark):
    return (BUGUN + datetime.timedelta(days=fark)).isoformat()


def _nobetci():
    spec = importlib.util.spec_from_file_location("_acilis_sure_nobetci", NOBETCI)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _env():
    env = dict(os.environ)
    env.pop("CLAUDE_PROJECT_DIR", None)
    return env


def _kur(kok, defter=None, ham=None, oa=True):
    """Kurgusal dava klasörü (üç NNN_ evrak) ve isteğe bağlı süre defteri."""
    for i in ("001", "002", "003"):
        (kok / f"{i}_Kurgusal_Evrak.pdf").write_text("kurgusal", encoding="utf-8")
    if oa:
        (kok / "_oa").mkdir()
    if ham is not None:
        (kok / "_oa" / "sureler.json").write_bytes(ham)
    elif defter is not None:
        (kok / "_oa" / "sureler.json").write_text(
            json.dumps({"flagler": defter}, ensure_ascii=False), encoding="utf-8")
    return kok


def _acilis(kok, payload=None):
    cp = subprocess.run([sys.executable, "-X", "utf8", str(PK), "--hook-acilis", "--kok", str(kok)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace",
                        cwd=str(kok), timeout=120, env=_env(),
                        input=json.dumps(payload) if payload else "")
    assert cp.returncode == 0, "SessionStart kancası ASLA bloklamaz:\n" + (cp.stderr or "")
    cikti = (cp.stdout or "").strip()
    if not cikti:
        return ""
    ozgu = json.loads(cikti)["hookSpecificOutput"]
    assert ozgu["hookEventName"] == "SessionStart"
    return ozgu["additionalContext"]


def _k(fark, aciklama, **ek):
    d = {"son_gun": _gun(fark), "tarih": _gun(fark), "aciklama": aciklama, "tur": "usul"}
    d.update(ek)
    return d


KARMA = [
    _k(-3, "kurgusal geçmiş süre"),
    _k(0, "kurgusal bugün dolan süre"),
    _k(3, "kurgusal yaklaşan süre"),
    _k(40, "kurgusal ileri süre"),
    _k(-10, "kurgusal iptal edilmiş süre", iptal=True),
    {"tur": "asama", "asama": "kurgusal aşama", "pipeline_adimi": 8,
     "aciklama": "kurgusal aşama işlemi", "kural": "kurgusal"},
    {"son_gun": "yakında", "aciklama": "kurgusal tarihsiz kayıt"},
]


# ── (1) yan etkisiz özet ────────────────────────────────────────────────────
def test_nobet_ozeti_siniflari_ayirir(tmp_path, capsys):
    kok = _kur(tmp_path, KARMA)
    once = (kok / "_oa" / "sureler.json").read_bytes()
    o = _nobetci().nobet_ozeti(str(kok), bugun=BUGUN)
    assert o["durum"] == "tamam" and o["hata"] is None
    assert [a["gun"] for a in o["acil"]] == [_gun(-3), _gun(0)]
    assert [a["gun"] for a in o["yaklasan"]] == [_gun(3)]
    assert (o["ileri"], o["kapali"], o["asama"], o["bozuk"]) == (1, 1, 1, 1)
    assert "kurgusal geçmiş süre" in o["acil"][0]["aciklama"]
    assert (kok / "_oa" / "sureler.json").read_bytes() == once      # yazmaz
    assert capsys.readouterr().out == ""                             # basmaz


def test_nobet_ozeti_defter_durumlari(tmp_path):
    n = _nobetci()
    a = tmp_path / "a"
    a.mkdir()
    assert n.nobet_ozeti(str(_kur(a)))["durum"] == "defter-yok"
    b = tmp_path / "b"
    b.mkdir()
    assert n.nobet_ozeti(str(_kur(b, [])))["durum"] == "bos"
    c = tmp_path / "c"
    c.mkdir()
    o = n.nobet_ozeti(str(_kur(c, ham=b'{"flagler": [{"son_gun": "2099-01-15"')))
    assert o["durum"] == "okunamadi" and o["hata"]
    d = tmp_path / "d"
    d.mkdir()
    assert n.nobet_ozeti(str(_kur(d, ham=b"42")))["durum"] == "sema"
    e = tmp_path / "e"
    e.mkdir()
    o = n.nobet_ozeti(str(_kur(e, ham=b"\xef\xbb\xbf" + json.dumps(
        {"flagler": [_k(0, "kurgusal BOM'lu defter")]}).encode("utf-8"))))
    assert o["durum"] == "tamam" and len(o["acil"]) == 1


def test_ozet_ile_komut_satiri_AYNI_hukmu_verir(tmp_path):
    """Özet ve komut satırı aynı ayrıştırıcıyı kullanır: biri acil derken öteki
    sessiz kalamaz."""
    n = _nobetci()
    for ad, defter, acil_bekle in (("acil", [_k(3, "kurgusal yaklaşan")], True),
                                   ("sakin", [_k(40, "kurgusal ileri")], False)):
        kok = tmp_path / ad
        kok.mkdir()
        _kur(kok, defter)
        cp = subprocess.run([sys.executable, "-X", "utf8", str(NOBETCI), "--kok", str(kok)],
                            capture_output=True, text=True, encoding="utf-8",
                            errors="replace", cwd=str(kok), timeout=120)
        o = n.nobet_ozeti(str(kok))
        assert bool(o["acil"] or o["yaklasan"]) is acil_bekle
        assert (cp.returncode == 3) is acil_bekle, cp.stdout


# ── (2) açılış kancası ──────────────────────────────────────────────────────
def test_acilis_gecmis_ve_bugun_dolan_sureyi_TARIHIYLE_soyler(tmp_path):
    metin = _acilis(_kur(tmp_path, KARMA))
    assert "SÜRE NÖBETİ" in metin
    for parca in (_gun(-3), "kurgusal geçmiş süre", _gun(0), "kurgusal bugün dolan süre",
                  _gun(3), "kurgusal yaklaşan süre"):
        assert parca in metin, parca
    assert "kurgusal ileri süre" not in metin and "kurgusal iptal edilmiş süre" not in metin
    assert "avukat" in metin.lower()
    assert "udf_yaz.py üzerinden" in metin, "envanter enjeksiyonu düşmüş"


def test_acilis_defter_okunamiyorsa_NOBET_KOR_der(tmp_path):
    metin = _acilis(_kur(tmp_path, ham=b'{"flagler": [{"son_gun": "2099-01-15"'))
    assert "SÜRE DEFTERİ OKUNAMADI" in metin and "KÖR" in metin


def test_acilis_acil_kayit_yoksa_tek_satir_ve_NOBETIN_SINIRI(tmp_path):
    metin = _acilis(_kur(tmp_path, [_k(40, "kurgusal ileri süre")]))
    assert "7 gün içinde dolan kayıt yok" in metin
    assert "yalnız deftere" in metin, "nöbetin sınırı (deftere işlenmemiş süreyi görmez) yazılmalı"
    assert "kurgusal ileri süre" not in metin


def test_acilis_defter_bossa_ya_da_yoksa_SURENIN_ISLENMEDIGINI_soyler(tmp_path):
    a = tmp_path / "a"
    a.mkdir()
    b = tmp_path / "b"
    b.mkdir()
    for metin in (_acilis(_kur(a)), _acilis(_kur(b, []))):
        assert "SÜRE NÖBETİ" in metin and "kayıt yok" in metin and "hesapla_sure.py" in metin


def test_acilis_oa_yokken_sure_satiri_YOK(tmp_path):
    """Hat henüz açılmamış klasörde süre satırı gürültüdür; envanter yine gelir."""
    metin = _acilis(_kur(tmp_path, oa=False))
    assert "udf_yaz.py üzerinden" in metin and "SÜRE NÖBETİ" not in metin


def test_acilis_cok_kayitta_ilk_besi_ve_KALAN_SAYIYI_yazar(tmp_path):
    metin = _acilis(_kur(tmp_path, [_k(-i, "kurgusal geçmiş %d" % i) for i in range(1, 9)]))
    assert metin.count("kurgusal geçmiş") == 5 and "+3" in metin


def test_acilis_BUGUN_dolan_kayit_eski_gecmislerin_arkasinda_KAYBOLMAZ(tmp_path):
    """Liste beş satırla sınırlıdır; bugün dolan süre hâlâ kurtarılabilir tek kayıttır,
    çok sayıda eski kaydın arkasında "+N" içine düşmemelidir."""
    defter = [_k(-i, "kurgusal geçmiş %d" % i) for i in range(1, 9)]
    defter.append(_k(0, "kurgusal BUGÜN dolan"))
    metin = _acilis(_kur(tmp_path, defter))
    assert "kurgusal BUGÜN dolan" in metin
    assert metin.index("kurgusal BUGÜN dolan") < metin.index("kurgusal geçmiş 1")
    assert "kurgusal geçmiş 8" not in metin and "+4" in metin


def test_acilis_baglami_en_kotu_durumda_TAVANIN_ALTINDA(tmp_path):
    """Kancanın bağlam tavanı 10.000 karakterdir; aşan çıktı modele gösterilmez
    (dosyaya alınır, yalnız ilk 2.000 karakteri önizlenir). Süre bloğu uzun
    açıklamalarla ve çok kayıtla bile envanteri tavanın dışına itmemelidir."""
    uzun = "kurgusal çok uzun açıklama " * 40
    defter = ([_k(-i, uzun + str(i)) for i in range(1, 12)]
              + [_k(i, uzun + str(i)) for i in range(1, 8)]
              + [{"son_gun": "yakında", "aciklama": uzun}])
    kok = _kur(tmp_path, defter)
    metin = _acilis(kok, {"hook_event_name": "SessionStart", "source": "compact",
                          "session_id": "kurgusal-oturum", "cwd": str(kok)})
    assert len(metin) < 8000, len(metin)
    assert "udf_yaz.py üzerinden" in metin and "EVRAK GÜVENLİĞİ" in metin


# ── (4) sıkıştırma sonrası açılış ───────────────────────────────────────────
def test_acilis_sikistirma_sonrasi_DISKTEN_KUR_der(tmp_path):
    kok = _kur(tmp_path, [_k(40, "kurgusal ileri süre")])
    metin = _acilis(kok, {"hook_event_name": "SessionStart", "source": "compact",
                          "session_id": "kurgusal-oturum", "cwd": str(kok)})
    assert "BAĞLAM SIKIŞTIRILDI" in metin and "_oa/DURUM.md" in metin


def test_acilis_olagan_baslangicta_sikistirma_uyarisi_YOK(tmp_path):
    kok = _kur(tmp_path, [_k(40, "kurgusal ileri süre")])
    metin = _acilis(kok, {"hook_event_name": "SessionStart", "source": "startup",
                          "session_id": "kurgusal-oturum", "cwd": str(kok)})
    assert "BAĞLAM SIKIŞTIRILDI" not in metin
