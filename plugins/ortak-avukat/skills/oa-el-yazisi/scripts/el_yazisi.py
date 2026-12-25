#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""oa-el-yazisi — el yazısı ve zor taranmış evrakı YALNIZ bu bilgisayarda okur.

NEDEN VAR: Tesseract basılı yazı içindir; el yazılı tutanak, tebliğ şerhi, senet ya da notta boş veya çöp döner.
Bu betik sayfayı yerel bir görme-dil modeline okutur. Böyle bir model okuyamadığı yeri akıcı biçimde UYDURABİLİR;
bu yüzden her sayfa iki ayrı görüntü boyutunda İKİ KEZ okunur. İki okumanın ayrıldığı yer `[?bu veya şu?]` diye
görünür, büyük ölçüde ayrılan sayfa okunmuş sayılmaz ve çıktı her zaman TASLAK damgası taşır.

  python el_yazisi.py durum                        kurulu mu, hangi motor
  python el_yazisi.py kur [--motor vulkan|islemci]  eksik dosyanın indirme komutunu yazar, ineni doğrular ve açar
  python el_yazisi.py oku <dosya|klasör>... [--hedef K] [--sayfa 1,3-5] [--motor …]

Gizlilik: bu betik ağ kitaplığı taşımaz ve hiçbir şey indirmez (anayasa m.0; nöbetçisi `aile_dogrula.py`). Okuma,
motorun ağ kapalı kipinde ayrı bir süreçte olur; sunucu açılmaz. Asıl evrak salt okunurdur, sayfa görüntüsü geçici
klasörde yaratılıp iş bitince silinir.

Üçüncü taraf: model MoganOCR-TR-1.5 (moganai, Apache-2.0), motor llama.cpp (ggml-org, MIT). İkisi de bu pakette
taşınmaz; kendi yayın adreslerinden sabit sürümle indirilir ve SHA-256 ile doğrulanır.
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys

for _akis in (_sys.stdout, _sys.stderr):
    try:
        _akis.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

import argparse
import difflib
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

SURUM = "1.0"
UZUN_KENAR = 2000        # piksel; model sayfayı zaten sınırlı sayıda görüntü parçasına böler
RENDER_DPI = 200
OKUMALAR = (1.0, 0.6)    # iki okumanın ölçeği: aynı sayfa iki ayrı ayrıntıda görülür (sabit tavan küçük sayfada fark yaratmaz)
PARCA = 32 * 32          # modelin bir görüntü parçası, piksel
TUTMAZ = 0.5             # iki okuma kelimelerin bundan fazlasında ayrılıyorsa sayfa okunmuş sayılmaz
AZAMI_JETON = 3500
METIN_ASGARI = 150       # boşluksuz karakter; altı "imza/kapak" sayfası olabilir, modele gider
SAYFA_SURESI = 900
ISTEM = "Sayfayı markdown olarak yaz."
GORUNTU = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".bmp", ".webp"}
UZANTI = GORUNTU | {".pdf"}

_HF = "https://huggingface.co/moganai/MoganOCR-TR-1.5-GGUF/resolve/a64be7e9f142886bde69e1ef1740fe59157ea5c8/"
_LC = "https://github.com/ggml-org/llama.cpp/releases/download/b13707/"
MODEL, GOZ = "MoganOCR-TR-1.5-Q8_0.gguf", "mmproj-MoganOCR-TR-1.5-F16.gguf"
MOTORLAR = {
    "vulkan": {"ad": "llama-b13707-bin-win-vulkan-x64.zip", "adres": _LC + "llama-b13707-bin-win-vulkan-x64.zip",
               "sha256": "4c453c5b1682e6489525402031d12bee85c22684d112356cc82e3f2170ed7cdb", "boyut": 31_191_983},
    "islemci": {"ad": "llama-b13707-bin-win-cpu-x64.zip", "adres": _LC + "llama-b13707-bin-win-cpu-x64.zip",
                "sha256": "43df854f2eff4a4e9ab902e8dd3a1c99876b62c6ac0b9e0337f3323d512816a8", "boyut": 27_791_408},
}


class ElYazisiHatasi(RuntimeError):
    pass


def model_dosyalari():
    return [{"ad": MODEL, "adres": _HF + MODEL, "boyut": 2_552_356_704,
             "sha256": "77c6585d11a5b650c330617dc7cd9f49813f871af80f2e12d887743091de9576"},
            {"ad": GOZ, "adres": _HF + GOZ, "boyut": 668_226_592,
             "sha256": "3c3bd99bb60b8df35cf5c6e8cc94880fa590c8299659df3ddf825e9ac628deaf"}]


