#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
manifest_olustur.py — 0. MANİFEST adımının deterministik sayım motoru (v4)

Klasördeki HER dosyayı numaralı döker: ad, uzantı, boyut, METİN/GÖRÜNTÜ tahmini.
Model bu iskeletin üzerine tür (dilekçe/karar/bilirkişi...) ve tek satır içerik
sütunlarını doldurur. Sayım scriptten gelir — "hepsini gördüm" beyanı elle yapılamaz.

v2 değişiklikleri (2026-07):
  - Windows/PowerShell UTF-8 çıktı güvencesi.
  - `_oa`, `.claude`, `__pycache__` dizinleri DIŞLANIR — aksi halde oa_ingest bir kez
    koştuktan sonra `_oa/metin/*.md` dosyaları evrak sanılır ve sayım denetimi bozulur.
  - --mutabakat _oa/metin/00-kunye.json: ingest künyesiyle manifesti karşılaştırır;
    eşleşmezse hata koduyla (exit 3) döner (0. adım tek gerçeğe bağlanır).

v3 değişiklikleri (2026-07):
  - ATLA_DIZIN'den genel "metin" adı KALDIRILDI: dava klasöründe rastgele "metin" adlı
    bir alt klasör (ör. "metin/tanık.txt") artık SESSİZCE sayım dışı bırakılmıyor —
    bu hem 'sessiz atlama yasak' kuralını hem oa_ingest.py ile mutabakat sayısını
    bozuyordu. Yalnız fiilî ingest çıktı dizini (`_oa/metin`) mutlak yol eşleşmesiyle
    budanır; `_oa` zaten ayrıca dışlandığından davranış bu yönüyle AYNI kalır.
  - ATLA_DIZIN karşılaştırması case-insensitive: oa_ingest.py ve tam_tur.py ile aynı
    konvansiyon (d.lower()).

v4 değişiklikleri (2026-11-25 — kurgusal karma klasör sınaması):
  - MUTABAKAT DOSYA KİMLİĞİYLE. NEDEN VAR: eski kural bir sayı eşitsizliğiydi
    (`alım kaydı >= dosya − arşiv`). Arşiv içi evrak sayıyı şişirdiği için alımdan SONRA
    klasöre giren beş evrak görülmüyor ("TUTUYOR"), buna karşılık tek bir `desktop.ini`
    "EKSİK EVRAK VAR" alarmı veriyordu. Artık diskteki her evrak künyede, künyedeki her
    kaynak diskte ADIYLA aranır; eksik ve fazla ADIYLA yazılır.
  - Windows/macOS artıkları (ATLA_DOSYA) sayım dışıdır ve ADIYLA bildirilir; liste
    oa_ingest.py ile testle kilitlidir (tests/test_sayim_mutabakati_kimlik.py).
  - TÜR TABLOSU alım motorunun gerçeğini söyler: `.doc`, `.odt`, `.heic` "okunur" diye
    sınıflanıyordu (alım motoru okuyamaz), `.xlsm` "bilinmeyen" diye (alım motoru okur).
    OKUNAN kümesi oa_ingest.py'nin okuduğu türlerle testle kilitlidir.
  - `kunye_mutabakati` alım-önce kapısının (pipeline_kayit.py) da kaynağıdır: tek kural.
  - MÜHÜRLÜ ÜRÜN AİLESİ eksik sayılmaz: sistemin kendi ürünü (mühür dosyası `*.prov.json`,
    mührün gösterdiği ürün ve o ürünün girdileri) gelen evrak değildir; klasör kökünde
    dursa da "okunmamış evrak" alarmı vermez. Mühürsüz kök dosyası ise evrak olabilir:
    ya alıma girer ya mühürlenir (yanlış alarm da, sessiz kayıp da istenmez).

Kullanım:
  python manifest_olustur.py <klasör> [--json manifest.json] [--mutabakat kunye.json]
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import argparse, json, os, sys

