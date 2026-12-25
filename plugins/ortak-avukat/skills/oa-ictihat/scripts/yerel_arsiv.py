#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
yerel_arsiv.py — YEREL KARAR ARŞİVİ KÖPRÜSÜ (2026-12-25 avukat kararı).

NEDEN VAR: Keşif web aramasıydı; web aracı portal sayfasının İŞLENMİŞ metnini verir, kelimesi kelimesine
tam metin garanti değildir. Avukatın bilgisayarında kurulu yerel karar arşivi (hukuk-mcp, aynı yazarın açık
kaynak programı: https://github.com/bcancapar-spec/cancapar) OLAY ANLATIMIYLA arar ve kararın resmî metnini
ham verir. Bu betik onu Ortak Avukat'ın teyit düzenine bağlar.

SINIRLAR (gevşetilmez):
  • Arşivden gelen karar ADAYDIR, teyit değildir. Betik kütüğe ve döküm evrenine YAZMAZ, damga ATAMAZ;
    tek yazar `oa_hafiza.py teyit`tir. `getir` hazır komutu basar; damgayı, alıntıyı ve bağı okuyan verir.
  • Olay anlatımı ve hukuki terimler arşive gitmeden ÖNCE Layer 0 taramasından geçer (kütükle aynı süzgeç):
    olay bilgisayarda kalır, ama terimlerle resmî sitede de arama yapılır.
  • `getir` metni sayfa sayfa toplar; uzunluk, belge özeti (sha256) ya da adres tutmazsa dosya YAZILMAZ.
  • Betik ağ kitaplığı taşımaz. Resmî siteye giden yalnız arşiv programının kendisidir.
  • Arşiv kurulu değilse aile eskisi gibi çalışır: resmî portal + web araçları. Eklenti MCP sunucusu ilan etmez.

Arşiv programı şu sırayla bulunur: `OA_YEREL_ARSIV` ortam değişkeni (programın yolu) → avukatın Claude Code
ayarındaki hukuk-mcp kaydı (aynı komut, aynı ayarlar) → PATH'teki `hukuk-mcp`.

Kullanım:
  python yerel_arsiv.py durum
  python yerel_arsiv.py ara --olay "<olay, kişi adı yazmadan>" --terimler "<hukuki terimler>"
         [--daire "3. Hukuk Dairesi"] [--yil 2021] [--en-eski-yil 2015] [--olay-tarihi GG.AA.YYYY]
         [--limit 15] [--yalniz-yerel] [--sorgu-onayli]
  python yerel_arsiv.py getir <belge kimliği> --kok <DAVA KÖKÜ> [--alinti "<dilekçeye girecek cümle>"]

Çıkış kodu: 0 tamam · 1 alıntı metinde yok · 2 RET (girdi ya da metin kabul edilmedi) · 3 arşiv yok/yanıtsız.
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import argparse
import importlib.util
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time

DEPO = "https://github.com/bcancapar-spec/cancapar"
_BURASI = os.path.dirname(os.path.abspath(__file__))
_SKILLS = os.path.normpath(os.path.join(_BURASI, "..", ".."))
OA_HAFIZA = os.path.join(_SKILLS, "oa-pipeline", "scripts", "oa_hafiza.py")
KUNYE_ORTAK = os.path.join(_SKILLS, "oa-kontrol", "scripts", "kunye_ortak.py")
# İlk arama arşivin modellerini belleğe alır; süre buna göre geniştir (ortamdan kısaltılabilir).
BEKLEME_SN = 300
_PROGRAM_RE = re.compile(r"hukuk[-_]mcp", re.I)
_KIMLIK_RE = re.compile(r"[A-Za-z0-9_-]{1,64}")
_MAHKEME = {"yargitay": "Yargıtay", "danistay": "Danıştay"}
PARCA_UZUNLUGU = 320


class ArsivYok(Exception):
    """Program bulunamadı ya da yanıt vermedi — çıkış 3; aile resmî portal yoluyla sürer."""


class Ret(Exception):
    """Girdi ya da gelen metin kabul edilmedi — çıkış 2; hiçbir dosya yazılmaz."""


def _modul(yol, ad):
    try:
        spec = importlib.util.spec_from_file_location(ad, yol)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    except Exception as e:
        raise Ret(f"aile betiği yüklenemedi: {os.path.basename(yol)} ({type(e).__name__}) — denetimsiz devam edilmez "
                  "(fail-closed). Eklentiyi güncelleyin.")


# ── arşiv programını bulma ──────────────────────────────────────────────────────────────

def _claude_kaydi():
    """Claude Code kullanıcı ayarındaki hukuk-mcp kaydı: (komut, ortam) ya da None. Başka kayda dokunulmaz."""
    taban = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~")
    try:
        with open(os.path.join(taban, ".claude.json"), encoding="utf-8") as f:
            kayitlar = json.load(f).get("mcpServers") or {}
        for k in kayitlar.values():
            komut = [str(k.get("command") or "")] + [str(a) for a in k.get("args") or []]
            if komut[0] and any(_PROGRAM_RE.search(os.path.basename(p.replace("\\", "/"))) for p in komut):
                return komut, {str(a): str(b) for a, b in (k.get("env") or {}).items()}
    except (OSError, ValueError, AttributeError, TypeError):
        pass
    return None


def arsiv_komutu():
    """Arşiv programının başlatma komutu: (komut listesi, ek ortam)."""
    yol = os.environ.get("OA_YEREL_ARSIV", "").strip()
    if yol:
        if not os.path.isfile(yol):
            raise ArsivYok("OA_YEREL_ARSIV ortam değişkeninin gösterdiği program bulunamadı.")
        return ([sys.executable, yol] if yol.lower().endswith(".py") else [yol]), {}
    kayit = _claude_kaydi()
    if kayit:
        return kayit
    yol = shutil.which("hukuk-mcp")
    if yol:
        return [yol], {}
    raise ArsivYok("Yerel karar arşivi bu bilgisayarda KURULU DEĞİL.")


# ── arşivle konuşma (stdio, satır başına bir JSON-RPC iletisi) ──────────────────────────

class Arsiv:
    def __init__(self):
        komut, ortam = arsiv_komutu()
        try:
            self.bekleme = float(os.environ.get("OA_YEREL_ARSIV_BEKLEME") or BEKLEME_SN)
        except ValueError:
            self.bekleme = float(BEKLEME_SN)
        try:
            self._p = subprocess.Popen(komut, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                                       env=dict(os.environ, **ortam),
                                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        except OSError as e:
            raise ArsivYok(f"Arşiv programı başlatılamadı ({type(e).__name__}).")
        self._gelen = queue.Queue()
        self._sira = 0
        threading.Thread(target=self._oku, daemon=True).start()

    def __enter__(self):
        try:
            self._sor("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                                     "clientInfo": {"name": "ortak-avukat", "version": "1"}})
            self._yaz({"jsonrpc": "2.0", "method": "notifications/initialized"})
        except BaseException:
            self.__exit__()
            raise
        return self

    def __exit__(self, *_):
        """Yalnız bu betiğin başlattığı süreç kapatılır; açık başka arşiv oturumlarına dokunulmaz."""
        try:
            self._p.stdin.close()
            self._p.wait(10 if self._p.poll() is None and self._sira > 1 else 1)
        except (OSError, subprocess.TimeoutExpired):
            self._p.kill()
            self._p.wait()

    def _oku(self):
        for satir in self._p.stdout:
            try:
                ileti = json.loads(satir.decode("utf-8"))
            except ValueError:
                continue
            if isinstance(ileti, dict):
                self._gelen.put(ileti)
        self._gelen.put(None)

    def _yaz(self, ileti):
        try:
            self._p.stdin.write(json.dumps(ileti, ensure_ascii=False).encode("utf-8") + b"\n")
            self._p.stdin.flush()
        except OSError:
            raise ArsivYok("Arşiv programı yanıt vermedi (kapandı).")

    def _sor(self, yontem, degerler):
        self._sira += 1
        no, son = self._sira, time.monotonic() + self.bekleme
        self._yaz({"jsonrpc": "2.0", "id": no, "method": yontem, "params": degerler})
        while True:
            try:
                ileti = self._gelen.get(timeout=max(0.01, son - time.monotonic()))
            except queue.Empty:
                raise ArsivYok(f"Arşiv programı {self.bekleme:.0f} saniyede yanıt vermedi.")
            if ileti is None:
                raise ArsivYok("Arşiv programı yanıt vermedi (kapandı).")
            if "method" in ileti:  # bildirim geçilir; sunucunun sorusu yanıtsız bırakılmaz
                if "id" in ileti:
                    self._yaz({"jsonrpc": "2.0", "id": ileti["id"], "result": {}} if ileti["method"] == "ping" else
                              {"jsonrpc": "2.0", "id": ileti["id"], "error": {"code": -32601, "message": "desteklenmiyor"}})
                continue
            if ileti.get("id") != no:
                continue
            if "error" in ileti:
                raise Ret("arşiv isteği reddetti: " + str((ileti["error"] or {}).get("message", ""))[:300])
            return ileti.get("result") or {}

    def arac(self, ad, **degerler):
        """Bir arşiv aracını çağırır; `hata` zarfı Ret olur, sessizce boş sonuç sayılmaz."""
        r = self._sor("tools/call", {"name": ad, "arguments": degerler})
        d = r.get("structuredContent")
        if not isinstance(d, dict):
            metin = "".join(p.get("text", "") for p in r.get("content") or [] if isinstance(p, dict))
            try:
                d = json.loads(metin)
            except ValueError:
                raise Ret("arşivin yanıtı okunamadı: " + metin[:300])
        if r.get("isError") or not isinstance(d, dict):
            raise Ret("arşiv hata döndürdü.")
        if d.get("hata"):
            raise (ArsivYok if d["hata"] == "kaynak_kapali" and d.get("kaynak") == "veriseti" else Ret)(
                str(d.get("mesaj") or d["hata"]))
        return d


# ── yardımcılar ─────────────────────────────────────────────────────────────────────────

def _bin(n):
    return f"{n:,}".replace(",", ".")


def _tek_satir(s, n=PARCA_UZUNLUGU):
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"


def _parca(s):
    """Arşiv parçası sözcük ortasından başlayabilir: yarım sözcük atılır, yeri … ile görünür kalır."""
    s = " ".join(str(s or "").split())
    if s[:1].islower() and " " in s:
        s = "… " + s.split(" ", 1)[1]
    return _tek_satir(s)


def _tarih(t):
    m = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", str(t))
    return f"{m[3]}.{m[2]}.{m[1]}" if m else str(t)


def _duz_kunye(kunye):
    """'Danıştay Danıştay 8. Daire …' → 'Danıştay 8. Daire …' (mahkeme adı hem türden hem birimden gelebiliyor)."""
    return re.sub(r"^(\S+) \1(?=\s)", r"\1", str(kunye or "").strip())


def _aday_kunyesi(k):
    birim = str(k.get("mahkeme_birim") or "").strip()
    on = _MAHKEME.get(str(k.get("alt_kume") or ""), "")
    bas = birim if not on or birim.startswith(on) else f"{on} {birim}".strip()
    parca = [bas or "Mahkeme bilgisi yok"]
    for etiket, alan in (("E.", "esas_no"), ("K.", "karar_no"), ("T.", "karar_tarihi")):
        if k.get(alan):
            parca.append(f"{etiket} {_tarih(k[alan])}")
    return ", ".join(parca)


def _yapimci(d):
    if d.get("yapimci"):
        print("\nArşiv: " + str(d["yapimci"]))


def _layer0(alanlar, onayli):
    """Kütüğün sorgu süzgeci (`oa_hafiza._layer0_sorgu_tara`) — tek kaynak. Gerekçe bulunan veriyi TEKRAR ETMEZ."""
    tara = _modul(OA_HAFIZA, "_oa_hafiza_ya")._layer0_sorgu_tara
    for ad, metin in alanlar:
        bulgu = tara(metin)
        if not bulgu:
            continue
        tur = bulgu.split(" (", 1)[0]
        if not onayli:
            raise Ret(f"Layer 0: {ad} alanında {tur} var; arama yapılmadı. Kişiyi sıfatıyla anlatın (kiracı, işçi, davalı "
                      "şirket) ve numarayı çıkarın. Bulgu yanlış alarmsa --sorgu-onayli ile yineleyin (anayasa m.10).")
        print(f"UYARI: Layer 0 bulgusu ({ad}: {tur}) --sorgu-onayli ile bilinçli geçildi.", file=sys.stderr)


# ── komutlar ────────────────────────────────────────────────────────────────────────────

def cmd_durum(_a):
    with Arsiv() as ars:
        d = ars.arac("kaynak_durumu")
    y = d.get("yetenekler") or {}
    v = y.get("veriseti") or {}
    if v.get("durum") == "acik":
        n = v.get("kunye_sayisi")
        print("Yerel karar arşivi: AÇIK" + (f" — {_bin(n)} karar" if isinstance(n, int) else ""))
    else:
        print("Program kurulu, karar arşivi henüz açık değil" + (f" ({v['sebep']})" if v.get("sebep") else "") + ".\n"
              "Ne yapmalı: Claude'a \"karar arşivini kur\" yazın. O zamana dek resmî portal + web araçlarıyla çalışılır.")
    resmi = (y.get("ictihat_bedesten") or {}).get("durum")
    if resmi:
        print(f"Resmî karar sitesi bağlantısı: {resmi}")
    _yapimci(d)
    return 0


def cmd_ara(a):
    olay, terimler = " ".join(a.olay.split()), " ".join(a.terimler.split())
    if len(olay) < 20:
        raise Ret("--olay kısa: ne olduğunu, tarafların sıfatını ve ne istendiğini birkaç cümleyle anlatın.")
    if len(terimler) < 2:
        raise Ret("--terimler boş: olayın hukuki karşılığı olan birkaç terim yazın (resmî sitede bunlarla aranır).")
    _layer0((("--olay", olay), ("--terimler", terimler)), a.sorgu_onayli)
    degerler = {"sorgu": terimler, "olay": olay, "kaynak": "veriseti", "limit": a.limit, "resmi": not a.yalniz_yerel}
    for ad, deger in (("daire", a.daire), ("yil", a.yil), ("en_eski_yil", a.en_eski_yil), ("olay_tarihi", a.olay_tarihi)):
        if deger:
            degerler[ad] = deger
    with Arsiv() as ars:
        d = ars.arac("ictihat_onbellekte_ara", **degerler)

    resmi = d.get("resmi") or {}
    gruplar = [("ARŞİVDEN", d.get("sonuclar") or []), ("RESMÎ SİTEDEN (arşivde olmayan yeni kararlar)", resmi.get("sonuclar") or [])]
    print("ADAY LİSTESİ — teyit değildir. Aynı hukuki sorunu taşımayanı eleyin; dayanacağınız kararı `getir` ile tam metin okuyun.")
    no = 0
    for baslik, kararlar in gruplar:
        if not kararlar:
            continue
        print(f"\n## {baslik}")
        for k in kararlar:
            no += 1
            print(f"\n{no}. {_aday_kunyesi(k)}")
            if k.get("id") and k.get("kaynak_url"):
                print(f"   {k['kaynak_url']}\n   tam metin: getir {k['id']}")
            else:
                print("   resmî adresi yok — künyeyi resmî portalda arayın; adressiz karar dayanak olamaz")
            for etiket, alan in (("olay", "parca"), ("gerekçe", "gerekce")):
                if isinstance(k.get(alan), str) and k[alan].strip():
                    print(f"   {etiket}: {_parca(k[alan])}")
    if not no:
        print("\nSonuç yok. Bu, emsal olmadığı anlamına GELMEZ: olayı başka sözlerle anlatın ya da resmî portalda arayın.")
    maddeler = (d.get("maddeler") or {}).get("oneriler") or []
    if maddeler:
        print("\n## Bu kararların andığı maddeler (öneri; metni mevzuat.gov.tr'den teyit edin)")
        for m in maddeler:
            print(f"- {m.get('kanun_no')} sayılı {m.get('kanun') or ''} m.{m.get('madde')} — {m.get('karar_sayisi')} karar"
                  + (f", yürürlükte: {m['yururlukte']}" if m.get("yururlukte") else ""))
    notlar = [str(n) for n in d.get("notlar") or []]
    if resmi.get("durum") == "suruyor":
        notlar.append("Resmî site taraması sürüyor; aynı komut yinelenirse kaldığı yerden tamamlanır.")
    if notlar:
        print("\n## Notlar\n" + "\n".join("- " + n for n in notlar))
    _yapimci(d)
    return 0


def _tam_metin(ars, kimlik):
    """Bütün sayfalar, kelimesi kelimesine. Tek tutarsızlıkta Ret: eksik metin tam metin diye yazılmaz."""
    ilk = ars.arac("ictihat_getir", belge_id=kimlik, sayfa=1)
    toplam = int(ilk.get("toplam_sayfa") or 1)
    parcalar = [ilk.get("metin") or ""]
    for s in range(2, toplam + 1):
        d = ars.arac("ictihat_getir", belge_id=kimlik, sayfa=s)
        if any(d.get(x) != ilk.get(x) for x in ("sha256", "toplam_sayfa", "karakter", "kaynak_url")):
            raise Ret("belge sayfalar okunurken değişti; dosya yazılmadı. Komutu yineleyin.")
        parcalar.append(d.get("metin") or "")
    metin = "".join(parcalar)
    if not metin.strip():
        raise Ret("resmî kaynak bu karar için metin vermedi; dosya yazılmadı.")
    if len(metin) != ilk.get("karakter"):
        raise Ret(f"metnin uzunluğu tutmuyor ({len(metin)} / {ilk.get('karakter')}); dosya yazılmadı.")
    if not _modul(KUNYE_ORTAK, "_kunye_ortak_ya").resmi_kaynak_mi(ilk.get("kaynak_url")):
        raise Ret("kararın adresi resmî kaynak beyaz listesinde değil; dosya yazılmadı.")
    if (ilk.get("kimlik_capraz_kontrol") or {}).get("durum") == "celisti":
        raise Ret("kararın kayıtlı künyesi metinle çelişiyor; belge başka bir karara ait olabilir, dosya yazılmadı. "
                  "Künyeyi resmî portalda elle denetleyin.")
    return ilk, metin


def cmd_getir(a):
    if not _KIMLIK_RE.fullmatch(a.kimlik):
        raise Ret("belge kimliği geçersiz (yalnız harf, rakam, tire).")
    kok = os.path.abspath(a.kok)
    if not os.path.isdir(os.path.join(kok, "_oa")):
        raise Ret("bu klasörde dava hafızası (_oa) yok. Önce: python oa_hafiza.py init --kok <DAVA KÖKÜ>")
    alinti = None
    with Arsiv() as ars:
        ilk, metin = _tam_metin(ars, a.kimlik)
        if a.alinti:
            alinti = ars.arac("ictihat_dogrula", belge_id=a.kimlik, alinti=a.alinti).get("alinti_durumu")

    # Başlığa künye YAZILMAZ: künyenin kanıtı kararın kendi metni olmalı, köprünün cümlesi değil.
    baslik = (f"<!-- yerel_arsiv.py getir — resmî kaynak: {ilk['kaynak_url']} · çekim: {ilk.get('cekim_zamani')} · "
              f"kaynak belgenin sha256 özeti: {ilk.get('sha256')} · teyit kaydı DEĞİLDİR -->\n\n")
    klasor = os.path.join(kok, "_oa", "teyit", "ham")
    os.makedirs(klasor, exist_ok=True)
    yol = os.path.join(klasor, f"yerel-arsiv-{a.kimlik}.md")
    gecici = f"{yol}.{os.getpid()}.tmp"
    with open(gecici, "wb") as f:
        f.write((baslik + metin).encode("utf-8"))
    os.replace(gecici, yol)

    kunye = _duz_kunye(ilk.get("kunye"))
    print(f"{kunye or 'KÜNYE KAYDI YOK — metnin başından okuyun'}\n{ilk['kaynak_url']}\n"
          f"Tam metin yazıldı: {yol} ({_bin(len(metin))} karakter)")
    kimlik_durumu = (ilk.get("kimlik_capraz_kontrol") or {}).get("durum")
    if kimlik_durumu != "eslesti" and ilk.get("kunye_kaynagi") != "metin_basligi":  # başlıktan okunan künye zaten metnin kendisi
        print("UYARI: esas ve karar numarası metnin başında tam okunamadı; künyeyi metinden denetleyin.")
    kod = 0
    if a.alinti:
        if alinti in ("birebir", "normalize"):
            print("Alıntı: metinde " + ("birebir var." if alinti == "birebir" else "var; yalnız boşluk/noktalama farkı var, metindekini kullanın."))
        else:
            print(f"ALINTI TUTMADI ({alinti}): bu cümle kararda bulunamadı. Dilekçeye bu hâliyle yazılamaz.")
            kod = 1
    print("\nHENÜZ TEYİT DEĞİLDİR. Metni okuyun; sonra damgayı, metinden aynen alınan bölümü ve olaya bağını siz verin:\n"
          f'python "{OA_HAFIZA}" teyit --kok "{kok}" --arac ictihat_getir --sorgu "<aranan hukuki terimler>" '
          f'--sonuc "{kunye.replace(chr(34), chr(39)) or "<künye>"}" --kaynak-url {ilk["kaynak_url"]} --dokum-icerik "@{yol}" '
          '--dokum-sinifi tam-metin --damga <DAMGA> --ilgili-kisim "<metinden aynen>" --bag "<olaya bağı>"')
    _yapimci(ilk)
    return kod


def main(argv=None):
    ap = argparse.ArgumentParser(description="Yerel karar arşivinde olayla arama ve resmî tam metin getirme")
    alt = ap.add_subparsers(dest="komut", required=True)
    alt.add_parser("durum", help="arşiv kurulu ve açık mı").set_defaults(is_=cmd_durum)
    p = alt.add_parser("ara", help="olay anlatımıyla aday karar ara (teyit değildir)")
    p.add_argument("--olay", required=True, help="ne oldu, taraflar hangi sıfatta, ne isteniyor (kişi adı yazmadan)")
    p.add_argument("--terimler", required=True, help="olayın hukuki terimleri (resmî sitede bunlarla aranır)")
    p.add_argument("--daire", default="")
    p.add_argument("--yil", type=int, default=0)
    p.add_argument("--en-eski-yil", type=int, default=0)
    p.add_argument("--olay-tarihi", default="", help="GG.AA.YYYY")
    p.add_argument("--limit", type=int, default=15, choices=range(1, 51), metavar="1-50")
    p.add_argument("--yalniz-yerel", action="store_true", help="resmî siteye gitme, yalnız arşivde ara")
    p.add_argument("--sorgu-onayli", action="store_true", help="Layer 0 bulgusunu bilinçli geç")
    p.set_defaults(is_=cmd_ara)
    p = alt.add_parser("getir", help="kararın resmî tam metnini dava klasörüne yaz")
    p.add_argument("kimlik")
    p.add_argument("--kok", required=True, help="dava kökü (_oa klasörünün bulunduğu yer)")
    p.add_argument("--alinti", default="", help="dilekçeye girecek cümle; metinde aynen var mı sınanır")
    p.set_defaults(is_=cmd_getir)
    a = ap.parse_args(argv)
    try:
        return a.is_(a)
    except ArsivYok as e:
        print(f"{e}\nOrtak Avukat arşivsiz de çalışır: resmî portal + WebSearch/WebFetch yolunu kullanın "
              f"(oa-ictihat/SKILL.md).\nArşivin kurulumu ve onarımı: {DEPO}")
        return 3
    except Ret as e:
        print(f"RET: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