def dizin():
    return Path(os.environ.get("OA_EL_YAZISI_DIZIN") or Path.home() / ".ortak-avukat" / "el-yazisi")


# ── kurulum ───────────────────────────────────────────────────────────────────────────────

def _ozet(yol):
    h = hashlib.sha256()
    with open(yol, "rb") as f:
        while b := f.read(8 << 20):
            h.update(b)
    return h.hexdigest()


def denetle(d, klasor):
    """'yok' | 'yarim' | 'bozuk' | 'tamam'. Özeti tutmayan dosya silinmez ama kullanılmaz da."""
    p = Path(klasor) / d["ad"]
    if not p.is_file():
        return "yok"
    if p.stat().st_size != d["boyut"]:
        return "yarim"
    return "tamam" if _ozet(p) == d["sha256"] else "bozuk"


def arsiv_ac(zip_yolu, hedef):
    hedef = Path(hedef).resolve()
    with zipfile.ZipFile(zip_yolu) as z:
        for ad in z.namelist():
            if not (hedef / ad).resolve().is_relative_to(hedef):
                raise ElYazisiHatasi("paket kendi klasörünün dışına yazmak istedi; açılmadı")
        z.extractall(hedef)


def motor_yolu(motor):
    ozel = (os.environ.get("OA_EL_YAZISI_MOTOR") or "").strip()
    if ozel:
        return Path(ozel)
    return next(iter(sorted((dizin() / "motor" / motor).rglob("llama-mtmd-cli.exe"))), None)


def model_tam():
    """Özet `kur` sırasında bir kez doğrulanır ve kaydedilir; her okumada 3 GB yeniden özetlenmez, boyuta bakılır."""
    try:
        kayit = json.loads((dizin() / "kurulum.json").read_text(encoding="utf-8"))
        return all(kayit.get(d["ad"]) == d["sha256"] and (dizin() / "model" / d["ad"]).stat().st_size == d["boyut"]
                   for d in model_dosyalari())
    except (OSError, ValueError):
        return False


def kurulu_motorlar():
    return [m for m in MOTORLAR if motor_yolu(m)] if model_tam() else []


def kur(motor):
    """Betik indirmez: eksik dosyanın komutunu yazar. Dosyalar indikten sonra aynı komut doğrular ve motoru açar."""
    ozel = (os.environ.get("OA_EL_YAZISI_MOTOR") or "").strip()
    dosyalar = [(d, dizin() / "model") for d in model_dosyalari()] + ([] if ozel else [(MOTORLAR[motor], dizin() / "paket")])
    eksik = []
    for d, klasor in dosyalar:
        hal = denetle(d, klasor)
        print(f"{d['ad']} ({d['boyut'] / 1e9:.2f} GB): {hal}", flush=True)
        if hal == "bozuk":
            raise ElYazisiHatasi(f"{klasor / d['ad']}: özet (SHA-256) tutmuyor; dosya kullanılmadı. Silip yeniden indirin")
        if hal != "tamam":
            eksik.append((d, klasor))
    if eksik:
        print(f"\nToplam {sum(d['boyut'] for d, _ in eksik) / 1e9:.1f} GB inecek. Sırayla çalıştırın (yarım kalırsa aynı komut kaldığı yerden sürer):")
        for d, klasor in eksik:
            print(f"  {'curl.exe' if os.name == 'nt' else 'curl'} -L --fail --create-dirs -C - -o \"{klasor / d['ad']}\" \"{d['adres']}\"")
        print("Bitince bu komutu yeniden çalıştırın: python el_yazisi.py kur" + (f" --motor {motor}" if motor != "vulkan" else ""))
        return 3
    if not motor_yolu(motor):
        arsiv_ac(dizin() / "paket" / MOTORLAR[motor]["ad"], dizin() / "motor" / motor)
    _yaz(dizin() / "kurulum.json", json.dumps({d["ad"]: d["sha256"] for d in model_dosyalari()}, indent=1) + "\n")
    print("TAMAM. Denemek için: python el_yazisi.py oku <evrak>")
    return 0


# ── motor: sayfa başına ayrı süreç, ağ kapalı ─────────────────────────────────────────────

