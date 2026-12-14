#!/usr/bin/env python3
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
oa-kiyas — kiyas_denetim.py
Hukuki silojizmin (açık kıyas) DETERMİNİSTİK yapı denetimi.

Felsefe: script normun YORUMUNA karar vermez ("unsur oluşmuştur" demez). Yalnızca
yapısal eksikliği yakalar: üç bileşen dolu mu, normun her unsuru bir vakıaya eşlenmiş
mi, küçük önerme delile bağlı mı, büyük önerme içtihatla somutlaştırılmış mı.
Unsurun hukuken gerçekten oluşup oluşmadığı avukatın muhakemesidir.

Girdi:  kiyas.json  (şema references/kiyas-rehberi.md)
Kullanım: python kiyas_denetim.py kiyas.json

YARIŞAN NORMLAR (v0.5.16 — P1-4/A-15): büyük önerme tekil sözlük
(`buyuk_onerme`, eski şema — aynen çalışır) VEYA liste (`buyuk_onermeler`)
olabilir. Listede ≥2 aday varsa rapor §2.a'da karşılaştırma tablosu
(zamanaşımı / kusur şartı / ispat kolaylığı / faiz — TBK m.60 "en iyi giderim"
ölçütü, Mevzuat MCP teyit 2026-09-06) basılır ve seçilen önermede
`secim_gerekcesi` aranır; boşsa «yarışan norm seçimi gerekçesiz» kritik
boşluğu. `secili: true` işaretli (yoksa ilk) önerme subsumtion denetimine
esas alınır. JSON'da `buyuk_onerme.yarisan_normlar` listesi (tekil şemada
boş) — ÜST-DÜZEY anahtar kümesi DEĞİŞMEZ (K1 ileri koruması, v0.5.14).

BİRDEN ÇOK BAĞIMSIZ KIYAS — SAYI SINIRI YOK (2026-12-14, avukat talimatı):
eskiden bir dosya TEK kıyas taşıyabiliyordu; ikinci bağımsız iddia ya da
savunmanın denetlenebileceği bir biçim yoktu (yarışan normlar listesi aynı
talebin alternatif dayanaklarıdır — yalnız SEÇİLEN önerme subsumtion'a girer;
bağımsız iddia/savunma oraya yazılamaz). Artık `kiyaslar: [ {id|baslik,
buyuk_onerme|buyuk_onermeler, kucuk_onerme, sonuc}, … ]` listesindeki HER
kıyas ayrı ve TAM denetlenir (aşağıdaki beş bölümün tamamı, kıyas başına).
Sayı sınırı yoktur. JSON'da üst-düzey alanlar tüm kıyasların TOPLAMIDIR
(tüketiciler aynen okur; `unsur_vakia_eslesme` ve `yarisan_normlar` kayıtları
`kiyas` etiketini taşır) ve kıyas başına sonuç `kiyaslar` listesindedir.
Tekil şemada rapor ve JSON eskisiyle BİREBİR aynıdır (`kiyaslar` anahtarı
yalnız çoklu şemada yazılır). Kilit: tests/test_sayi_ve_kapsam_siniri_yok.py.