GORUNTU = {".tif", ".tiff", ".png", ".jpg", ".jpeg", ".bmp", ".gif"}
METIN   = {".txt", ".md", ".rtf", ".html", ".htm", ".csv", ".xml"}
OFIS    = {".docx"}
TABLO   = {".xlsx", ".xlsm", ".xls"}
UYAP    = {".udf"}
PDF     = {".pdf"}
ARSIV   = {".eyp", ".zip"}                       # UYAP paketi (zip tabanlı)
# oa_ingest.py'nin FİİLEN okuduğu türler — iki motorun tablosu testle birebir tutulur.
OKUNAN  = GORUNTU | METIN | OFIS | TABLO | UYAP | PDF | ARSIV
# Tanınan ama alım motorunun OKUYAMADIĞI türler: "okunur" sanılmasın diye adıyla ve çaresiyle.
OKUNAMAYAN = {
    ".doc":  "ESKİ WORD (.doc) — SİSTEM OKUYAMIYOR; DOCX ya da PDF'e çevirin (elle kontrol)",
    ".odt":  "OPENDOCUMENT (.odt) — SİSTEM OKUYAMIYOR; DOCX ya da PDF'e çevirin (elle kontrol)",
    ".heic": "FOTOĞRAF (.heic) — SİSTEM OKUYAMIYOR; JPG ya da PNG'ye çevirin (elle kontrol)",
}
# "40-uyap" (v0.5.9 ÇIKTI ŞEMASI): 40-UYAP/ dışa giden ürün KOPYALARI
# dizinidir (teslim_paketi A2) — gelen evrak değildir, manifest'e girmez.
ATLA_DIZIN = {"_oa", ".claude", "__pycache__", ".git", "40-uyap"}
# NOT: "metin" burada YOK — genel isimle dışlama, dava klasöründeki rastgele bir
# "metin" adlı alt klasörü sessizce sayım dışı bırakırdı. Fiilî ingest çıktı dizini
# (`_oa/metin`) disk_tara() içinde os.walk sırasında mutlak yol eşleşmesiyle ayrıca budanır.
# İşletim sistemi artıkları: evrak değildir, alım motoru da işlemez (oa_ingest.ATLA_DOSYA ile aynı).
ATLA_DOSYA = {"thumbs.db", "desktop.ini", ".ds_store", ".ingest-onbellek.json"}
LISTE_SINIRI = 20      # eksik/fazla dökümünde adıyla yazılan satır sayısı (kalanı sayıyla)


def sinifla(uzanti):
    u = uzanti.lower()
    if u in GORUNTU:
        return "GÖRÜNTÜ — OCR GEREKLİ (metin sanılıp atlanamaz)"
    if u in PDF:
        return "PDF — metin mi tarama mı AÇILIP kontrol edilecek"
    if u in UYAP:
        return "UYAP UDF — dönüştürülerek okunacak"
    if u in ARSIV:
        return "UYAP EYP/ZIP — açılıp içindeki evraklar işlenecek"
    if u in OFIS or u in TABLO:
        return "OFİS BELGESİ — metin"
    if u in METIN:
        return "METİN"
    if u in OKUNAMAYAN:
        return OKUNAMAYAN[u]
    return "BİLİNMEYEN TÜR — elle kontrol"


def disk_tara(klasor):
    """(evraklar, artiklar): kökte göreli yollar. oa_ingest._tara ile AYNI kural —
    ATLA_DIZIN ve fiilî alım çıktı dizini budanır, ATLA_DOSYA `artiklar`a ayrılır."""
    ingest_hedef_abs = os.path.abspath(os.path.join(klasor, "_oa", "metin"))
    evraklar, artiklar = [], []
    for kok, dizinler, dosyalar in os.walk(klasor):
        dizinler[:] = [d for d in dizinler
                       if d.lower() not in ATLA_DIZIN
                       and os.path.abspath(os.path.join(kok, d)) != ingest_hedef_abs]
        for ad in sorted(dosyalar):
            gorece = os.path.relpath(os.path.join(kok, ad), klasor)
            (artiklar if ad.lower() in ATLA_DOSYA else evraklar).append(gorece)
    return evraklar, artiklar


def _kimlik(gorece):
    """Göreli yolun karşılaştırma anahtarı (ayırıcı ve — büyük/küçük harf duyarsız dosya
    sisteminde — harf farkı kimliği değiştirmez)."""
    return os.path.normcase(os.path.normpath(str(gorece).replace("\\", "/")))