def motor_sec(istenen=None):
    var = kurulu_motorlar()
    if not var:
        raise ElYazisiHatasi("el yazısı modeli kurulu değil. Kurmak için: python el_yazisi.py kur")
    if istenen and istenen not in var:
        raise ElYazisiHatasi(f"'{istenen}' motoru kurulu değil. Kurulu: {', '.join(var)}")
    return istenen or var[0]


def okuma_ayrintilari(png):
    """Sayfanın boyuna göre iki okumanın görüntü parçası sayısı."""
    from PIL import Image

    with Image.open(io.BytesIO(png)) as g:
        tam = min(2048, max(1024, round(g.width * g.height / PARCA)))
    return [round(tam * o) for o in OKUMALAR]


def motor_komutu(motor, png, gorsel_jeton=1024, program=None):
    """Görüntü bölümü hep işlemcide çalışır: Intel grafik biriminde 87 saniyede bitmedi, işlemcide 17-24 saniye sürdü
    (2026-12-25). `-lv 4` olmadan motor üretilen parça sayısını yazmaz; yarım kalan sayfa ondan anlaşılır."""
    m = dizin() / "model"
    return [str(program or motor_yolu(motor)), "-m", str(m / MODEL), "--mmproj", str(m / GOZ), "--image", str(png), "-p", ISTEM,
            "--jinja", "--offline", "--perf", "-lv", "4", "--no-warmup", "--no-mmproj-offload",
            "-t", str(max(2, (os.cpu_count() or 4) - 4)), "--temp", "0", "-n", str(AZAMI_JETON), "-c", "8192",
            "--image-min-tokens", str(gorsel_jeton), "--image-max-tokens", str(gorsel_jeton), "-ngl", "0" if motor == "islemci" else "99"]


def bir_okuma(motor, png, gorsel_jeton):
    """(metin, kusur). kusur: None | 'motor-hatasi' | 'bos' | 'tekrar-dongusu' | 'yarida-kesildi'."""
    try:
        r = subprocess.run(motor_komutu(motor, png, gorsel_jeton=gorsel_jeton), capture_output=True, timeout=SAYFA_SURESI,
                           stdin=subprocess.DEVNULL, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    except (OSError, subprocess.TimeoutExpired):
        return "", "motor-hatasi"
    if r.returncode:
        return "", "motor-hatasi"
    metin = r.stdout.decode("utf-8", "replace").replace("\r\n", "\n").strip()
    uretilen = [int(x) for x in re.findall(rb"\beval time\s*=[^/\n]*/\s*(\d+)\s*(?:runs|tokens)", r.stderr)]
    if not uretilen:   # sayaç yoksa sayfanın yarım kalıp kalmadığı bilinemez: okundu denmez
        return metin, "motor-hatasi"
    if not _kelimeler(metin):
        return metin, "bos"
    if tekrar_dongusu(metin):
        return metin, "tekrar-dongusu"
    return metin, "yarida-kesildi" if uretilen and uretilen[-1] >= AZAMI_JETON - 1 else None


def oku_sayfa(motor, png):
    """Sayfa iki kez okunur → {'durum', 'metin', 'supheli_kelime', 'kelime'}. 'okundu' dışındaki durum güvenilmez demektir."""
    with tempfile.TemporaryDirectory(prefix="oa_ey_") as t:
        g = Path(t) / "sayfa.png"
        g.write_bytes(png)
        ayrinti = okuma_ayrintilari(png)
        ilk, kusur = bir_okuma(motor, g, gorsel_jeton=ayrinti[0])
        if kusur:
            return {"durum": kusur, "metin": ilk, "supheli_kelime": 0, "kelime": len(_kelimeler(ilk))}
        iki, kusur2 = bir_okuma(motor, g, gorsel_jeton=ayrinti[1])
    if kusur2:   # ikinci okuma güvenilmezse karşılaştırma yapılamaz: tek okumaya "okundu" denmez
        return {"durum": "okumalar-tutmuyor", "metin": ilk, "supheli_kelime": 0, "kelime": len(_kelimeler(ilk))}
    metin, sup, top = karsilastir(ilk, iki)
    durum = "okumalar-tutmuyor" if sup > TUTMAZ * max(top, len(_kelimeler(iki))) else "okundu"
    return {"durum": durum, "metin": metin, "supheli_kelime": sup, "kelime": top}


# ── sayfa → görüntü ───────────────────────────────────────────────────────────────────────

def _png(g):
    from PIL import Image, ImageOps

    g = ImageOps.exif_transpose(g).convert("L")
    if max(g.size) > UZUN_KENAR:
        k = UZUN_KENAR / max(g.size)
        g = g.resize((max(1, round(g.width * k)), max(1, round(g.height * k))), Image.LANCZOS)
    b = io.BytesIO()
    g.save(b, "PNG")
    return b.getvalue()


def _metin_sayfasi(p):
    """Sayfanın kendi metni var ve altında tam sayfa görüntü yok: `oa-ingest` bunu kayıpsız okur, modele gerek yok."""
    if len("".join(p.get_text().split())) < METIN_ASGARI:
        return False
    alan = sum(abs((r := i["bbox"])[2] - r[0]) * abs(r[3] - r[1]) for i in p.get_image_info())
    return alan < 0.3 * abs(p.rect.width * p.rect.height)


def sayfalar(yol, secim=None):
    """(sayfa no, PNG baytları). Kendi metnini taşıyan PDF sayfasında PNG yerine None döner; sayfa numarasıyla
    istenirse o da çizilir. Evrak yalnız okunur; hiçbir yere yazılmaz."""
    from PIL import Image

    yol = Path(yol)
    ham = yol.read_bytes()
    if ham[:5] == b"%PDF-":
        import pymupdf

        with pymupdf.open(stream=ham, filetype="pdf") as d:
            for i, p in enumerate(d, 1):
                if not secim and _metin_sayfasi(p):
                    yield i, None
                elif not secim or i in secim:
                    dpi = min(RENDER_DPI, max(36, int(UZUN_KENAR * 72 / max(p.rect.width, p.rect.height, 1))))
                    yield i, p.get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY).tobytes("png")
        return
    with Image.open(io.BytesIO(ham)) as g:
        for i in range(1, getattr(g, "n_frames", 1) + 1):
            if not secim or i in secim:
                g.seek(i - 1)
                yield i, _png(g.copy())