ÇIKIŞ KODU KARARI (2026-08-12, Av. Bayram Can Çapar — semantica-uyarlama karar
sorusu #1): kritik boşlukta dahi exit 0 BİLİNÇLİ TASARIMDIR ve öyle kalır.
Gerekçe: kıyas boşluğu bazen stratejik tercihtir (terditli/alternatif savunma
meşru avukat taktiğidir); bu script İÇERİK muhakemesi denetler, kütük disiplini
değil — kapılar yalnız kütük/olgu disiplinini bloklar (yanlış-BLOK yasağı,
v0.5.5 "yanlış katmanı sertleştirdik" dersi). Görünürlük DURUM.md advisory
hattıyla sağlanır; bu kararı değiştirmek yeni bir Can kararı gerektirir.
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import hashlib
import json
import os
import sys
import time


# ── v0.5.18 (B-1(a)/S1 · B-4/S3) — KAYNAK BEYANI ve ATOMİK JSON YAZIMI ───────
# NEDEN VAR: denetim JSON'u hangi girdiden üretildiğini BEYAN ETMİYORDU —
# künye/vakıa değişince eski kıyas denetimi yerinde duruyor, DURUM.md ve
# teslim yeşil kalıyordu (Fable tutarlılık raporu 2026-10-07, B-1 "zincirleme
# tepki yok"); ayrıca `open(yol, "w")` yarıda kesilirse hedefte yarım JSON
# kalıyordu (B-4 — K2 okunamayan dosyayı sessizce atlıyordu). Sözleşme ve
# gerekçenin tamamı oa-vakia/scripts/vakia_matris.py'de aynı başlık altında;
# dört motor aynı iki yardımcıyı (ad + imza) bilinçli olarak taşır — paket
# yok, ortak modül yok (tests/README.md §1). `yol` `_oa`ya göre POSIX göreli,
# `sha8` = sha256[:8] (tazelik_denetim.sha8 ile aynı); `_oa` dışı girdi →
# [] + not ("denetim dışı", temiz DEĞİL). Üst-düzey anahtar kümesine
# `kaynaklar` + `kaynaklar_notu` eklendi — K1 ileri koruması kilitleri
# (test_v0514_muhakeme, test_kiyas_denetim) gerekçesiyle genişletildi;
# tüketici `_denetim_jsonlari` yalnız `arac` damgasına bakar, küme okumaz.
OA_DISI_NOTU = "_oa dışı girdi — tazelik denetimi dışı"
KUNYE_GORELI = ("metin", "00-kunye.json")


def _oa_dizini_bul(yol):
    """Dosyayı içeren EN YAKIN `_oa` dizini (mutlak); yoksa None."""
    dizin = os.path.dirname(os.path.abspath(yol))
    while True:
        if os.path.basename(dizin) == "_oa":
            return dizin
        ust = os.path.dirname(dizin)
        if ust == dizin:
            return None
        dizin = ust


def kaynak_beyani(girdi_yolu):
    """S1 → (kaynaklar, kaynaklar_notu). ASLA fırlatmaz: okunamayan kaynak
    beyandan düşer ama NOTA yazılır (sessiz atlama yasağı)."""
    try:
        oa = _oa_dizini_bul(girdi_yolu)
    except Exception:                          # noqa: BLE001 — beyan motoru düşürmez
        oa = None
    if oa is None:
        return [], OA_DISI_NOTU
    kayitlar, notlar = [], []

    def _ekle(rol, dosya):
        try:
            with open(dosya, "rb") as f:
                bayt = f.read()
            goreli = os.path.relpath(os.path.abspath(dosya), oa).replace(os.sep, "/")
        except Exception as e:                 # noqa: BLE001
            notlar.append(f"{rol} kaynak beyanına alınamadı ({type(e).__name__})")
            return
        kayitlar.append({"rol": rol, "yol": goreli,
                         "sha8": hashlib.sha256(bayt).hexdigest()[:8]})

    _ekle("girdi", girdi_yolu)
    kunye = os.path.join(oa, *KUNYE_GORELI)
    if os.path.isfile(kunye):
        _ekle("kunye", kunye)
    kayitlar.sort(key=lambda k: (k["rol"], k["yol"]))
    return kayitlar, (" · ".join(notlar) if notlar else None)


def _atomik_json_yaz(yol, nesne):
    """S3: aynı dizinde geçici dosyaya yaz, `os.replace` ile hedefe taşı.
    Biçim dört motorda aynı (ensure_ascii=False, indent=2, sort_keys=True).
    K-4 (Windows): hedef başka süreçte açıkken (okuyucu, Defender taraması)
    `os.replace` PermissionError verir — 3 kısa yeniden deneme (3 × 80 ms =
    240 ms < 300 ms), sonra istisna AYNEN fırlar (fail-closed: eski dosya
    durur, geçici silinmeye çalışılır — o da kilitliyse `.oa-tmp` kalabilir;
    ad `.json` ile bitmediği için `*.json` tüketicileri onu görmez)."""
    gecici = f"{yol}.{os.getpid()}.oa-tmp"
    try:
        with open(gecici, "w", encoding="utf-8") as f:
            json.dump(nesne, f, ensure_ascii=False, indent=2, sort_keys=True)
        for deneme in range(4):
            try:
                os.replace(gecici, yol)
                break
            except PermissionError:
                if deneme == 3:
                    raise
                time.sleep(0.08)
    except BaseException:
        try:
            os.unlink(gecici)
        except OSError:
            pass
        raise


# ── v0.5.14 (T7/T8) — İSPAT YÜKÜ KAPALI ENUM'LARI ──────────────────────────
# Boşluk her zaman BİZİM eksiğimiz değildir: ispat yükü, kanunda özel bir
# düzenleme bulunmadıkça, iddia edilen vakıaya bağlanan hukuki sonuçtan kendi
# lehine hak çıkaran tarafa aittir (HMK m.190/1; aynı yönde TMK m.6 —
# Mevzuat MCP'den teyitli, 2026-08-31). Bu yüzden karşılanmamış her unsur
# otomatik olarak bizim subsumtion boşluğumuz sayılamaz. AMA carve-out
# fail-CLOSED'dır: script hukuki NİTELENDİRME yapmaz, yalnız ÜÇ ŞARTIN
# birlikte yazılı olup olmadığına bakar (aşağıda, denetle() 3. bölüm).
YUK_ENUM = {"bizde", "karsi_taraf", "resen", "bilinmiyor"}
DURUM_ENUM = {"karsilanan_delilli", "karsilanan_delilsiz", "karsilanmamis",
              "ispat_yuku_karsida"}


def _unsur_alan(u, ad, varsayilan=None):
    """Unsur kaydından opsiyonel alan okur. Unsur düz string olabilir
    (karakterizasyon: `unsurlar: ["fiil", "zarar"]` desteklenir) — o hâlde
    varsayılan döner. `vars` builtin'i GÖLGELENMEZ."""
    return u.get(ad, varsayilan) if isinstance(u, dict) else varsayilan


def _kimlik(x):
    """Eşleştirmede kullanılacak hashable kimlik. Bozuk girdide (unsur id'si
    sözlük/liste olarak yazılmışsa) `in` operatörü TypeError ile çökerdi."""
    try:
        hash(x)
        return x
    except TypeError:
        return str(x)


def yukle(yol):
    """v0.5.14 (B-23): girdiyi MODEL üretir; okuma/ayrıştırma/kök-tipi
    hatasında ham traceback yerine temiz mesaj + exit 1 (aile standardı —
    traceback 'araç bozuldu' izlenimi verip asıl mesajı kaybediyordu)."""
    try:
        with open(yol, "r", encoding="utf-8") as f:
            veri = json.load(f)
    except FileNotFoundError:
        print(f"❌ JSON okunamadı: dosya yok — {yol}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ JSON okunamadı: {e}")
        sys.exit(1)
    if not isinstance(veri, dict):
        print(f"❌ JSON kökü sözlük değil ({type(veri).__name__}) — kiyas_denetim "
              '{"buyuk_onerme": {...}, "kucuk_onerme": {...}, "sonuc": "..."} '
              "biçiminde bir nesne bekler (şema: references/kiyas-rehberi.md).")
        sys.exit(1)
    return veri


def _sozluk(x):
    return x if isinstance(x, dict) else {}


def _liste(x):
    return x if isinstance(x, list) else []


# ── v0.5.16 (P1-4/A-15) — YARIŞAN NORMLAR ───────────────────────────────────
# Aynı vakıa birden çok norma bağlanabilir (sözleşme ↔ haksız fiil talep
# yarışması; özel ↔ genel kanun). TBK m.60 (Mevzuat MCP teyit 2026-09-06):
# "Bir kişinin sorumluluğu, birden çok sebebe dayandırılabiliyorsa hâkim,
# zarar gören aksini istemiş olmadıkça veya kanunda aksi öngörülmedikçe,
# zarar görene en iyi giderim imkânı sağlayan sorumluluk sebebine göre karar
# verir." — "en iyi giderim" seçimi zamanaşımı uzunluğu, kusur şartı, ispat
# kolaylığı ve faiz başlangıcı üzerinden yapılır. Model seçer ve GEREKÇELER;
# script yalnız (a) adayları tablo hâlinde yan yana koyar, (b) seçilen
# önermede `secim_gerekcesi` yazılı mı diye bakar. Gerekçesiz seçim kritik
# boşluktur; exit 0 sözleşmesi KORUNUR (2026-08-12 Can kararı).
KARSILASTIRMA_ALANLARI = ("zamanasimi", "kusur_sarti", "ispat_kolayligi", "faiz")


def _buyuk_onermeyi_sec(k, rapor):
    """(esas büyük önerme sözlüğü, yarışan aday listesi[dict], yarışma var mı).

    `buyuk_onermeler` listesi varsa: `secili: true` işaretli öğe, yoksa ilk
    geçerli öğe esas alınır; sözlük olmayan öğe görünür uyarıyla atlanır
    (sessiz atlama yok). Liste yoksa eski tekil `buyuk_onerme` aynen işler
    (geriye uyum — eski 05-kiyas.json dosyaları değişmeden çalışır)."""
    liste = k.get("buyuk_onermeler")
    if not isinstance(liste, list) or not liste:
        return _sozluk(k.get("buyuk_onerme")), [], False
    if k.get("buyuk_onerme"):
        rapor.append("  ⚠ Hem 'buyuk_onerme' hem 'buyuk_onermeler' var — "
                     "buyuk_onermeler esas alındı (tekil alan yok sayıldı)")
    adaylar = []
    for idx, o in enumerate(liste):
        if not isinstance(o, dict):
            rapor.append(f"  ⚠ buyuk_onermeler[{idx}] sözlük değil "
                         f"({type(o).__name__}) — denetime alınamadı; şemaya göre yaz")
            continue
        adaylar.append(o)
    secililer = [o for o in adaylar if o.get("secili") is True]
    if len(secililer) > 1:
        rapor.append("  ⚠ Birden çok önerme 'secili: true' — ilki esas alındı; "
                     "tek seçim yaz")
    esas = secililer[0] if secililer else (adaylar[0] if adaylar else {})
    return esas, adaylar, len(adaylar) >= 2


def _yarisan_kaydi(o, esas):
    def _s(ad):
        v = o.get(ad)
        return v.strip() if isinstance(v, str) else ("" if v is None else str(v))
    return {"norm": o.get("norm"),
            "zamanasimi": _s("zamanasimi"),
            "kusur_sarti": _s("kusur_sarti"),
            "ispat_kolayligi": _s("ispat_kolayligi"),
            "faiz": _s("faiz"),
            "secim_gerekcesi": _s("secim_gerekcesi"),
            "secili": o is esas}


def _yarisan_normlar_bolumu(adaylar, esas, rapor, veri):
    """§2.a — karşılaştırma tablosu + gerekçe denetimi. Kritik boşluk döner."""
    kritik = False
    rapor.append("### 2.a YARIŞAN NORMLAR — talep yarışması karşılaştırması (TBK m.60 ölçütü)")
    rapor.append("  | norm | zamanaşımı | kusur şartı | ispat kolaylığı | faiz | seçili |")
    rapor.append("  |---|---|---|---|---|---|")
    for o in adaylar:
        kayit = _yarisan_kaydi(o, esas)
        veri["buyuk_onerme"]["yarisan_normlar"].append(kayit)
        hucre = [kayit[a] or "—" for a in KARSILASTIRMA_ALANLARI]
        rapor.append(f"  | {kayit['norm'] or '(norm yok)'} | " + " | ".join(hucre)
                     + f" | {'✓' if kayit['secili'] else ''} |")
        bos = [a for a in KARSILASTIRMA_ALANLARI if not kayit[a]]
        if bos:
            rapor.append(f"  ⚠ [{kayit['norm'] or '(norm yok)'}] karşılaştırma alanı boş: "
                         f"{', '.join(bos)} — tablo eksik; yorum avukatındır")
    gerekce = _yarisan_kaydi(esas, esas)["secim_gerekcesi"] if esas else ""
    if gerekce:
        rapor.append(f"  ✓ Seçim gerekçesi ({esas.get('norm')}): {gerekce}")
    else:
        rapor.append("  ✗ yarışan norm seçimi gerekçesiz — seçilen önermede "
                     "'secim_gerekcesi' boş; TBK m.60 'en iyi giderim' ölçütüyle "
                     "(zamanaşımı/kusur/ispat/faiz) gerekçele")
        kritik = True
    rapor.append("")
    return kritik


# ── 2026-12-14 — BİR DOSYADA BİRDEN ÇOK BAĞIMSIZ KIYAS (sayı sınırı yok) ────
# capraz_denetim.py ile AYNI kural — iki betik paket olmadığı için kopyadır;
# ayrışırsa tests/test_sayi_ve_kapsam_siniri_yok.py kırmızı yanar.
KIYAS_UST_DUZEY = "üst düzey"
KIYAS_GOVDE_ANAHTARLARI = ("buyuk_onerme", "buyuk_onermeler", "kucuk_onerme")


def kiyas_etiketi(oge, sira):
    """`kiyaslar` öğesinin görünen adı: `id`, yoksa `baslik`, yoksa `kiyas-<sıra>`."""
    for alan in ("id", "baslik"):
        deger = oge.get(alan)
        if isinstance(deger, str) and deger.strip():
            return deger.strip()
    return "kiyas-%d" % sira


def kiyas_birimleri(k):
    """Bir kıyas dosyasındaki bağımsız kıyaslar: [(etiket | None, kıyas sözlüğü)].
    Tekil şema → [(None, k)]. `kiyaslar` listesi (dolu) → her sözlük öğe kendi
    etiketiyle; üst düzeyde AYRICA bir önerme yazılmışsa o da düşmez (etiket
    «üst düzey»). Sözlük olmayan öğe burada atlanır; `denetle` onu adıyla
    söyler ve kritik boşluk sayar."""
    liste = k.get("kiyaslar") if isinstance(k, dict) else None
    if not isinstance(liste, list) or not liste:
        return [(None, k)]
    birimler = []
    if any(a in k for a in KIYAS_GOVDE_ANAHTARLARI):
        birimler.append((KIYAS_UST_DUZEY, k))
    for sira, oge in enumerate(liste, 1):
        if isinstance(oge, dict):
            birimler.append((kiyas_etiketi(oge, sira), oge))
    return birimler


def denetle(k):
    """Tekil şema → tek kıyas denetimi AYNEN (rapor ve JSON eskisiyle birebir).
    `kiyaslar` listesi → her kıyas ayrı ve tam denetlenir, sonuçlar toplanır."""
    liste = k.get("kiyaslar")
    if isinstance(liste, list) and liste:
        return _coklu_kiyas_denetle(k, liste)
    rapor, kritik, veri = _tek_kiyas_denetle(k)
    if liste is not None and not isinstance(liste, list):
        # Model birden çok kıyas yazmak istemiş ama biçim yanlış: sessizce tek
        # kıyasa düşmek, yazılan diğer kıyasları denetimsiz bırakırdı.
        rapor[:0] = [f"  ✗ 'kiyaslar' liste değil ({type(liste).__name__}) — içindeki kıyaslar "
                     "denetime ALINAMADI; şemaya göre liste olarak yaz", ""]
        kritik = True
        veri["kritik_bosluk"] = True
    return rapor, kritik, veri


def _coklu_kiyas_denetle(k, liste):
    """`kiyaslar` listesinin HER kıyası `_tek_kiyas_denetle` ile ayrı denetlenir.
    Dönen `veri`nin üst-düzey alanları tüm kıyasların toplamıdır (tüketici
    sözleşmesi: pipeline_kayit `buyuk_onerme.ictihat`, `unsur_vakia_eslesme`,
    `teyitsiz_ictihat`, `kritik_bosluk` okur); kıyas başına sonuç `kiyaslar`
    listesindedir. Denetlenemeyen (sözlük olmayan) öğe kritik boşluktur:
    denetlenmeyen kıyas 'yapı bütün' sayılamaz."""
    birimler = kiyas_birimleri(k)
    rapor, kritik = [], False
    rapor.append(f"### 0. KIYASLAR — bu dosyada {len(birimler)} bağımsız kıyas "
                 "(sayı sınırı yok; her biri AYRI ve TAM denetlenir)")
    for sira, oge in enumerate(liste):
        if not isinstance(oge, dict):
            rapor.append(f"  ✗ kiyaslar[{sira}] sözlük değil ({type(oge).__name__}) — denetime "
                         "ALINAMADI; şemaya göre yaz (denetlenmeyen kıyas 'yapı bütün' sayılmaz)")
            kritik = True
    if birimler and birimler[0][0] == KIYAS_UST_DUZEY and birimler[0][1] is k:
        rapor.append("  ⚠ Üst düzeyde de bir kıyas yazılmış (buyuk_onerme / kucuk_onerme) — "
                     f"ikisi de denetlendi: üst düzeydeki «{KIYAS_UST_DUZEY}» etiketiyle. Tek "
                     "biçim kullan: bağımsız her kıyası `kiyaslar` listesine yaz")
    rapor.append("")

    toplu = {
        "arac": "kiyas_denetim",
        "buyuk_onerme": {"norm": None, "ictihat": [], "unsurlar": [], "yarisan_normlar": []},
        "kucuk_onerme": {"vakialar": []},
        "sonuc": None,
        "teyitsiz_ictihat": [],
        "unsur_vakia_eslesme": [],
        "yetim_vakialar": [],
        "kiyaslar": [],
    }
    normlar, sonuclar = [], []
    cizgi = "─" * 60
    for sira, (etiket, kiyas) in enumerate(birimler, 1):
        alt_rapor, alt_kritik, alt = _tek_kiyas_denetle(kiyas)
        rapor.append(cizgi)
        rapor.append(f"KIYAS {sira}/{len(birimler)} — {etiket}"
                     + ("  ✗ KRİTİK BOŞLUK" if alt_kritik else "  ✓ yapı bütün"))
        rapor.append(cizgi)
        rapor.extend(alt_rapor)
        kritik = kritik or alt_kritik
        alt.pop("arac", None)
        kayit = {"etiket": etiket}
        kayit.update(alt)
        toplu["kiyaslar"].append(kayit)
        toplu["buyuk_onerme"]["ictihat"].extend(alt["buyuk_onerme"]["ictihat"])
        toplu["buyuk_onerme"]["unsurlar"].extend(alt["buyuk_onerme"]["unsurlar"])
        toplu["buyuk_onerme"]["yarisan_normlar"].extend(
            dict(y, kiyas=etiket) for y in alt["buyuk_onerme"]["yarisan_normlar"])
        toplu["kucuk_onerme"]["vakialar"].extend(alt["kucuk_onerme"]["vakialar"])
        toplu["teyitsiz_ictihat"].extend(alt["teyitsiz_ictihat"])
        toplu["unsur_vakia_eslesme"].extend(
            dict(u, kiyas=etiket) for u in alt["unsur_vakia_eslesme"])
        toplu["yetim_vakialar"].extend(alt["yetim_vakialar"])
        if alt["buyuk_onerme"]["norm"]:
            normlar.append(str(alt["buyuk_onerme"]["norm"]))
        if alt["sonuc"]:
            sonuclar.append(f"[{etiket}] {alt['sonuc']}")
    toplu["buyuk_onerme"]["norm"] = " · ".join(normlar) if normlar else None
    toplu["sonuc"] = "\n".join(sonuclar) if sonuclar else None
    toplu["kritik_bosluk"] = kritik
    return rapor, kritik, toplu


def _tek_kiyas_denetle(k):
    rapor = []
    eksik_kritik = False

    buyuk, adaylar, yarisma = _buyuk_onermeyi_sec(k, rapor)
    kucuk = _sozluk(k.get("kucuk_onerme"))
    sonuc = k.get("sonuc")

    veri = {
        "arac": "kiyas_denetim",
        "buyuk_onerme": {
            "norm": buyuk.get("norm"),
            "ictihat": _liste(buyuk.get("ictihat")),
            "unsurlar": _liste(buyuk.get("unsurlar")),
            # v0.5.16 — yalnız ≥2 aday varsa dolar. ÜST-DÜZEYE DEĞİL buraya
            # konur: K1 ileri koruması (v0.5.14) yeni üst-düzey anahtar yasaklar
            # (tüketici pipeline_kayit.py tam-küme okur); yarışma büyük önermenin
            # bir özelliğidir, üst-düzey küme DEĞİŞMEZ.
            "yarisan_normlar": [],
        },
        "kucuk_onerme": {"vakialar": _liste(kucuk.get("vakialar"))},
        "sonuc": sonuc,
        "teyitsiz_ictihat": [],
        "unsur_vakia_eslesme": [],
        "yetim_vakialar": [],
    }

    # 1. Üç bileşen var mı
    rapor.append("### 1. ÜÇLÜ YAPI BÜTÜNLÜĞÜ")
    if not buyuk.get("norm"):
        rapor.append("  ✗ Büyük önerme: norm eksik"); eksik_kritik = True
    else:
        rapor.append(f"  ✓ Norm: {buyuk['norm']}")
    if not kucuk.get("vakialar"):
        rapor.append("  ✗ Küçük önerme: vakıa eksik"); eksik_kritik = True
    else:
        rapor.append(f"  ✓ Küçük önerme: {len(kucuk['vakialar'])} vakıa")
    # v0.5.18 (S5 / B-3): opsiyonel `vakialar[].vakia_id` ŞEMA HATASI DEĞİLDİR
    # — capraz_denetim önce kimlik eşitliğine bakar (ad benzerliği ikincil).
    # Mükerrer kimlik eşlemeyi belirsiz kılar → uyarı; kritik boşluk DEĞİL
    # (exit 0 sözleşmesi ve `kritik_bosluk` değişmez). Sayaç girdi sırasını korur.
    sayac = {}
    for v in _liste(kucuk.get("vakialar")):
        if isinstance(v, dict) and v.get("vakia_id") not in (None, ""):
            sayac[str(v["vakia_id"])] = sayac.get(str(v["vakia_id"]), 0) + 1
    mukerrer = [f"{k} ({n} kez)" for k, n in sayac.items() if n > 1]
    if mukerrer:
        rapor.append("  ⚠ kucuk_onerme.vakialar: 'vakia_id' mükerrer: " + ", ".join(mukerrer)
                     + " — çapraz denetim kimlik eşlemesi belirsiz kalır; kimlikleri tekilleştirin")
    if not sonuc:
        rapor.append("  ⚠ Sonuç henüz yazılmamış")
    else:
        rapor.append("  ✓ Sonuç var")
    rapor.append("")

    # 2. Büyük önerme içtihatla somutlaştırılmış mı + teyitli mi
    rapor.append("### 2. BÜYÜK ÖNERME — İÇTİHAT VE TEYİT")
    ictihat = _liste(buyuk.get("ictihat"))
    if not ictihat:
        rapor.append("  ⚠ Normu somutlaştıran içtihat yok → oa-ictihat ile emsal ara")
    else:
        for ic in ictihat:
            if not isinstance(ic, dict):
                rapor.append(f"  ⚠ İçtihat kaydı sözlük değil ({type(ic).__name__}) — "
                             "denetime alınamadı; şemaya göre yaz")
                continue
            d = ic.get("dogrulama", "?")
            isaret = "✓" if d == "teyitli" else "⚠"
            rapor.append(f"  {isaret} {ic.get('kunye','(künye yok)')} [{d}]")
            if d != "teyitli":
                rapor.append("     → resmî kaynaktan (Yargı/Mevzuat MCP) teyit et")
                veri["teyitsiz_ictihat"].append(ic.get("kunye", "(künye yok)"))
    rapor.append("")

    # 2.a Yarışan normlar (v0.5.16 — yalnız birden çok büyük önerme varsa)
    if yarisma:
        if _yarisan_normlar_bolumu(adaylar, buyuk, rapor, veri):
            eksik_kritik = True

    # 3. Unsur ↔ vakıa eşleşmesi (kıyasın kalbi)
    rapor.append("### 3. UNSUR ↔ VAKIA EŞLEŞMESİ (subsumtion boşluğu)"
                 + (f" — esas alınan norm: {buyuk.get('norm')}" if yarisma else ""))
    unsurlar = _liste(buyuk.get("unsurlar"))
    tanimli_unsurlar = set()
    yuk_karsida = []   # rapor §5 için (unsur adı, kaynak, çürütme hazırlığı)
    if not unsurlar:
        # v0.5.14 (B-11): SESSİZ YANLIŞ-YEŞİL KAPATILDI. Norm unsurlara hiç
        # ayrılmamışsa kıyasın kalbi HİÇ atmamıştır; "denetim yapılamadı" ile
        # "denetim geçti" aynı hükmü üretemez. Eskiden yalnız ⚠ basılıyor,
        # ardından "SONUÇ: Yapı bütün." + kritik_bosluk=False geliyordu.
        rapor.append("  ✗ Norm unsurlarına ayrılmamış — subsumtion denetimi YAPILAMADI.")
        rapor.append("     Normu unsurlara böl (örn. fiil/hukuka aykırılık/kusur/zarar/illiyet).")
        rapor.append("     Denetimin YAPILAMAMASI 'yapı bütün' demek DEĞİLDİR.")
        eksik_kritik = True
    else:
        vakialar = _liste(kucuk.get("vakialar"))
        # her unsur en az bir vakıaya 'karsilar' alanıyla bağlanmış olmalı
        karsilanan = {}
        for v in vakialar:
            if not isinstance(v, dict):
                continue
            for u in _liste(v.get("karsilar")):
                karsilanan.setdefault(_kimlik(u), []).append(v)
        for u in unsurlar:
            uid = _unsur_alan(u, "id", u)
            uad = _unsur_alan(u, "ad", uid)
            tanimli_unsurlar.add(_kimlik(uid))
            if _kimlik(uid) in karsilanan:
                deliller = [d for v in karsilanan[_kimlik(uid)]
                            for d in _liste(v.get("dayanak_delil"))]
                if deliller:
                    rapor.append(f"  ✓ [{uad}] ← vakıa var, delil var")
                    durum = "karsilanan_delilli"
                else:
                    rapor.append(f"  ⚠ [{uad}] ← vakıa var ama DELİLSİZ → oa-vakia")
                    durum = "karsilanan_delilsiz"
            else:
                # ── v0.5.14 (T7/T8) İSPAT YÜKÜ CARVE-OUT — TEK dışlama noktası.
                # Fail-CLOSED: carve-out ancak ÜÇ ŞART BİRLİKTE varsa verilir.
                # Aksi hâlde eski yol (KARŞILANMAMIŞ + kritik) aynen işler —
                # model tek token yazarak yeşil satın ALAMAZ.
                ham = _unsur_alan(u, "ispat_yuku", "bilinmiyor")
                yuk = ham if isinstance(ham, str) else (
                    "bilinmiyor" if ham is None else str(ham))
                _kay = _unsur_alan(u, "ispat_yuku_kaynak", "")
                kaynak = _kay.strip() if isinstance(_kay, str) else ""
                hz = _unsur_alan(u, "curutme_hazirligi", None)
                hz_var = isinstance(hz, list) and any(str(x).strip() for x in hz)

                if yuk not in YUK_ENUM:
                    rapor.append(f"  ⚠ [{uad}] ispat_yuku değeri kapalı enum dışında "
                                 f"('{ham}') — script nitelendirme yapmaz, "
                                 "'bilinmiyor' sayıldı")
                    rapor.append(f"  ✗ [{uad}] ← KARŞILANMAMIŞ unsur (boşluk: ispat veya hukuki dayanak)")
                    eksik_kritik = True
                    durum = "karsilanmamis"
                elif yuk == "karsi_taraf" and kaynak and hz_var:
                    rapor.append(f"  ⇄ [{uad}] ← vakıa yok — İSPAT YÜKÜ KARŞI TARAFTA "
                                 f"({kaynak}); kapatma zorunlu değil, ÇÜRÜTME "
                                 "HAZIRLIĞI kayıtlı")
                    durum = "ispat_yuku_karsida"
                    yuk_karsida.append((uad, kaynak,
                                        [str(x).strip() for x in hz if str(x).strip()]))
                elif yuk == "karsi_taraf":
                    rapor.append(f"  ✗ [{uad}] ← KARŞILANMAMIŞ unsur (boşluk: ispat veya hukuki dayanak)")
                    rapor.append("     ⚠ carve-out VERİLMEDİ: kaynak gösterilmemiş / "
                                 "çürütme hazırlığı boş (üç şart birlikte aranır)")
                    eksik_kritik = True
                    durum = "karsilanmamis"
                else:
                    rapor.append(f"  ✗ [{uad}] ← KARŞILANMAMIŞ unsur (boşluk: ispat veya hukuki dayanak)")
                    eksik_kritik = True
                    durum = "karsilanmamis"
            veri["unsur_vakia_eslesme"].append(
                {"unsur_id": uid, "unsur_ad": uad, "durum": durum})
    rapor.append("")

    # 4. Yetim vakıa (hiçbir unsuru karşılamayan)
    rapor.append("### 4. YETİM VAKIA (hiçbir norm unsurunu karşılamıyor)")
    bulundu_yetim = False
    for v in _liste(kucuk.get("vakialar")):
        if not isinstance(v, dict):
            rapor.append(f"  ⚠ Vakıa kaydı sözlük değil ({type(v).__name__}) — "
                         "denetime alınamadı; şemaya göre yaz")
            bulundu_yetim = True
            continue
        metin = v.get("metin", "(metin yok)")
        ks = _liste(v.get("karsilar"))
        if not ks:
            rapor.append(f"  ⚠ '{metin}' — hangi unsuru karşılıyor? bağla veya çıkar")
            veri["yetim_vakialar"].append(metin)
            bulundu_yetim = True
        elif tanimli_unsurlar and not any(_kimlik(x) in tanimli_unsurlar for x in ks):
            # v0.5.14 (B-11 ikinci ayak): `karsilar` TANIMSIZ bir unsura işaret
            # ediyorsa vakıa ne eşleşiyor ne yetim sayılıyordu — tamamen
            # görünmezdi. Tanımlı hiçbir unsuru karşılamayan vakıa yetimdir.
            rapor.append(f"  ⚠ '{metin}' — 'karsilar' TANIMSIZ unsur(lar)a işaret "
                         f"ediyor ({', '.join(str(x) for x in ks)}); tanımlı hiçbir "
                         "norm unsurunu karşılamıyor")
            veri["yetim_vakialar"].append(metin)
            bulundu_yetim = True
    if not bulundu_yetim:
        rapor.append("  ✓ Her vakıa bir unsura bağlı.")
    rapor.append("")

    # 5. İspat yükü (yalnız carve-out verilen unsur varsa basılır)
    if yuk_karsida:
        rapor.append("### 5. İSPAT YÜKÜ — carve-out verilen unsurlar")
        rapor.append("  ⚠ DAHİLİ — DOSYAYA EKLENMEZ / UYAP'A YÜKLENMEZ")
        for uad, kaynak, hazirlik in yuk_karsida:
            rapor.append(f"  ⇄ [{uad}] yük karşı tarafta — dayanak: {kaynak}")
            for h in hazirlik:
                rapor.append(f"      · çürütme hazırlığı: {h}")
        rapor.append("")

    veri["kritik_bosluk"] = eksik_kritik
    return rapor, eksik_kritik, veri


def main(yol, json_yol=None):
    k = yukle(yol)
    cizgi = "=" * 60
    print(cizgi)
    print("OA-KIYAS — DETERMİNİSTİK SİLOJİZM DENETİM RAPORU")
    print(cizgi)
    rapor, kritik, veri = denetle(k)
    print("\n".join(rapor))
    print(cizgi)
    if isinstance(veri.get("kiyaslar"), list):          # çoklu şema: hangi kıyas boşluklu
        bosluklu = [b["etiket"] for b in veri["kiyaslar"] if b.get("kritik_bosluk")]
        print(f"KIYAS SAYISI: {len(veri['kiyaslar'])} — kritik boşluklu: "
              + (", ".join(bosluklu) if bosluklu else "yok"))
    if kritik:
        print("SONUÇ: Kıyasta KRİTİK BOŞLUK var (karşılanmamış unsur / eksik bileşen).")
        print("Bu boşluk kapanmadan sonuç güvenilir değildir.")
    else:
        print("SONUÇ: Yapı bütün. Unsurların hukuken oluşup oluşmadığı AVUKAT muhakemesidir.")
    # v0.5.14 (T7/T8): carve-out uygulanmışsa görünür tek satır. "KRİTİK
    # BOŞLUK" literali BİLİNÇLİ olarak geçmez (mevcut metin kilitleri).
    n_yuk = sum(1 for u in veri["unsur_vakia_eslesme"]
                if u.get("durum") == "ispat_yuku_karsida")
    if n_yuk:
        print(f"NOT: {n_yuk} unsur 'ispat yükü KARŞI TARAFTA' gerekçesiyle boşluk "
              "sayılmadı (kaynak + çürütme hazırlığı şartlı). Yükün gerçekten "
              "karşıda olup olmadığı AVUKAT muhakemesidir.")
    print(cizgi)

    if json_yol:
        veri["girdi"] = yol                                    # B-11: komut satırının yankısı (geriye uyum)
        veri["kaynaklar"], veri["kaynaklar_notu"] = kaynak_beyani(yol)   # v0.5.18 S1
        _atomik_json_yaz(json_yol, veri)                       # v0.5.18 S3
        print(f"[JSON] Makine-okur sonuc yazildi: {json_yol}")


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description="OA-kiyas deterministik silojizm denetimi")
    p.add_argument("kiyas", nargs="?", help="kiyas.json yolu")
    p.add_argument("--json", dest="json_yol", metavar="YOL",
                   help="denetim sonucunu makine-okur JSON olarak bu yola yaz (opsiyonel)")
    a = p.parse_args()
    if not a.kiyas:
        print("Kullanım: python kiyas_denetim.py kiyas.json [--json out.json]")
        sys.exit(1)
    main(a.kiyas, json_yol=a.json_yol)