def urun_ailesi(klasor, evraklar):
    """Mühür dosyalarının (`*.prov.json`) tanımladığı ürün ailesinin kimlik kümesi: mühür
    dosyasının kendisi, gösterdiği ürün (`artifact_file`) ve o ürünün girdileri (`used`).
    Okunamayan mühür yalnız kendisini aileye katar (ürünü kanıtsız muaf tutmaz)."""
    aile = set()
    for gorece in evraklar:
        if not gorece.lower().endswith(".prov.json"):
            continue
        aile.add(_kimlik(gorece))
        try:
            with open(os.path.join(klasor, gorece), encoding="utf-8") as f:
                muhur = json.load(f)
            adaylar = [muhur.get("artifact_file")]
            adaylar += [(u or {}).get("file") for u in (muhur.get("used") or []) if isinstance(u, dict)]
        except Exception:
            continue
        for aday in adaylar:
            if isinstance(aday, str) and aday:
                aile.add(_kimlik(aday))
    return aile


def kunye_mutabakati(klasor, kunye, yalniz_evrak_turu=False):
    """(eksik, fazla) — DOSYA KİMLİĞİYLE mutabakat.

    eksik: diskte olup künyede hiçbir kaydı olmayan evrak (alımdan sonra eklenmiş ya da hiç
           işlenmemiş); sistemin mühürlü ürün ailesi (bkz. urun_ailesi) eksik sayılmaz.
    fazla: künyede olup diskte bulunmayan kaynak (silinmiş/taşınmış).
    yalniz_evrak_turu=True (alım-önce kapısı): eksik listesi evrak türündeki dosyalarla
    (OKUNAN ve OKUNAMAYAN uzantılar) sınırlanır — kökteki `.json`, `.log` gibi çalışma dosyası
    hattı kilitlemez. Açık `--mutabakat` çağrısı her dosyayı adıyla gösterir (sessiz atlama yok).
    Arşiv içi kayıt (`paket.zip::ic.pdf`) arşivin kendisini temsil eder. Künye bir sözlük
    değilse ya da `kayitlar` listesi taşımıyorsa ValueError: sayım doğrulanamaz."""
    if not isinstance(kunye, dict) or not isinstance(kunye.get("kayitlar"), list):
        raise ValueError("künyede kayıt listesi yok — oa_ingest ürünü değil ya da bozuk")
    evraklar, _artik = disk_tara(klasor)
    disk = {_kimlik(e): e for e in evraklar}
    kaynak = {}
    for k in kunye["kayitlar"]:
        if isinstance(k, dict) and k.get("kaynak"):
            taban = str(k["kaynak"]).split("::", 1)[0]
            kaynak.setdefault(_kimlik(taban), taban)
    urun = urun_ailesi(klasor, evraklar)
    eksik = sorted(disk[a] for a in disk if a not in kaynak and a not in urun)
    if yalniz_evrak_turu:
        evrak_turu = OKUNAN | set(OKUNAMAYAN)
        eksik = [e for e in eksik if os.path.splitext(e)[1].lower() in evrak_turu]
    fazla = sorted(kaynak[a] for a in kaynak if a not in disk)
    return eksik, fazla