# ── iki okuma → işaretli metin ────────────────────────────────────────────────────────────

_ETIKET = re.compile(r"<[^<>]*>|[^\s<]+|<")
_KELIME = re.compile(r"\w[\w./:'’-]*\w|\w")


def _kelimeler(metin):
    """[(baş, son, karşılaştırma biçimi)] — HTML etiketi, markdown işareti ve noktalama kelime sayılmaz."""
    out = []
    for m in _ETIKET.finditer(metin):
        if not (m[0].startswith("<") and m[0].endswith(">")):
            out += [(k.start(), k.end(), k[0].replace("I", "ı").replace("İ", "i").lower().strip("_"))
                    for k in _KELIME.finditer(metin, m.start(), m.end()) if k[0].strip("_")]
    return out


def karsilastir(ilk, iki):
    """(işaretli metin, şüpheli yer, kelime). Metin ilk okumadır; ikincisinin ayrıldığı yer `[?ilk veya iki?]` olur."""
    a, b = _kelimeler(ilk), _kelimeler(iki)
    parca, son, supheli = [], 0, 0
    for tur, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [x[2] for x in a], [x[2] for x in b], autojunk=False).get_opcodes():
        if tur == "equal":
            continue
        for k in range(i1, i2):
            karsi = b[j1 + k - i1] if j1 + k - i1 < j2 else None
            parca += [ilk[son:a[k][0]], f"[?{ilk[a[k][0]:a[k][1]]} veya {iki[karsi[0]:karsi[1]] if karsi else '(yok)'}?]"]
            son = a[k][1]
            supheli += 1
        fazla = b[j1 + i2 - i1:j2]
        if fazla:
            yer = a[i2 - 1][1] if i2 else 0
            ek = f"[?(yok) veya {' '.join(iki[x[0]:x[1]] for x in fazla)}?]"
            parca += [ilk[son:yer], f" {ek}" if i2 else f"{ek} "]
            son = yer
            supheli += len(fazla)
    return "".join(parca) + ilk[son:], supheli, len(a)


def tekrar_dongusu(metin):
    """Model aynı parçayı durmadan yineliyor mu? Kısa bir birim art arda en az 8 kez ve en az 100 karakter."""
    return bool(re.search(r"(.{4,120}?)\1{7,}", " ".join(metin.split()))) and \
        max(len(m[0]) for m in re.finditer(r"(.{4,120}?)\1{7,}", " ".join(metin.split()))) >= 100


# ── evrak ─────────────────────────────────────────────────────────────────────────────────

