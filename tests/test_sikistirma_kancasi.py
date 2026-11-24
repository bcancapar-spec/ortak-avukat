# -*- coding: utf-8 -*-
"""SIKIŞTIRMA KANCASI (PreCompact) — özet yazılırken dosyanın hukuki omurgası korunur.

NEDEN VAR: uzun bir dosya çalışmasında bağlam dolunca konuşma özetlenir. Özet neyi
koruyacağını kendisi seçer; avukatın verdiği bir talimat, hesaplanmış bir son gün ya da
"bu künye teyit edilemedi" kaydı özette düşerse model sıkıştırmadan sonra bunları
bilmeden devam eder (docs/SICRAMA-NOTU.md §2: "muhakeme kapanışta buharlaşıyor").
Kanca ağında sıkıştırmaya bakan halka yoktu.

Sözleşme:
  (1) hooks.json PreCompact olayını `hook-sikistirma` kipine bağlar.
  (2) Dava klasöründe kip, özet için DÜZ METİN talimat basar (resmî belge: PreCompact
      kancasının stdout'u sıkıştırma özetinin talimatı olarak kullanılır): avukat
      talimat ve kararları, süreler, hattın yeri, teyitli/teyitsiz ayrımı, zaaflar,
      üretilen dosyalar. JSON basmaz.
  (3) Dava dışı klasörde SESSİZDİR.
  (4) ASLA bloklamaz: çıkış her zaman 0 (çıkış 2 sıkıştırmayı ENGELLERDİ).
  (5) Defter açıksa olay defterine `sikistirma` olayı düşer (bağlamın hangi anda
      özetlendiği sonradan görülebilsin); defter yoksa hiçbir şey yazılmaz.

Fikstürler kurgusaldır; müvekkil verisi yoktur.
"""
import json
import os
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
PLUGIN = REPO / "plugins" / "ortak-avukat"
PK = PLUGIN / "skills" / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
HOOKS_JSON = PLUGIN / "hooks" / "hooks.json"


def _env():
    env = dict(os.environ)
    env.pop("CLAUDE_PROJECT_DIR", None)
    return env


def _kos(kok, stdin_metni=""):
    cp = subprocess.run([sys.executable, "-X", "utf8", str(PK), "--hook-sikistirma",
                         "--kok", str(kok)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace",
                        cwd=str(kok), timeout=120, env=_env(), input=stdin_metni)
    return cp.returncode, (cp.stdout or ""), (cp.stderr or "")


def _dava_klasoru(kok, defterli=False):
    for i in ("001", "002", "003"):
        (kok / f"{i}_Kurgusal_Evrak.pdf").write_text("kurgusal", encoding="utf-8")
    if defterli:
        (kok / "_oa" / "defter").mkdir(parents=True)
    return kok


def test_hooks_json_PreCompact_olayini_hook_sikistirma_kipine_baglar():
    veri = json.loads(HOOKS_JSON.read_text(encoding="utf-8"))
    gruplar = veri["hooks"].get("PreCompact")
    assert gruplar, "PreCompact olayı kayıtlı değil"
    komutlar = [h["command"] for g in gruplar for h in g["hooks"]]
    assert len(komutlar) == 1 and komutlar[0].endswith('run-hook.cmd" hook-sikistirma'), komutlar
    assert "||" not in komutlar[0]


def test_dava_klasorunde_ozet_talimati_DUZ_METIN_basilir(tmp_path):
    kod, out, _ = _kos(_dava_klasoru(tmp_path),
                       json.dumps({"hook_event_name": "PreCompact", "trigger": "auto",
                                   "custom_instructions": None, "session_id": "kurgusal"}))
    assert kod == 0
    assert out.strip(), "dava klasöründe özet talimatı basılmalı"
    assert not out.lstrip().startswith("{"), "PreCompact çıktısı JSON değil düz metin olmalı"
    kucuk = out.lower()
    for parca in ("avukat", "süre", "son gün", "teyit", "teyitsiz", "zaaf", "evrak"):
        assert parca in kucuk, parca
    assert len(out) < 3000, "özet talimatı kısa kalmalı"


def test_dava_disi_klasorde_SESSIZ(tmp_path):
    (tmp_path / "notlar.md").write_text("sıradan depo", encoding="utf-8")
    kod, out, _ = _kos(tmp_path, json.dumps({"hook_event_name": "PreCompact", "trigger": "manual"}))
    assert kod == 0 and out.strip() == ""


def test_bozuk_ya_da_bos_yukte_de_ASLA_bloklamaz(tmp_path):
    kok = _dava_klasoru(tmp_path)
    for stdin_metni in ("", "bu json değil", "[1, 2, 3]"):
        kod, out, _ = _kos(kok, stdin_metni)
        assert kod == 0, "çıkış 2 sıkıştırmayı engellerdi"
        assert out.strip(), "yük okunamasa da dava klasöründe talimat basılır"


def test_defter_aciksa_SIKISTIRMA_olayi_deftere_duser(tmp_path):
    kok = _dava_klasoru(tmp_path, defterli=True)
    kod, _out, _ = _kos(kok, json.dumps({"hook_event_name": "PreCompact", "trigger": "manual",
                                         "session_id": "kurgusal-oturum"}))
    assert kod == 0
    defter = kok / "_oa" / "defter" / "pipeline-olaylar.jsonl"
    olaylar = [json.loads(s) for s in defter.read_text(encoding="utf-8").splitlines() if s.strip()]
    sik = [o for o in olaylar if o.get("tip") == "hook" and o.get("olay") == "sikistirma"]
    assert len(sik) == 1 and "manual" in sik[0]["not"], olaylar


def test_defter_yoksa_HICBIR_SEY_yazilmaz(tmp_path):
    kok = _dava_klasoru(tmp_path)
    once = sorted(p.name for p in kok.rglob("*"))
    kod, _out, _ = _kos(kok, json.dumps({"hook_event_name": "PreCompact", "trigger": "auto"}))
    assert kod == 0
    assert sorted(p.name for p in kok.rglob("*")) == once, "defter yokken dizin/dosya yaratıldı"