def _dok(baslik, isaret, adlar):
    print(baslik)
    for ad in adlar[:LISTE_SINIRI]:
        print(f"   {isaret} {ad}")
    if len(adlar) > LISTE_SINIRI:
        print(f"   … (+{len(adlar) - LISTE_SINIRI} daha)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("klasor")
    ap.add_argument("--json", metavar="YOL")
    ap.add_argument("--mutabakat", metavar="KUNYE_JSON",
                    help="ingest 00-kunye.json ile DOSYA KİMLİĞİYLE mutabakat (eksik/fazla adıyla)")
    args = ap.parse_args()

    if not os.path.isdir(args.klasor):
        sys.exit(f"HATA: klasör yok: {args.klasor}")

    evraklar, artiklar = disk_tara(args.klasor)
    kayitlar = []
    for gorece in evraklar:
        _, uz = os.path.splitext(gorece)
        kayitlar.append({
            "yol": gorece,
            "uzanti": uz.lower(),
            "boyut_kb": round(os.path.getsize(os.path.join(args.klasor, gorece)) / 1024, 1),
            "sinif": sinifla(uz),
        })
    kayitlar.sort(key=lambda k: k["yol"].lower())
    for i, k in enumerate(kayitlar, 1):
        k["no"] = i

    print(f"# EVRAK MANİFESTOSU — {args.klasor}")
    print(f"Toplam dosya: {len(kayitlar)}")
    ocr = sum(1 for k in kayitlar if "OCR" in k["sinif"])
    pdf = sum(1 for k in kayitlar if k["uzanti"] == ".pdf")
    arsiv = sum(1 for k in kayitlar if k["uzanti"] in ARSIV)
    okunamayan = sum(1 for k in kayitlar if k["uzanti"] not in OKUNAN)
    print(f"OCR gerekli (görüntü): {ocr} · PDF (tek tek kontrol): {pdf} · EYP/ZIP (açılacak): {arsiv}"
          f" · sistemin OKUYAMADIĞI tür: {okunamayan}")
    if artiklar:
        print(f"Sayım dışı sistem dosyası (evrak değil): {len(artiklar)} — "
              + ", ".join(sorted(artiklar)[:LISTE_SINIRI])
              + (f" … (+{len(artiklar) - LISTE_SINIRI} daha)" if len(artiklar) > LISTE_SINIRI else ""))
    print()
    print("| # | Dosya | KB | Sınıf | Tür (model doldurur) | İçerik özeti (model doldurur) |")
    print("|---|-------|----|-------|----------------------|-------------------------------|")
    for k in kayitlar:
        print(f"| {k['no']} | {k['yol']} | {k['boyut_kb']} | {k['sinif']} |  |  |")
    print()
    print("SAYIM DENETİMİ: indirilen/beklenen evrak adedi ile bu manifest adedi")
    print("karşılaştırılır; eşleşmezse analiz BAŞLAYAMAZ (eksik adıyla raporlanır).")
    print("NOT: EYP/ZIP açılınca içindeki evrak sayısı artar — mutabakat sayıyla değil,")
    print("     oa-ingest künyesindeki kaynak adlarıyla yapılır (--mutabakat).")

    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump({"klasor": args.klasor, "toplam": len(kayitlar), "sayim_disi": sorted(artiklar),
                       "kayitlar": kayitlar}, f, ensure_ascii=False, indent=2)
        print(f"JSON yazıldı: {args.json}")

    if args.mutabakat:
        print()
        print("=== SAYIM MUTABAKATI (manifest ↔ ingest künyesi — DOSYA KİMLİĞİYLE) ===")
        try:
            with open(args.mutabakat, "r", encoding="utf-8") as f:
                kunye = json.load(f)
            eksik, fazla = kunye_mutabakati(args.klasor, kunye)
        except Exception as e:
            print(f"UYARI: künye okunamadı ({e}) — mutabakat yapılamadı.")
            sys.exit(3)
        print(f"Diskteki evrak: {len(kayitlar)} (bunun {arsiv} tanesi EYP/ZIP)")
        print(f"Ingest künye kaydı (arşiv içi dahil): {kunye.get('toplam_evrak')}")
        if not eksik and not fazla:
            print("SONUÇ: TUTUYOR (diskteki her evrak künyede; künyedeki her kaynak diskte).")
        else:
            print(f"SONUÇ: TUTMUYOR — künyede OLMAYAN {len(eksik)} evrak, diskte OLMAYAN "
                  f"{len(fazla)} kaynak. Analiz başlamadan oa_ingest yeniden koşturulmalı.")
            if eksik:
                _dok("  Künyede OLMAYAN evrak (alımdan sonra eklenmiş ya da hiç işlenmemiş):", "+", eksik)
            if fazla:
                _dok("  Künyede olup diskte OLMAYAN kaynak (silinmiş ya da taşınmış):", "-", fazla)
            sys.exit(3)


if __name__ == "__main__":
    main()