TAMAM = ("okundu", "metin-katmani")
_NEDEN = {"tekrar-dongusu": "model aynı parçayı yineledi", "yarida-kesildi": "sayfa sonuna gelinemedi", "bos": "yazı bulunamadı",
          "motor-hatasi": "model çalışmadı ya da süre doldu", "okumalar-tutmuyor": "iki okuma birbirini tutmadı"}
_UYARI = ("> ⚠ **TASLAK — EL YAZISI OKUMASI.** Yerel model okudu; teyitli metin DEĞİLDİR. `[?bu veya şu?]` iki okumanın ayrıldığı yerdir. "
          "İşaretsiz kelime de yanlış olabilir. Ad, tarih, tutar, süre ve olumsuzluk ekleri asıl görüntüden doğrulanmadan "
          "dilekçeye, süre hesabına ya da künyeye alınmaz.\n")


def varsayilan_hedef(girdi):
    """Dava kökü (`_oa/` olan en yakın üst klasör) varsa üretim oraya; yoksa evrakın yanında ayrı klasör."""
    k = Path(girdi).resolve()
    k = k if k.is_dir() else k.parent
    for u in (k, *k.parents):
        if (u / "_oa").is_dir():
            return u / "_oa" / "metin" / "el-yazisi"
    return k / "el-yazisi-okuma"


def evrak_listesi(girdiler, hedef):
    out = []
    for g in map(Path, girdiler):
        if g.is_dir():         # üretim dizini `_oa/` kaynak evrak değildir; içi ancak açıkça verilirse okunur
            out += [p for p in sorted(g.rglob("*")) if p.suffix.lower() in UZANTI and p.is_file()
                    and "_oa" not in p.relative_to(g).parts and Path(hedef).resolve() not in p.resolve().parents]
        elif g.is_file() and g.suffix.lower() in UZANTI:
            out.append(g)
        else:
            raise ElYazisiHatasi(f"okunamaz: {g} (PDF ya da görüntü olmalı)")
    return out


def _yaz(yol, metin):
    gecici = yol.with_name(yol.name + ".yarim")
    gecici.write_text(metin, encoding="utf-8", newline="\n")
    os.replace(gecici, yol)


def oku(evraklar, hedef, motor, secim=None, bildir=lambda s: None):
    """Evrak başına `<ad>.el-yazisi.md`, toplu `00-el-yazisi.json`. Özeti ve ayarı değişmeyen evrak yeniden okunmaz."""
    hedef = Path(hedef)
    hedef.mkdir(parents=True, exist_ok=True)
    kunye_yolu = hedef / "00-el-yazisi.json"
    try:
        eski = {(e["kaynak"], e["kaynak_sha256"], json.dumps(e["secim"])): e for e in json.loads(kunye_yolu.read_text(encoding="utf-8"))["evrak"]}
    except (OSError, ValueError, KeyError):
        eski = {}
    kayit = {e["kaynak"]: e for e in eski.values()}
    ozet = {"evrak": 0, "sayfa": 0, "okundu": 0, "okunamadi": 0, "metin_sayfasi": 0, "atlandi": 0}
    adlar = {e["cikti"] for e in kayit.values()}
    for yol in map(Path, evraklar):
        ham_ozet, kaynak, sec = _ozet(yol), str(yol.resolve()), sorted(secim) if secim else None
        e = eski.get((kaynak, ham_ozet, json.dumps(sec)))
        if e and (hedef / e["cikti"]).is_file() and all(s["durum"] in TAMAM for s in e["sayfalar"]):
            ozet["atlandi"] += 1
            continue
        ad = kayit[kaynak]["cikti"] if kaynak in kayit else yol.name + ".el-yazisi.md"
        if kaynak not in kayit and ad in adlar:   # aynı adlı iki evrak birbirinin üstüne yazmasın
            ad = f"{yol.name}.{ham_ozet[:8]}.el-yazisi.md"
        adlar.add(ad)
        govde, satir = [], []
        for no, png in sayfalar(yol, secim):
            if png is None:
                govde.append(f"<!-- --- sayfa {no} --- -->\n\n> Sayfanın kendi metni var; `oa-ingest` çıktısından okunur. "
                             f"Kenarında el yazısı şerh varsa: `--sayfa {no}`.\n")
                satir.append({"no": no, "durum": "metin-katmani", "kelime": 0, "supheli_kelime": 0, "sure_sn": 0.0})
                ozet["metin_sayfasi"] += 1
                continue
            t = time.monotonic()
            s = oku_sayfa(motor, png)
            govde.append(f"<!-- --- sayfa {no} --- -->\n\n" + (s["metin"] if s["durum"] == "okundu" else
                         f"> 🔴 **GÖRSEL İNCELEME GEREK** — {_NEDEN[s['durum']]}. Aşağıdaki parça güvenilmez.\n\n{s['metin']}").strip() + "\n")
            satir.append({"no": no, "durum": s["durum"], "kelime": s["kelime"], "supheli_kelime": s["supheli_kelime"],
                          "sure_sn": round(time.monotonic() - t, 1)})
            ozet["sayfa"] += 1
            ozet["okundu" if s["durum"] == "okundu" else "okunamadi"] += 1
            bildir(f"  sayfa {no}: {s['durum']}, {s['kelime']} kelime, {s['supheli_kelime']} şüpheli, {satir[-1]['sure_sn']} sn")
        _yaz(hedef / ad, f"# {yol.name}\n\n{_UYARI}\nKaynak: `{yol.name}` · SHA-256 `{ham_ozet}` · yöntem: yerel el yazısı modeli\n\n" + "\n".join(govde))
        kayit[kaynak] = {"kaynak": kaynak, "kaynak_sha256": ham_ozet, "secim": sec, "cikti": ad, "yontem": "el-yazisi-yerel", "teyit_gerek": True,
                         "sayfalar": satir}
        ozet["evrak"] += 1
        _yaz(kunye_yolu, json.dumps({"surum": SURUM, "model": MODEL, "okumalar": list(OKUMALAR), "evrak": list(kayit.values())}, ensure_ascii=False, indent=1) + "\n")
    return ozet


def _secim(s):
    out = set()
    for p in filter(None, (s or "").replace(" ", "").split(",")):
        a, _, b = p.partition("-")
        out |= set(range(int(a), int(b or a) + 1))
    return out or None


def main(argv=None):
    a = argparse.ArgumentParser(description="El yazısı ve zor taranmış evrakı yerelde okur.")
    k = a.add_subparsers(dest="komut", required=True)
    k.add_parser("durum")
    x = k.add_parser("kur")
    x.add_argument("--motor", choices=sorted(MOTORLAR), default="vulkan")
    x = k.add_parser("oku")
    x.add_argument("evrak", nargs="+")
    x.add_argument("--hedef")
    x.add_argument("--sayfa")
    x.add_argument("--motor", choices=sorted(MOTORLAR))
    s = a.parse_args(argv)
    try:
        if s.komut == "durum":
            m = kurulu_motorlar()
            print(f"klasör: {dizin()}\nkurulu motor: {', '.join(m) if m else 'yok — kurmak için: python el_yazisi.py kur'}")
            return 0 if m else 3
        if s.komut == "kur":
            return kur(s.motor)
        motor = motor_sec(s.motor)
        hedef = Path(s.hedef) if s.hedef else varsayilan_hedef(s.evrak[0])
        liste = evrak_listesi(s.evrak, hedef)
        for i, y in enumerate(liste, 1):
            print(f"[{i}/{len(liste)}] {y.name}", flush=True)
            if oku([y], hedef, motor, _secim(s.sayfa), lambda t: print(t, flush=True))["atlandi"]:
                print("  değişmemiş, önceki okuma geçerli", flush=True)
        kaynaklar = {str(y.resolve()) for y in liste}
        kunye = json.loads((hedef / "00-el-yazisi.json").read_text(encoding="utf-8"))["evrak"] if liste else []
        sf = [x for e in kunye if e["kaynak"] in kaynaklar for x in e["sayfalar"]]
        print(f"BİTTİ: {len(liste)} evrak, {len(sf)} sayfa · {sum(x['durum'] == 'okundu' for x in sf)} okundu, "
              f"{sum(x['durum'] == 'metin-katmani' for x in sf)} zaten metin, {sum(x['durum'] not in TAMAM for x in sf)} okunamadı, "
              f"{sum(x['supheli_kelime'] for x in sf)} şüpheli yer · çıktı: {hedef}\n"
              "⚠ Çıktı TASLAKTIR; ad, tarih, tutar, süre ve olumsuzluk asıl görüntüden doğrulanır.")
        return 0 if all(x["durum"] in TAMAM for x in sf) else 4
    except ElYazisiHatasi as e:
        print(f"HATA: {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
