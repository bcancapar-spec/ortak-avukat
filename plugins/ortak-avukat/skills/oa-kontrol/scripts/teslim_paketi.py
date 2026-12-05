#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# © 2026 Av. Bayram Can Çapar — Tüm hakları saklıdır (5846 sayılı FSEK).
# 'Ortak Avukat' metodoloji sistemi. İzinsiz çoğaltma/dağıtma/türev yasaktır.
"""
teslim_paketi.py — oa-kontrol TEK KOMUT TESLİM ZİNCİRİ (deterministik orkestra)

Bir taslağı teslime hazırlarken oa- ailesinin teslim öncesi kapılarını TEK
komutla, SABİT sırada ve İLK ENGELDE DURARAK koşar; hangi kapının kapandığını
tek raporda basar. Amaç: teslim öncesi denetimi "hatırlanan bir liste" olmaktan
çıkarıp MEKANİK bir zincire çevirmek. Script hukuki karar VERMEZ; yalnız alt
scriptleri çağırır, çıkış kodlarını okur ve raporlar. Nihai göz avukatındır.

Zincir (ilk exit != 0'da DURUR — kalan kapılar çalıştırılmaz):
  (a)  dilekce_denetim.py <taslak> --tip --taraf  → zorunlu unsur + müvekkil-aleyhi
  (b)  kunye_teyit.py <taslak>                     → atıf/künye izi (teyitsiz = engel)
  (b2) ictihat_muhakeme_denetim.py <taslak> --kok <kök> --tip <tip>  → İçtihat
       Muhakeme Zinciri (MODÜL 2, M2-3'te zincire BAĞLANDI — yeni yeşil ışık):
       çıplak içtihat atfı / DAMGA=ALEYHE / eksik AYIRT-ETME / damgasız-geçersiz
       DAMGA → engel; NOTR/emsal-yok yalnız uyarı (bloklamaz). `--tip` (M3-2/R6)
       emsal-yok uyarısını yalnız "esaslı" tiplerde basar (dava/cevap/istinaf/
       temyiz/aym_bireysel); yemin/idari-kanal gibi hafif tiplerde bu uyarı
       [BİLGİ]'ye düşer (yine bloklamaz). (b)'nin künye-izi denetiminden AYRI ve
       TAMAMLAYICIDIR — (b) künyenin kaynakta İZİNİ, (b2) o künyenin GERÇEKTEN
       MUHAKEME EDİLİP EDİLMEDİĞİNİ ve DAMGA'sına göre dış-çıktıya girip
       giremeyeceğini denetler.
  (c)  gizlilik_tara.py <taslak>   [--dis-arac ise YA DA teslim ürünü UDF ve UDF
       yazıcısı udf-cli ise — v0.5.18]  → Privacy Layer 0
  (d)  pipeline_kayit.denetle_calistir(kok, makbuz_kontrolu=False) [yalnız defter
       varsa] → defter boşluğu — P0-5 (v0.5.5): artık İN-PROCESS import (subprocess
       DEĞİL — 'kapı başka kapıyı subprocess ile çağırmaz' ilkesi); makbuz bütünlüğü
       BU kapının amacı DEĞİLDİR (dairesel bağımlılık kırıcı — bkz. modül içi not)
       ("defter var" kuralı tam_tur.py._defter_var_mi ile AYNI: pipeline-olaylar.jsonl
       boş-değil VEYA pipeline-durum.json mevcut — kapılar arası tutarlılık için)
  (e)  tam_tur.py --durum          → tam tur / delta durumu (BİLGİ; engel SAYILMAZ)
Hepsi geçerse:
  udf_yaz.py --girdi <taslak> --cikti <taslak>.udf  → UDF üret (GERÇEK ve TEK
  yazıcı: npx udf-cli html2udf; rehbere birebir — bkz. GÖREV D, v0.5.5 saha
  bulgusu B5). (--udf-yok ile BİLİNÇLİ atlanabilir — kurucu kural 'varsayılan
  çıktı UDF' bu bayraksız her zaman geçerlidir), "TESLİME HAZIR".

  DÜZELTME (GÖREV D, B5 — KRİTİK): eski `--yerel-motor` (ağsız, hand-rolled
  zip/content.xml) "hızlı yapısal ön-kapı" TAMAMEN KALDIRILDI — saha dosyası A
  sahasında bu motorun ürettiği .udf UYAP editöründe AÇILMADI, ama zincir
  yine de "TESLİME HAZIR" basıyordu (sessiz-yanlış). udf_yaz.py artık BAŞKA
  bir yazma motoru TAŞIMIYOR; bu adım ağ+oturum (`npx -y udf-cli@<sürüm>
  login`; sürüm udf_yaz.py'deki `UDF_CLI_SURUM` sabitine BAĞLIDIR — v0.5.18,
  `@latest` kullanılmaz) GEREKTİRİR. npx/udf-cli yoksa veya oturum gerekiyorsa udf_yaz.py
  FAIL-CLOSED döner (hiçbir .udf yazılmaz) ve bu adım mevcut (rc != 0 → BLOK)
  dalından TESLİMİ DURDURUR — bu KASITLIDIR: bozuk-ama-"üretildi" görünen bir
  UDF, dürüst bir "ağ/oturum eksik" engelinden DAHA KÖTÜDÜR. Avukat
  `--udf-yok` ile bilinçli atlayabilir ya da login yapıp yeniden koşar.

TESLİM MAKBUZU (P0-5, v0.5.5): her koşu `_oa/defter/teslim-makbuz.json` (başarı)
ya da `teslim-makbuz-RED.json` (başarısız deneme — İZLİDİR, kaybolmaz) ATOMİK
yazar: {zaman, taslak_yol, taslak_sha256, tip, taraf, kapilar:[{ad,durum,exit}],
exit_kodu, udf_yolu, udf_atlandi_istekle, ictihat_muhakeme_kanali, surum,
kismi_ingest:{n,m}|None (P1-9 KUCUK-düzeltme — kök yalnız --onbakis'tan geçmişse
GÖRÜNÜR kalır, ad ne olursa olsun)}. Kapı
başına durum ENUM'u {OK, BLOK, ATLA, BILGI} — pipeline_kayit.py'nin adım-9
önkoşul kapısı VE --denetle'nin makbuz denetimi bu dosyayı okur.

v0.5.8.4 (372 Torbalı saha devşirmesi): (1) UDF üretiminden ÖNCE mevcut aday
.udf DEVRALINIR (hafif geçerlilik süzgeciyle; geçersiz elle-üretim adayı
karantinaya taşınır) — çift-UDF tuzağı kapandı; (2) makbuz try/finally
GARANTİSİNDE — erken çıkışlar dahil her başarısız yol RED makbuzu düşürür;
(3) teslim edilecek UDF için PROV-TAZELİK + YEREL-DAMGA + ŞEKİL (kenar 42.52)
kapıları ve OTOMATİK mühürleme (mühürsüz teslim fiziksel imkânsız);
(4) tazelik_denetim.py advisory olarak zincire bağlı (makbuzda
`tazelik_uyarilari`). Ayrıntı: aşağıda GÖREV 1-6 blok yorumu.

B4 — ZİNCİRİN ADVISORY TAMAMLANMASI: engelleyici bir kapı kapandığında
İLK-ENGELDE-DUR exit davranışı DEĞİŞMEZ ama engelleyici-olmayan denetimler
(şekil, prov-tazelik, yerel-damga, devralma-aday raporu, tazelik advisory)
yine de koşulur; RED makbuzu `advisory_denetimler` alanı kazanır (saha
kanıtı: künye BLOK'u kenar ihlalini görünmez bırakmıştı).
A2 (v0.5.9) — ÇIKTI ŞEMASI / 40-UYAP: YEŞİL makbuz kesilen her koşuda dava
kökünde muhatap-nötr dış-çıktı dizini `40-UYAP/` doğar — nihai ürün KOPYALARI
(tek-nüsha: asıl `_oa/cikti`de kalır) + `_damga` alanlı `teslim-makbuz-
KOPYA.json`. Advisory: kopya hatası teslimi KIRMAZ; RED'de üretilmez. Makbuza
`uyap_kopya` + `uyap_urun_kopyalari` alanları girer. Doktrin:
references/cikti-semasi.md.

B5b — E-İMZA MÜHÜR HALKASI: teslim-sınıfı UDF'de sign.sgn varsa imza-öncesi
mühürle sha uyuşmazlığı BAYAT değil TÜREV'dir; was_derived_from zinciri
kurulmuşsa YEŞİL, kurulmamışsa "imzalı türev mühürsüz" uyarısı + best-effort
e-imzali-nusha mührü (istisna defterine dogrulama-toleransi satırı düşer).

v0.5.18 — UDF TESLİMİ = DIŞ ARAÇ ÇAĞRISI (avukat kararı, 2026-10-05): UDF'i
üreten/okuyan tek yazıcı `npx udf-cli` AĞ + OTURUM kullanır; dilekçe metninin
sunucuya gidip gitmediği ÖLÇÜLMEDİ. Belirsizlikte fail-closed: teslim ürünü
UDF ise (--udf-yok YOK) ve zincirin UDF yazıcısı udf-cli ise (udf_yaz.py
IMPORT EDİLMEDEN okunur: sütun-0 `UDF_CLI_PAKET =` tanımı ya da `def
npx_ile_udf_uret(`; dosya okunamazsa udf-cli VARSAYILIR), (c) Layer 0 taraması `--dis-arac`
verilmese de ZORUNLU koşar ve BLOK sonucu teslimi durdurur (--dis-arac
kapısıyla AYNI semantik: gizlilik_tara exit != 0 → BLOK; script yoksa
fail-closed). «İçerik dışarı çıkmıyor» varsayımı UDF teslimlerinde artık
yapılmaz; tetik makbuzda görünür (`layer0_tetik`, (c) kaydında `tetik`).
UDF olmayan (--udf-yok, dış araçsız) teslimde davranış DEĞİŞMEZ (anayasa
m.10: Layer 0 her dış-araç çağrısını sarar).

Alt scriptler bu scriptin __file__ konumundan GÖRELİ keşfedilir
(../../<skill>/scripts/...); bulunamazsa `OA_SKILLS_KOK` ortam değişkeni
fallback denenir (P0-5(b) path-fix). "Script bulunamadı/çalıştırılamadı" artık
FAIL-CLOSED'dır (P0-5 DÜZELTME d): bir ENGELLEYİCİ kapı için bu, BLOK ile
EŞDEĞERDİR (sessizce atlanıp zincire devam EDİLMEZ) — yalnız (e) (BİLGİ kapısı)
bu kuraldan muaftır.

Not: alt scriptler başka ajanlarca güncelleniyor olabilir; bu zincir yalnız
DOSYA-YOLU + TEMEL argümanlarla çağırır, opsiyonel yeni bayraklara güvenmez.

Kullanım (Windows/PowerShell — 'python'):
  python teslim_paketi.py <taslak.md> --tip <tip> --taraf <taraf> [--dis-arac] [--kok <klasör>] [--udf-yok]
    --tip   : dava|cevap|istinaf|temyiz|aym_bireysel|yemin|idari-kanal|genel
              (dilekce_denetim'e VE ictihat_muhakeme_denetim'e geçer)
    --taraf : davaci|davali|sanik|katilan|mudahil|musteki|alacakli|borclu|ucuncu-kisi
              (boş bırakılabilir; v0.5.18: icra tarafları + musteki)
    --dis-arac : çıktı dış araca (web/bulut/e-posta) gidecekse Layer 0 taramasını ekler
                 (UDF teslimde — udf-cli dış araçtır — bayraksız da ZORUNLU koşar, v0.5.18)
    --kok   : çalışma kökü; _oa/... göreli yolları buradan çözülür (varsayılan: bulunulan klasör)
    --udf-yok : kurucu kural 'varsayılan çıktı UDF'yi BİLİNÇLİ atla (makbuza yazılır)

Çıkış kodu:
  0 = tüm engelleyici kapılar açık, UDF üretildi (TESLİME HAZIR)
  1 = bir kapı kapandı (teslim durduruldu) ya da UDF üretilemedi / kullanım hatası
"""
# __OA_UTF8_GUARD__ — Windows/PowerShell cp1254 konsolunda çökmeyi önler
import sys as _sys
for _s in (_sys.stdout, _sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

import argparse
import datetime
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

# ── Alt script keşfi: __file__ (.../skills/oa-kontrol/scripts/) → .../skills ──
BURA = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.abspath(os.path.join(BURA, "..", ".."))


def _script(skill, ad):
    """Alt script yolunu döndürür: ÖNCE __file__-göreli konumu dener, o
    yoksa `OA_SKILLS_KOK` ortam değişkeni fallback'ini kullanır (P0-5(b)
    path-fix — v0.5.1'in 'path sorunuyla atlandı, alt-kapılar elden
    koşturuldu' nüksünü kapatır). Hiçbiri yoksa __file__-göreli yol (bulunamadı
    hâliyle) döner; `_script_denenen` HATA mesajı için TÜM denenen yolları
    verir."""
    goreli = os.path.join(SKILLS, skill, "scripts", ad)
    if os.path.isfile(goreli):
        return goreli
    kok_env = os.environ.get("OA_SKILLS_KOK")
    if kok_env:
        alt = os.path.join(kok_env, skill, "scripts", ad)
        if os.path.isfile(alt):
            return alt
    return goreli


def _script_denenen(skill, ad):
    """Hata mesajında TAM YOLLARI göstermek için — bulunamayan bir scriptin
    hangi konumlarda arandığı asla belirsiz kalmasın."""
    yollar = [os.path.join(SKILLS, skill, "scripts", ad)]
    kok_env = os.environ.get("OA_SKILLS_KOK")
    if kok_env:
        yollar.append(os.path.join(kok_env, skill, "scripts", ad))
    return yollar


S_DILEKCE = ("oa-dilekce", "dilekce_denetim.py")            # (a)
S_KUNYE = ("oa-kontrol", "kunye_teyit.py")                  # (b)
S_ICTIHAT_MUHAKEME = ("oa-kontrol", "ictihat_muhakeme_denetim.py")  # (b2)
S_GIZLILIK = ("oa-gizlilik", "gizlilik_tara.py")            # (c)
S_TAMTUR = ("oa-pipeline", "tam_tur.py")                    # (e)
S_UDF = ("oa-dilekce", "udf_yaz.py")                        # (+)

CIZGI = "=" * 66
ALT = "-" * 66


def _kos(skill_ad, arglar, kok):
    """`(skill, ad)` çiftini `_script()` ile çözüp çalıştıran interpreter ile
    ('python' = sys.executable) koşar. (bulundu, returncode, birlesik_cikti)
    döndürür. cwd=kok: alt scriptlerin _oa/... göreli varsayılanları çalışma
    kökünden çözülsün diye. Bulunamazsa TÜM denenen TAM YOLLARI çıktıya yazar
    (P0-5(b) — 'script bulunamadı' asla belirsiz kalmaz)."""
    skill, ad = skill_ad
    script_yolu = _script(skill, ad)
    if not os.path.isfile(script_yolu):
        denenen = _script_denenen(skill, ad)
        return False, None, "denenen yollar:\n" + "\n".join(f"      - {y}" for y in denenen)
    komut = [sys.executable, script_yolu] + list(arglar)
    try:
        p = subprocess.run(komut, cwd=kok, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
    except Exception as e:  # alt süreç hiç başlatılamadı → engel say
        return True, 1, "[teslim_paketi] alt süreç başlatılamadı: %s" % e
    return True, p.returncode, (p.stdout or "") + (p.stderr or "")


def _alt_cikti_yaz(cikti):
    """Alt script çıktısını tek raporun içine girintili gömer."""
    icerik = (cikti or "").rstrip("\n")
    if not icerik.strip():
        print("    | (çıktı yok)")
        return
    for satir in icerik.split("\n"):
        print("    | " + satir)


def _bolum(baslik):
    print()
    print(ALT)
    print(baslik)
    print(ALT)


def _sha256_dosya(yol):
    h = hashlib.sha256()
    try:
        with open(yol, "rb") as f:
            for blok in iter(lambda: f.read(65536), b""):
                h.update(blok)
    except OSError:
        return None
    return h.hexdigest()


# ════════════════════════════════════════════════════════════════════════════
# v0.5.8.4 — 372 Torbalı saha derslerinin mekanik karşılığı (GÖREV 1-6):
#   1) MEVCUT-UDF DEVRALMA: üretimden ÖNCE aday .udf aranır — çift-UDF tuzağı
#      (372: koşu kendi ürettiği ikinci .udf'i kendisi karantinaya almıştı).
#   2) MAKBUZ GARANTİSİ: try/finally — erken çıkışlar dahil HER başarısız yol
#      RED makbuzu düşürür (372: makbuz hiç üretilmedi, model zinciri atladı).
#   3) PROV-TAZELİK + otomatik mühür: mühürsüz teslim fiziksel imkânsız
#      (372: Stop hook 23 kez MÜHÜRSÜZ uyardı, model 0 kez uyguladı).
#   4) YEREL-DAMGA KAPISI: yerel-motor ürünü teslime giremez (A/B hükmü:
#      suçlu yerel motorun content.xml'i — stil tanımsız hvl-default).
#   5) ŞEKİL KAPISI: pageFormat 4 kenar 42.52 pt değilse udf_yaz'ın GERÇEK
#      yamasıyla düzeltilir (AB3 tanığı: yamalı dosya UYAP'ta açıldı) ve
#      mühür sha'sı GÜNCELLENİR; LineSpacing/11pt yalnız İSTİŞARİ.
#   6) TAZELİK BİLGİ KAPISI: tazelik_denetim.py advisory — BAYAT satırları
#      makbuza `tazelik_uyarilari` olarak geçer, kapı KAPATMAZ.
# ════════════════════════════════════════════════════════════════════════════

# GÖREV 2 — makbuz garantisi durum kaydı: _makbuz_yaz her yazımda işaretler;
# main()'in finally kolu, başarısız çıkışta hiç makbuz yazılmamışsa erken-RED
# makbuzu düşürür (zaman + sebep + argv).
# B-24 (v0.5.14) — `arg_ayristi`: makbuz garantisi ARGÜMANLAR AYRIŞTIKTAN
# sonra devreye girer. Eskiden argparse hatası (argümansız çağrı, geçersiz
# --taraf) bile CWD'de `_oa/defter/teslim-makbuz-RED.json` açıyordu: bir YAZIM
# HATASI dosya sistemini değiştiriyor ve orada SAHTE bir dava kökü işareti
# bırakıyordu (diğer scriptler `_oa`ya bakıp orayı dava kökü sanabilir).
# "RED bile damgalı makbuz keser" sözleşmesi KASITLIYDI ve KORUNUR — yalnız
# ERKEN ÇIKIŞ (kullanım hatası) ile GERÇEK RED birbirinden ayrılır.
_MAKBUZ_DURUM = {"yazildi": False, "kok": None, "sebep": None,
                 "arg_ayristi": False}

# 372 A/B hükmünün imzası: yerel motor <elements resolver="hvl-default"> yazar
# ama styles bloğunda name="hvl-default" STİL TANIMI yoktur → UYAP'ta açılmaz.
# (`<style\b` — `<styles>` etiketine YANLIŞ eşleşmez.)
_HVL_STIL_RE = re.compile(r'<style\b[^>]*name="hvl-default"')

# udf_yaz._KENAR_PT yüklenemezse yedek (tek kaynak udf_yaz'dır; bu yalnız
# fail-durumu yedeğidir — Yönetmelik No. 2646 m.8, 1,5 cm).
_KENAR_PT_YEDEK = "42.52"


def _argv_kok_tahmini(argv=None):
    """Erken-RED makbuzu için kök tahmini: argparse'a hiç ulaşılamamış olsa
    bile sys.argv'den `--kok` değerini söker; bulunamazsa '.' döner."""
    argv = list(sys.argv[1:] if argv is None else argv)
    for i, s in enumerate(argv):
        if s == "--kok" and i + 1 < len(argv):
            return argv[i + 1]
        if s.startswith("--kok="):
            return s.split("=", 1)[1]
    return "."


def _modul_yukle(skill, ad, takma):
    """Kardeş scripti importlib ile İN-PROCESS yükler (P0-4 ilkesi: kapı
    kapıyı subprocess ile çağırmaz). Yüklenemezse None (çağıran fail-closed
    karar verir)."""
    betik = _script(skill, ad)
    if not os.path.isfile(betik):
        return None
    try:
        spec = importlib.util.spec_from_file_location(takma, betik)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    except Exception as e:
        print("UYARI: %s import edilemedi (%s) — tam yol: %s" % (ad, e, betik))
        return None


def _muhur_modulu():
    return _modul_yukle("oa-kontrol", "muhur_yaz.py", "_oa_tp_muhur_yaz_inproc")


def _udf_yaz_modulu():
    return _modul_yukle("oa-dilekce", "udf_yaz.py", "_oa_tp_udf_yaz_inproc")


# v0.5.18 — udf_yaz.py IMPORT EDİLMEDEN satır satır okunur (yan etkisiz,
# yükleme hatasından bağımsız): sabitlenmiş udf-cli sürümü (Ajan B,
# `UDF_CLI_SURUM`) ve yazıcının udf-cli olup olmadığı (`UDF_CLI_PAKET`
# sabiti / `npx_ile_udf_uret` fonksiyonu) sütun-0 tanımlarından okunur.
_UDF_CLI_SURUM_RE = re.compile(r'^UDF_CLI_SURUM = "(\d+\.\d+\.\d+)"$')
_UDF_CLI_YAZICI_RE = re.compile(r"^(?:UDF_CLI_PAKET\s*=|def npx_ile_udf_uret\()")


def _udf_yaz_satirlari():
    """Çözülen udf_yaz.py'nin satırları; bulunamaz/okunamazsa None."""
    try:
        with open(_script("oa-dilekce", "udf_yaz.py"), encoding="utf-8",
                  errors="replace") as f:
            return f.read().splitlines()
    except OSError:
        return None


def _udf_cli_surumu():
    """udf_yaz.py'de sabitlenmiş udf-cli sürümü ('0.5.6' gibi) ya da None."""
    for satir in _udf_yaz_satirlari() or ():
        m = _UDF_CLI_SURUM_RE.match(satir)
        if m:
            return m.group(1)
    return None


def _udf_cli_paket_metni():
    """Kullanıcı mesajı için paket adı. Sürüm okunamazsa @latest'e DÜŞÜLMEZ
    (sabitlenmemiş sürüm UYAP'ta açılmayan UDF riskidir) — sabitin yeri
    gösterilir."""
    surum = _udf_cli_surumu()
    return ("udf-cli@" + surum) if surum else "udf-cli@<udf_yaz.py UDF_CLI_SURUM>"


def _udf_yazici_udf_cli_mi():
    """v0.5.18 — zincirin UDF yazıcısı udf-cli (npx; ağ + oturum) mi?
    MEKANİK: udf_yaz.py'de sütun-0 `UDF_CLI_PAKET =` tanımı ya da `def
    npx_ile_udf_uret(` varsa EVET. Dosya bulunamaz/okunamazsa yazıcı
    BİLİNMİYORDUR → fail-closed: udf-cli VARSAYILIR (Layer 0 koşar)."""
    satirlar = _udf_yaz_satirlari()
    if satirlar is None:
        return True
    return any(_UDF_CLI_YAZICI_RE.match(s) for s in satirlar)


def _layer0_tetigi(a):
    """v0.5.18 — (c) Layer 0 neden koşuyor? None (koşmaz — eski davranış) |
    'dis-arac' | 'udf-cli' | 'dis-arac+udf-cli'. UDF teslimi (--udf-yok
    yok) + udf-cli yazıcısı = dış araç çağrısı (anayasa m.10)."""
    tetik = []
    if a.dis_arac:
        tetik.append("dis-arac")
    if not a.udf_yok and _udf_yazici_udf_cli_mi():
        tetik.append("udf-cli")
    return "+".join(tetik) or None


def _udf_content_xml(yol):
    """UDF zip'inden content.xml metnini döndürür; açılamazsa/yoksa None."""
    try:
        with zipfile.ZipFile(yol) as z:
            if "content.xml" not in z.namelist():
                return None
            return z.read("content.xml").decode("utf-8", "replace")
    except Exception:
        return None


def _udf_hafif_gecerli_mi(yol):
    """GÖREV 1 — hafif geçerlilik süzgeci: (gecerli, sebep).
    zip açılıyor + content.xml var + styles içinde name="hvl-default" STİL
    TANIMI var. Stil tanımı yoksa bu, 372 A/B testinin akladığı zip/yama
    değil, SUÇLU bulunan yerel-motor content.xml imzasıdır."""
    xml = _udf_content_xml(yol)
    if xml is None:
        return False, "zip açılamadı ya da content.xml yok"
    if not _HVL_STIL_RE.search(xml):
        return False, ('styles içinde name="hvl-default" stil tanımı YOK — '
                       "elle-üretim imzası (372: bu dosyalar UYAP'ta açılmıyor)")
    return True, "hafif geçerlilik geçti"


def _udf_adaylari(taslak, kok):
    """GÖREV 1 — üretimden ÖNCE devralınabilir .udf adayları, SABİT sırayla:
      (1) <taslak-kök>.udf   (2) <taslak>.udf
      (3) _oa/cikti altında taslakla aynı kök-adlı .udf'ler (alt klasörler
          dahil — Ş9 alt-klasör körlüğü dersi burada da geçerli)."""
    adaylar = []
    for y in (os.path.splitext(taslak)[0] + ".udf", taslak + ".udf"):
        y = os.path.abspath(y)
        if os.path.isfile(y) and y not in adaylar:
            adaylar.append(y)
    kok_ad = os.path.basename(taslak).split(".")[0]
    cikti_dizin = os.path.join(kok, "_oa", "cikti")
    if os.path.isdir(cikti_dizin):
        for dizin, _altlar, adlar in os.walk(cikti_dizin):
            for ad in sorted(adlar):
                if not ad.lower().endswith(".udf"):
                    continue
                if ad.split(".")[0] != kok_ad:
                    continue
                y = os.path.abspath(os.path.join(dizin, ad))
                if os.path.isfile(y) and y not in adaylar:
                    adaylar.append(y)
    return adaylar


def _karantinaya_tasi(kok, yol):
    """GÖREV 1 — geçersiz adayı _oa/arsiv-yerel/gecersiz-elle-udf/ altına
    zaman damgalı adla taşır (SİLMEZ — kayıpsızlık invaryantı); yanındaki
    .prov.json varsa çifti ayırmadan birlikte taşır. Hedef yolu döndürür."""
    hedef_dizin = os.path.join(kok, "_oa", "arsiv-yerel", "gecersiz-elle-udf")
    os.makedirs(hedef_dizin, exist_ok=True)
    damga = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    hedef = os.path.join(hedef_dizin, "%s-%s" % (damga, os.path.basename(yol)))
    shutil.move(yol, hedef)
    prov = yol + ".prov.json"
    if os.path.isfile(prov):
        shutil.move(prov, hedef + ".prov.json")
    return hedef


def _kenarlar_uygun_mu(xml, kenar_pt):
    """GÖREV 5 — content.xml pageFormat'ında DÖRT kenar da kenar_pt mi?"""
    m = re.search(r"<pageFormat[^>]*>", xml or "")
    if not m:
        return False
    etiket = m.group(0)
    for ad in ("leftMargin", "rightMargin", "topMargin", "bottomMargin"):
        deger = re.search(ad + r'="([0-9.]+)"', etiket)
        if not deger or deger.group(1) != kenar_pt:
            return False
    return True


def _sekil_istisari_uyarilar(xml):
    """GÖREV 5 (istişari kol) — KAPI KAPATMAZ, yalnız satır basılır:
    gövdede LineSpacing="0.50" (1,5 satır) yaygınlığı + link için 11pt imzası
    (372 saha standardı). Sert ölçüt DEĞİLDİR — v0.5.5 dersi: yanlış katmanı
    sertleştirme."""
    uyarilar = []
    p_toplam = xml.count("<paragraph")
    p_15 = xml.count('LineSpacing="0.50"')
    if p_toplam and p_15 * 2 < p_toplam:
        uyarilar.append('gövdede LineSpacing="0.50" (1,5 satır) yaygın değil '
                        "(%d/%d paragraf) — şekil standardı v2 önerisi"
                        % (p_15, p_toplam))
    if "http" in xml and 'size="11"' not in xml:
        uyarilar.append('bağlantı (link) metni için 11pt (size="11") imzası '
                        "görünmüyor — saha standardı önerisi")
    return uyarilar


def _tazelik_uyarilari_topla(kok):
    """GÖREV 6 — tazelik_denetim.py --json advisory koşusu: BAYAT/EKSİK
    satırları liste olarak döner (makbuza `tazelik_uyarilari` girer), HİÇBİR
    koşulda bloklamaz. Script yok / çıktı çözülemedi → None (sessiz varsayım
    yok; alan makbuzda None kalır)."""
    bulundu, rc, cikti = _kos(("oa-kontrol", "tazelik_denetim.py"),
                              ["--kok", kok, "--json"], kok)
    if not bulundu or rc is None:
        return None
    try:
        satir = next(s for s in (cikti or "").splitlines()
                     if s.strip().startswith("{"))
        rapor = json.loads(satir)
    except Exception:
        return None
    uyarilar = []
    _t = _tek_satir_konsol
    for b in rapor.get("bayat") or []:
        uyarilar.append("BAYAT: %s — kaynağı %s üretiminden sonra değişti "
                        "(%s → %s); delta geçişi gerek"
                        % (_t(b.get("urun")), _t(b.get("kaynak")),
                           _t(b.get("beyan")), _t(b.get("simdiki"))))
    for e in rapor.get("eksik") or []:
        uyarilar.append("EKSİK-KAYNAK: %s — beyan edilen %s bulunamadı/kök dışında"
                        % (_t(e.get("urun")), _t(e.get("kaynak"))))
    # v0.5.18 (B-1b) — JSON ürünlerinin iki dürüst hâli de makbuza girer:
    # okunamayan denetim 'temiz' sayılmaz; `_oa` dışı girdi denetim dışıdır.
    for o in rapor.get("okunamayan") or []:
        uyarilar.append("OKUNAMADI: %s — %s; tazelik hükmü verilemez (temiz SAYILMAZ)"
                        % (_t(o.get("urun")), _t(o.get("hata"))))
    for d in rapor.get("denetim_disi") or []:
        uyarilar.append("DENETİM-DIŞI: %s — %s (kaynak beyanı boş; temiz SAYILMAZ)"
                        % (_t(d.get("urun")), _t(d.get("not"))))
    return uyarilar


def _tek_satir_konsol(deger):
    """Ö-3 (makbuz ikizi): motor/model yazımı alanı konsol ve makbuz satırına güvenle indirger —
    satır sonu ve denetim karakterleri boşluğa, `⟦⟧` damga taklidi düz parantezlere. Makbuz JSON'u
    zaten güvenliydi; konsol satırı sahte satır üretebiliyordu."""
    s = "" if deger is None else str(deger)
    s = "".join(" " if (ch.isspace() or ord(ch) < 32 or ord(ch) == 127) else ch for ch in s)
    return " ".join(s.replace("⟦", "[").replace("⟧", "]").split())


def _graf_kapisi_advisory(kok):
    """B-5 (v0.5.18) — K2 GRAF KAPISI sorusu teslim zincirinde YENİDEN
    sorulur; ADVISORY (avukat kararı 2026-10-07: çevrimli/şema hatalı/çökmüş
    ya da OKUNAMAYAN graf denetimi teslimi DURDURMAZ, makbuz ve raporda
    GÖRÜNÜR; karar avukatın). NEDEN VAR: K2 yalnız `--isle` anında
    soruluyordu; adım-1 kapandıktan SONRA çevrim doğan graf teslimde yeşil
    kalıyordu. Soru `pipeline_kayit._graf_kapisi_sorunu` ile AYNI fonksiyondan
    (in-process, S6 imzası) sorulur — ikinci bir kural kümesi İCAT EDİLMEZ.
    Döner: {durum: sorun|acik|denetlenemedi, mesaj, denetim_json_sayisi}.
    `acik` + 0 denetim = «kapı sorulmadı» (temiz İDDİASI yok)."""
    pk = _pipeline_kayit_modulu()
    if pk is None or not callable(getattr(pk, "_graf_kapisi_sorunu", None)):
        return {"durum": "denetlenemedi",
                "mesaj": "pipeline_kayit.py yüklenemedi — graf kapısı sorulamadı "
                         "(denetlenemeyen kapı temiz SAYILMAZ)",
                "denetim_json_sayisi": None}
    try:
        sorun = pk._graf_kapisi_sorunu(kok)
        sayac = getattr(pk, "_denetim_jsonlari", None)
        n = len(sayac(kok, "grafik_denetim")) if callable(sayac) else None
    except Exception as e:
        return {"durum": "denetlenemedi",
                "mesaj": ("graf kapısı sorgusu çöktü (%r) — temiz SAYILMAZ" % (e,))[:240],
                "denetim_json_sayisi": None}
    if sorun:
        return {"durum": "sorun", "mesaj": sorun, "denetim_json_sayisi": n}
    if not n:
        return {"durum": "acik",
                "mesaj": "graf denetim JSON'u (arac=grafik_denetim) yok — kapı sorulmadı "
                         "(K2 sözleşmesi: dosya yoksa RET değil; grafik_denetim.py bu kökte "
                         "koşmamış olabilir — temiz iddiası DEĞİLDİR)",
                "denetim_json_sayisi": 0}
    return {"durum": "acik", "mesaj": None, "denetim_json_sayisi": n}


_GIZLI_TALIMAT_IFSA_MOD = None


def _gizli_talimat_ifsa_modulu():
    """oa-ingest/gizli_talimat_ifsa.py — ifşa durumunun TEK kaynağı (in-process; alt süreç yok)."""
    global _GIZLI_TALIMAT_IFSA_MOD
    if _GIZLI_TALIMAT_IFSA_MOD is not None:
        return _GIZLI_TALIMAT_IFSA_MOD
    betik = _script("oa-ingest", "gizli_talimat_ifsa.py")
    if not os.path.isfile(betik):
        return None
    try:
        spec = importlib.util.spec_from_file_location("_oa_teslim_paketi_gizli_talimat_ifsa", betik)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except Exception:
        return None
    _GIZLI_TALIMAT_IFSA_MOD = mod
    return mod


def _ifsa_durumu(kok, taslak):
    """v0.5.18 Faz B — makbuz satırı: taslaktaki ifşa bölümünün durumu {durum, seviye, satir}
    (motorun TEK kaynağından). ADVISORY — teslimi DURDURMAZ (Ruling 11); zaman damgası taşımaz
    (makbuz determinizmi). Okunamayan/yüklenemeyen hâl temiz SAYILMAZ."""
    mod = _gizli_talimat_ifsa_modulu()
    if mod is None:
        return {"durum": "denetlenemedi", "seviye": "UYARI", "kunye_sha8": None,
                "satir": "ifşa motoru yüklenemedi — ifşa durumu denetlenemedi, temiz SAYILMAZ"}
    try:
        with open(taslak, encoding="utf-8", errors="replace") as f:
            metin = f.read()
        sonuc = mod.ifsa_uret(kok)
        d = mod.taslak_ifsa_durumu(metin, sonuc, mod.atlama_durumu(kok, sonuc))
        # Hangi künyeden üretildiği izlenebilsin (makbuz okuyucusu bayat künyeyi ayırt eder).
        d["kunye_sha8"] = next((k.get("sha8") for k in sonuc.get("kaynaklar") or []
                                if isinstance(k, dict) and k.get("rol") == "kunye"), None)
        return d
    except Exception as e:
        return {"durum": "denetlenemedi", "seviye": "UYARI", "kunye_sha8": None,
                "satir": "ifşa durumu denetlenemedi (%s) — temiz SAYILMAZ" % type(e).__name__}


def _udf_dogrulanmadi_isareti(udf_yolu):
    """v0.5.18 (Fable denetimi T2) — `<udf>.DOGRULANMADI` işareti varsa yolunu döndürür.
    udf_yaz, resmî okuyucu (udf2md) dosyayı doğrulayamayınca bu işareti bırakır. Teslim
    DURMAZ (karar avukatın); ama makbuz ve sonuç satırı bunu taşır — belirsizlik iç içe bir
    satırda kalmasın."""
    if not udf_yolu:
        return None
    isaret = udf_yolu + ".DOGRULANMADI"
    return isaret if os.path.isfile(isaret) else None


def _teslime_hazir_satiri(udf_isaret, bekleyen=0):
    """Başarı sonuç satırı: doğrulanamayan UDF ve avukat kararı bekleyen kalemler varsa
    NİTELENİR (teslimi durdurmaz; karar avukatın). `bekleyen` None: liste OKUNAMADI —
    satır bunu söyler ([ak] bölümü "'yok' SAYILMAZ" derken sonuç satırı düz kalmasın)."""
    satir = "SONUÇ: TESLİME HAZIR"
    if udf_isaret:
        satir += (" — ⚠ UDF resmî okuyucuyla DOĞRULANAMADI: UYAP Doküman "
                  "Editörü'nde açıp görsel teyit etmeden yüklemeyin (işaret: %s)"
                  % os.path.basename(udf_isaret))
    if bekleyen is None:
        satir += (" — ⚠ avukat kararı bekleyen kalemler DENETLENEMEDİ ('yok' sayılmaz; "
                  "DURUM.md «Avukat Kararı Bekleyen»e bakın)")
    elif bekleyen:
        satir += (" — ⚠ %d kalem avukat kararı bekliyor (DURUM.md «Avukat Kararı Bekleyen»; "
                  "karar avukatın)" % bekleyen)
    return satir


def _avukat_karari_bekleyen_alani(kok):
    """v0.5.18 (saha testleri — anayasa m.9): avukatın kararını bekleyen kalemler (model
    şerhleri, BİLGİ-EKSİK çatallar, özne soruları) teslim makbuzunda ve sonuç satırında
    görünür. Kaynak tek: pipeline_kayit.avukat_karari_bekleyen_kalemleri (DURUM.md ile
    aynı liste). Makbuza yalnız ETİKET girer (' — ' sonrası serbest metin girmez: makbuzun
    40-UYAP kopyası dışa giden dizindedir). Teslimi DURDURMAZ. Asla fırlatmaz."""
    pk = _pipeline_kayit_modulu()
    if pk is None or not hasattr(pk, "avukat_karari_bekleyen_kalemleri"):
        return {"sayi": None, "kalemler": [], "durum": "denetlenemedi"}
    try:
        kalemler = pk.avukat_karari_bekleyen_kalemleri(kok) or []
    except Exception as e:  # noqa: BLE001 — denetlenemeyen liste "boş" sayılmaz
        return {"sayi": None, "kalemler": [], "durum": "denetlenemedi", "hata": repr(e)[:120]}
    etiketler = [str(k).split(" — ", 1)[0] for k in kalemler]
    return {"sayi": len(etiketler), "kalemler": etiketler, "durum": "ok"}


def _tazelik_bolumu_yazdir(tazelik_uyarilari):
    """GÖREV 6 bölümü. None = denetim hiç koşamadı → GÖRÜNÜR satır (Fable denetimi T4: konsolda
    'temiz' ile ayırt edilemiyordu); boş liste = temiz → sessiz (gürültü yok)."""
    if tazelik_uyarilari is None:
        _bolum("[i] TAZELİK BİLGİ KAPISI — advisory (tazelik_denetim.py; BLOK DEĞİL)")
        print("    [ADVISORY] tazelik: DENETLENEMEDİ — tazelik_denetim.py koşamadı ya da çıktısı "
              "çözülemedi; zincir tazeliği temiz SAYILMAZ (makbuzda alan None).")
        return
    if tazelik_uyarilari:
        _bolum("[i] TAZELİK BİLGİ KAPISI — advisory (tazelik_denetim.py; BLOK DEĞİL)")
        for uyari in tazelik_uyarilari:
            print("    [UYARI-BİLGİ] %s" % uyari)
        print("    [BILGI] bu satırlar makbuza `tazelik_uyarilari` olarak geçti; "
              "kapı kapatmaz (amaç çizgisi: görünürlük).")


def _graf_kapisi_yazdir(gk, onek="    [ADVISORY] graf kapısı"):
    """Tek satır görünürlük — kapı DEĞİL."""
    if gk["durum"] == "sorun":
        print("%s: %s — teslimi DURDURMAZ (avukat kararı); grafı düzelt ya da bilinçli "
              "teslim et." % (onek, gk["mesaj"]))
    elif gk["durum"] == "denetlenemedi":
        print("%s: DENETLENEMEDİ — %s" % (onek, gk["mesaj"]))
    elif gk.get("mesaj"):
        print("%s: %s" % (onek, gk["mesaj"]))
    else:
        print("%s: açık (%s graf denetimi; çevrim/şema hatası/çökme yok)."
              % (onek, gk.get("denetim_json_sayisi")))


def _udf_imzali_mi(yol):
    """B5b — UDF zip'inde e-imza girdisi (sign.sgn) var mı? muhur_yaz.
    sign_sgn_var_mi ile aynı kural — burada YEREL kopya tutulur çünkü bu
    tespit prov-tazelik kapısının ÖN sorusudur ve kardeş modülün yüklenip
    yüklenemediğine bağlı kalamaz ('opsiyonel yeni bayraklara güvenme' notu).
    Zip değilse/açılamazsa False (imzasız sayılır; tespit engel değildir)."""
    try:
        with zipfile.ZipFile(yol) as z:
            return any(ad.rsplit("/", 1)[-1].lower() == "sign.sgn"
                       for ad in z.namelist())
    except Exception:
        return False


def _goreli_guvenli(kok, yol):
    """Defter satırları için köke-göreli yol (sabit-yol sızıntı dersi);
    farklı sürücüdeyse yalnız dosya adı."""
    try:
        return os.path.relpath(yol, kok).replace("\\", "/")
    except ValueError:
        return os.path.basename(yol)


def _halusinasyon_kapisi(kok):
    """(c2) kapısı (v0.5.18). Döner: (makbuz durumu OK|BLOK|ATLA|BILGI, makbuz
    alanı). Hüküm pipeline_kayit.halusinasyon_kapisi_durumu'ndan gelir — adım-8
    kapısıyla aynı fonksiyon; burada ikinci bir kural tutulmaz. Sıra (d) ile
    AYNIDIR: önce defter sorulur — defter yoksa kapı SORULMAZ (BİLGİ; modül
    bulunamasa da). Defter varken kardeş modül yüklenemez/çökerse ATLA (çağıran
    fail-closed kapatır)."""
    defter = _defter_var_mi(kok)
    pk = _pipeline_kayit_modulu()
    h, hata = None, None
    if pk is not None and hasattr(pk, "halusinasyon_kapisi_durumu"):
        try:
            h = pk.halusinasyon_kapisi_durumu(kok)
        except Exception as e:  # noqa: BLE001 — denetlenemeyen kapı açık sayılmaz
            hata = repr(e)[:120]
    if not defter:
        # Bilgi amaçlı: modül varsa eksik motorlar yine görünür (kapı kapatmaz).
        return "BILGI", {"durum": "defter-yok", "eksik": list(h["eksik"]) if h else None}
    if h is None:
        alan = {"durum": "denetlenemedi", "eksik": None}
        if hata:
            alan["hata"] = hata
        return "ATLA", alan
    alan = {"durum": h["durum"], "eksik": list(h["eksik"])}
    if h["durum"] == "tamam":
        return "OK", alan
    if h["durum"] == "serh":
        alan["serh_metni"] = h.get("serh_metni")
        alan["serh_gerekce"] = h.get("serh_gerekce")
        return "OK", alan
    alan["mesaj"] = h.get("mesaj")
    return "BLOK", alan


def _istisna_kaydi_dus(kok, tur, ilgili, gerekce, onay="otomatik-kural"):
    """Ortak istisna defteri (append-only, birden çok araç yazar):
    _oa/defter/istisna-kayitlari.jsonl — şema: {zaman, tur, ilgili, gerekce,
    onay, imza}. Best-effort: ASLA fırlatmaz/bloklamaz (hook felsefesi)."""
    try:
        defter = os.path.join(kok, "_oa", "defter", "istisna-kayitlari.jsonl")
        os.makedirs(os.path.dirname(defter), exist_ok=True)
        satir = {
            "zaman": datetime.datetime.now().isoformat(timespec="seconds"),
            "tur": tur, "ilgili": ilgili, "gerekce": gerekce,
            "onay": onay, "imza": "teslim_paketi/%s" % OA_SURUM,
        }
        with open(defter, "a", encoding="utf-8") as f:
            f.write(json.dumps(satir, ensure_ascii=False) + "\n")
    except Exception:
        pass


# ════════════════════════════════════════════════════════════════════════════
# A2 (v0.5.9 ÇIKTI ŞEMASI) — 40-UYAP dış-çıktı dizini kurucusu:
# YEŞİL makbuz kesilen her koşuda dava kökünde muhatap-nötr dış-çıktı dizini
# `40-UYAP/` doğar; nihai teslim ürünleri (UDF + varsa aynı kök-adlı PDF/DOCX)
# KOPYALANIR (taşıma DEĞİL — tek-nüsha ilkesi: asıl `_oa/cikti`de, mührünün
# (.prov.json) yanında kalır) ve makbuzun damgalı bir KOPYASI
# (`teslim-makbuz-KOPYA.json`, `_damga` alanıyla) yazılır. SEMBOLİK LİNK
# YASAK — Windows'ta güvenilmez; kopya zip ile taşınabilir. Bu adım ADVISORY
# doğar: kopyalama HATASI teslimi KIRMAZ (görünür uyarı; exit DEĞİŞMEZ);
# makbuz RED iken / hiç yokken 40-UYAP ÜRETİLMEZ. Doktrin:
# oa-kontrol/references/cikti-semasi.md (kapıya terfi yolu dahil).
# ════════════════════════════════════════════════════════════════════════════

UYAP_DIZIN_ADI = "40-UYAP"
UYAP_MAKBUZ_KOPYA_AD = "teslim-makbuz-KOPYA.json"
UYAP_KOPYA_DAMGA = "KOPYA — asil: _oa/defter/teslim-makbuz.json"


# v0.5.13 — DAHİLİ BELGE FİLİGRANI (pratikçi heyeti tez 4 daraltması):
# celse kartı / cephanelik gibi İÇ ANALİZ belgeleri müvekkilin en zehirli
# evrakıdır; tek yanlış ek telafisiz ifşadır. Filigran taşıyan hiçbir dosya
# dış-çıktı ürünü olarak kopyalanamaz.
DAHILI_FILIGRAN_DESENI = re.compile(
    r"DAHİL[İI]\s*[—\-–]\s*DOSYAYA\s+EKLENMEZ|UYAP'?A\s+YÜKLENMEZ", re.I)


def _dahili_belge_mi(yol, oku_bayt=2048):
    """Dosyanın başında dahili filigranı var mı? METİN dosyaları taranır;
    ikili ürünler (.udf/.pdf/.docx) filigran taşımaz → False.
    Okunamayan dosya GÜVENLİ TARAFA düşer (True = dışa çıkarma).
    ASLA fırlatmaz."""
    try:
        if str(yol).lower().endswith((".udf", ".pdf", ".docx", ".png", ".jpg",
                                      ".jpeg", ".tif", ".tiff", ".zip")):
            return False
        with open(yol, encoding="utf-8", errors="replace") as f:
            return bool(DAHILI_FILIGRAN_DESENI.search(f.read(oku_bayt)))
    except Exception:
        return True


def _uyap_urunler(taslak, udf_cikti, udf_uretildi):
    """A2 — 40-UYAP'a kopyalanacak nihai teslim ürünleri, SABİT sırayla:
    teslim edilen UDF + (varsa) onunla AYNI kök-adlı .pdf/.docx dosyaları
    (UDF'in dizini + taslağın dizini taranır; kök-ad kuralı `_udf_adaylari`
    ile aynı: `ad.split(".")[0]`). Ürün yoksa (--udf-yok) boş liste."""
    urunler = []
    if not udf_uretildi or not os.path.isfile(udf_cikti):
        return urunler
    urunler.append(os.path.abspath(udf_cikti))
    # v0.5.13 — DAHİLİ SIZINTI KAPISI: celse kartı/cephanelik gibi iç analiz
    # belgeleri dış-çıktı ürünü OLAMAZ (bkz. _dahili_belge_mi).
    kok_ad = os.path.basename(udf_cikti).split(".")[0]
    dizinler = []
    for d in (os.path.dirname(os.path.abspath(udf_cikti)),
              os.path.dirname(os.path.abspath(taslak))):
        if d not in dizinler:
            dizinler.append(d)
    for dizin in dizinler:
        try:
            adlar = sorted(os.listdir(dizin))
        except OSError:
            continue
        for ad in adlar:
            if ad.split(".")[0] != kok_ad:
                continue
            if not ad.lower().endswith((".pdf", ".docx")):
                continue
            y = os.path.abspath(os.path.join(dizin, ad))
            if os.path.isfile(y) and y not in urunler and not _dahili_belge_mi(y):
                urunler.append(y)
    return urunler


def _uyap_disa_kopya(kok, taslak, udf_cikti, udf_uretildi):
    """A2 — 40-UYAP dizinini kurar ve ürün KOPYALARINI düşürür (asıllara
    DOKUNULMAZ — tek-nüsha ilkesi). Döndürür:
      (uyap_kopya, urun_kopyalari, uyarilar)
      - uyap_kopya    : makbuzun `uyap_kopya` alanı — makbuz-kopyasının köke-
                        göreli yolu ("40-UYAP/teslim-makbuz-KOPYA.json") |
                        dizin kurulamadıysa None
      - urun_kopyalari: kopyalanan ürünlerin köke-göreli yolları
      - uyarilar      : advisory uyarı satırları (exit'e ASLA dokunmaz)
    HİÇBİR hata fırlatmaz — bu adım kapı DEĞİLDİR (advisory doğuş)."""
    uyarilar = []
    urun_kopyalari = []
    hedef_dizin = os.path.join(kok, UYAP_DIZIN_ADI)
    try:
        os.makedirs(hedef_dizin, exist_ok=True)
    except Exception as e:
        uyarilar.append(
            "%s dizini KURULAMADI (%r) — teslim GEÇERLİ (asıl makbuz: "
            "_oa/defter/teslim-makbuz.json); dış-çıktı kopyasını elle al."
            % (UYAP_DIZIN_ADI, e))
        return None, urun_kopyalari, uyarilar
    for kaynak in _uyap_urunler(taslak, udf_cikti, udf_uretildi):
        # v0.5.10 — kopya adı normalize: 'x.md.udf' sınıfı çift-uzantı soyulur
        # (307 kozmetik kusuru; udf_yaz._cikti_adi_normalize ile aynı kural).
        hedef_ad = os.path.basename(kaynak)
        taban, uzanti = os.path.splitext(hedef_ad)
        if uzanti.lower() == ".udf":
            kok2, ara = os.path.splitext(taban)
            if kok2 and ara.lower() in (".md", ".markdown", ".txt",
                                        ".html", ".htm", ".docx"):
                hedef_ad = kok2 + ".udf"
        hedef = os.path.join(hedef_dizin, hedef_ad)
        try:
            shutil.copy2(kaynak, hedef)
            urun_kopyalari.append(_goreli_guvenli(kok, hedef))
            # v0.5.10 — mühür kopyayla BİRLİKTE gider: prov'suz kopya, bir
            # sonraki koşuda FİLO-TAZELİK kapısında haklı olarak takılırdı.
            prov = kaynak + ".prov.json"
            if os.path.isfile(prov):
                try:
                    shutil.copy2(prov, hedef + ".prov.json")
                except Exception as e:
                    uyarilar.append(
                        "%s mühür kopyası YAZILAMADI: %s (%r) — ürün kopyası "
                        "yerinde; mühürü elle kopyala."
                        % (UYAP_DIZIN_ADI, _goreli_guvenli(kok, prov), e))
        except Exception as e:
            uyarilar.append(
                "%s ürün kopyası YAZILAMADI: %s (%r) — asıl yerinde duruyor; "
                "teslim GEÇERLİ." % (UYAP_DIZIN_ADI,
                                     _goreli_guvenli(kok, kaynak), e))
    return (UYAP_DIZIN_ADI + "/" + UYAP_MAKBUZ_KOPYA_AD,
            urun_kopyalari, uyarilar)


# ═══════════ v0.5.10 — FİLO TAZELİĞİ (307 karnesi K1+K2 kilidi) ═══════════
# 307 saha kanıtı: yeşil makbuz yalnız SEÇİLİ adayı denetledi/kapsadı; dava
# kökündeki resmî adlı UDF makbuz kapsamına hiç girmedi (K2) ve makbuzdan
# sonra mühür dışında değişti (K1). v0.5.10 sözleşmesi: teslim zinciri dava
# kökü + 40-UYAP'taki TÜM teslim-sınıfı .udf'leri mühür-tazelik denetiminden
# geçirir (mühürsüz/bayat → RED) ve TAMAMINI makbuza yazar. `_oa/` altı
# çalışma nüshaları filo DIŞIDIR (onların denetçisi seçili-aday hattıdır).

# B-14 (v0.5.14) — TESLİM SINIFI UZANTILARI TEK SABİTTEN TÜRER.
# `_uyap_urunler` UDF'in yanında aynı kök-adlı `.pdf`/`.docx`'i de NİHAİ
# TESLİM ÜRÜNÜ sayıp 40-UYAP'a kopyalıyordu, ama hiçbir mühür/tazelik
# taraması `.udf` dışına bakmıyordu — makbuz sonrası değişiklik penceresi bir
# uzantı için tamamen AÇIK kalıyordu (v0.5.10'un kapattığını iddia ettiği
# pencere). sha karşılaştırması uzantıdan BAĞIMSIZDIR.
TESLIM_SINIFI_UZANTILAR = (".udf", ".pdf", ".docx")


def _teslim_sinifi_udf_listesi(kok, uzantilar=TESLIM_SINIFI_UZANTILAR):
    """Dava kökü (maxdepth 1) + 40-UYAP/40-uyap altındaki teslim-sınıfı
    dosyalar — sıralı, tekilleştirilmiş mutlak yollar. Asla fırlatmaz."""
    bulunan = []
    dizinler = [kok,
                os.path.join(kok, UYAP_DIZIN_ADI),
                os.path.join(kok, UYAP_DIZIN_ADI.lower())]
    gorulen = set()
    for d in dizinler:
        try:
            girdiler = sorted(os.scandir(d), key=lambda g: g.name.lower())
        except OSError:
            continue
        for g in girdiler:
            try:
                if not g.is_file() or not g.name.lower().endswith(uzantilar):
                    continue
                anahtar = os.path.normcase(os.path.abspath(g.path))
                if anahtar in gorulen:
                    continue
                gorulen.add(anahtar)
                bulunan.append(os.path.abspath(g.path))
            except OSError:
                continue
    return bulunan


def _filo_tazelik_denetimi(kok, haric=()):
    """K1+K2 çekirdeği: filodaki her teslim-sınıfı ürün için mühür-tazelik
    hükmü (v0.5.14/B-14: `.udf` + `.pdf` + `.docx`).
    Döner: (sorunlar, uyarilar, kayitlar)
      sorunlar : RED-sınıfı satırlar — yanlış-BLOK İMKÂNSIZ olan sınıflar:
                 (a) .prov.json'u OLAN dosyada bayat/okunamaz/SHA'SIZ mühür
                     (mühürlü dosya KESİN bizim ürünümüzdür — 307-K1),
                 (b) 40-UYAP içinde mühürsüz .udf (o dizini yalnız biz kurarız).
      uyarilar : advisory — (i) dava kökünde mühürsüz .udf (UYAP kaynak evrakı
                 OLABİLİR; karşı tarafın dilekçesini RED'lemek yanlış-BLOK
                 olur — amaç çizgisi: kapı muhakemeyi engellemez),
                 (ii) mühürsüz .pdf/.docx (nerede olursa olsun): 40-UYAP'a
                 kopyalanan PDF/DOCX yoldaşları TANIM GEREĞİ mühürsüzdür
                 (yalnız UDF mühürlenir) — bunları RED saymak HER yeşil
                 teslimi bir sonraki koşuda kırardı.
      kayitlar : makbuza girecek TAM kapsam (K2) — [{dosya, sha12, muhur}]
                 muhur ∈ taze | turev (imzalı) | bayat | shasiz | yok | okunamadi
    İmzalı (sign.sgn) dosyada sha uyuşmazlığı TÜREV'dir, sorun değildir
    (B5b simetrisi) — yalnız `.udf` için sorulur (e-imza kabı UDF'tir).
    Asla fırlatmaz."""
    sorunlar, uyarilar, kayitlar = [], [], []
    haric_norm = {os.path.normcase(os.path.abspath(h)) for h in haric if h}
    uyap_on_ek = os.path.normcase(
        os.path.abspath(os.path.join(kok, UYAP_DIZIN_ADI)))
    for yol in _teslim_sinifi_udf_listesi(kok):
        if os.path.normcase(yol) in haric_norm:
            continue
        goreli = _goreli_guvenli(kok, yol)
        uyapta = os.path.normcase(yol).startswith(uyap_on_ek)
        try:
            guncel = _sha256_dosya(yol)
        except Exception:
            guncel = None
        udf_mu = yol.lower().endswith(".udf")
        kayit = {"dosya": goreli, "sha12": (guncel or "?")[:12], "muhur": "yok"}
        prov_yolu = yol + ".prov.json"
        if not os.path.isfile(prov_yolu):
            kayitlar.append(kayit)
            if uyapta and udf_mu:
                sorunlar.append(
                    "MÜHÜRSÜZ %s ürünü: %s — o dizine yalnız teslim zinciri "
                    "yazar; mühürsüz ürünle teslim YOK (v0.5.10)."
                    % (UYAP_DIZIN_ADI, goreli))
            elif udf_mu:
                uyarilar.append(
                    "kökte mühürsüz .udf: %s — bizim ürünümüzse yeniden üret "
                    "(udf_yaz mührü atomik basar); UYAP kaynak evrakıysa "
                    "dokunma (advisory — kapı kapatmaz)." % goreli)
            else:
                # B-14: mühürsüz .pdf/.docx advisory'dir (yeşil yolun kendi
                # 40-UYAP kopyaları mühürsüz doğar; RED etmek yanlış-BLOK olur).
                uyarilar.append(
                    "mühürsüz teslim-sınıfı dosya: %s — makbuz sonrası "
                    "değişikliği MEKANİK olarak saptanamaz; bizim ürünümüzse "
                    "muhur_yaz.py ile mühürle (advisory — kapı kapatmaz)."
                    % goreli)
            continue
        try:
            with open(prov_yolu, encoding="utf-8") as f:
                muhur = json.load(f)
        except Exception:
            kayit["muhur"] = "okunamadi"
            kayitlar.append(kayit)
            sorunlar.append(
                "MÜHÜR OKUNAMADI: %s.prov.json — güvenilmez mühürle teslim "
                "YOK (fail-closed)." % goreli)
            continue
        muhur_sha = muhur.get("artifact_sha256")
        if not muhur_sha:
            # B-13 (v0.5.14): `artifact_sha256` alanı OLMAYAN mühür eskiden
            # sessizce "bayat" etiketiyle yutuluyordu; hook katmanındaki eş
            # tarama ise onu "mühürlü" SAYIYORDU (fail-OPEN) — mührün içini
            # silmek, dosyayı hiç mühürlememekten TEMİZ görünüyordu, koruma
            # tersine dönmüştü. Artık ayrı sınıf + açık gerekçe.
            kayit["muhur"] = "shasiz"
            kayitlar.append(kayit)
            sorunlar.append(
                "MÜHÜR SHA'SIZ: %s.prov.json — `artifact_sha256` alanı YOK; "
                "mühür hiçbir şeyi bağlamıyor, tazelik MEKANİK olarak "
                "doğrulanamaz. Güvenilmez mühürle teslim YOK (fail-closed) — "
                "ürünü yeniden üret ya da muhur_yaz.py ile yeniden mühürle."
                % goreli)
            continue
        if muhur_sha == guncel:
            kayit["muhur"] = "taze"
        elif udf_mu and _udf_imzali_mi(yol):
            kayit["muhur"] = "turev"      # e-imza baytları değiştirir (B5b)
        else:
            kayit["muhur"] = "bayat"
            sorunlar.append(
                "PROV-BAYAT (307-K1): %s — mühürdeki sha (%s…) güncel "
                "dosyayla (%s…) uyuşmuyor; ürün mühürden SONRA değişmiş. "
                "Yeniden üret (udf_yaz mührü atomik tazeler)."
                % (goreli, str(muhur_sha)[:12], str(guncel or "?")[:12]))
        kayitlar.append(kayit)
    return sorunlar, uyarilar, kayitlar


def _uyap_makbuz_kopyasi_yaz(kok, makbuz_veri):
    """A2 — YEŞİL makbuzun damgalı KOPYASI: 40-UYAP/teslim-makbuz-KOPYA.json.
    İçine `_damga` alanı eklenir (KOPYA olduğu belgeden okunur — asıl her
    zaman _oa/defter/teslim-makbuz.json). ATOMİK yazım; hata çağırana döner
    (advisory — teslim exit'ine dokunulmaz)."""
    hedef = os.path.join(kok, UYAP_DIZIN_ADI, UYAP_MAKBUZ_KOPYA_AD)
    kopya = dict(makbuz_veri)
    kopya["_damga"] = UYAP_KOPYA_DAMGA
    tmp = "%s.tmp.%s" % (hedef, os.getpid())
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(kopya, f, ensure_ascii=False, indent=2)
    os.replace(tmp, hedef)
    return hedef


# ════════════════════════════════════════════════════════════════════════════
# B4 — ZİNCİRİN ADVISORY TAMAMLANMASI (saha kanıtı: künye BLOK'u kenar
# ihlalini GÖRÜNMEZ bıraktı, UDF yönetmelik-dışı kenarla teslim edildi).
# Engelleyici bir kapı kapandığında İLK-ENGELDE-DUR exit davranışı DEĞİŞMEZ;
# ama engelleyici-OLMAYAN denetimler yine de koşulur ve RED makbuzu
# `advisory_denetimler` alanı kazanır. Bu denetimler KAPI DEĞİLDİR:
#   - exit davranışını hiçbir koşulda etkilemezler,
#   - dosya sistemine DOKUNMAZLAR (karantina yok, kenar yaması yok, mühür yok),
#   - hata fırlatmazlar (rapora `hata` notu düşer, zincir raporu sürer).
# Amaç çizgisi: kapı muhakemeyi engellemez, GÖRÜNÜR kılar.
# ════════════════════════════════════════════════════════════════════════════

def _advisory_denetimler(taslak, kok):
    """B4 — engelleyici-olmayan denetim raporu: devralma-aday raporu (hangi
    UDF adayı bulunurdu), şekil (pageFormat 4x42.52 + LineSpacing istişari),
    prov-tazelik (yan .prov.json sha karşılaştırması), yerel-damga taraması,
    tazelik advisory. Salt-okunur ve istisnasız — dict döndürür."""
    rapor = {"devralma_adaylari": [], "sekil": None, "prov_tazelik": None,
             "yerel_damga": None, "tazelik_uyarilari": None, "graf_kapisi": None,
             "ifsa_durumu": None}
    try:
        # B-5 (v0.5.18) — graf kapısı sorusu RED yolunda da sorulur (B4
        # advisory tamamlanma: ilk engel öteki bulguyu görünmez bırakmasın).
        rapor["graf_kapisi"] = _graf_kapisi_advisory(kok)
        rapor["ifsa_durumu"] = _ifsa_durumu(kok, taslak)   # v0.5.18 Faz B — RED yolunda da görünür
        secili = None
        for aday in _udf_adaylari(taslak, kok):
            gecerli, sebep = _udf_hafif_gecerli_mi(aday)
            rapor["devralma_adaylari"].append(
                {"yol": aday, "hafif_gecerli": gecerli, "sebep": sebep})
            if secili is None and gecerli:
                secili = aday  # devralma kapısının seçeceği aday (rapor amaçlı)
        if secili is not None:
            uy_mod = _udf_yaz_modulu()
            kenar_pt = (getattr(uy_mod, "_KENAR_PT", _KENAR_PT_YEDEK)
                        if uy_mod else _KENAR_PT_YEDEK)
            xml = _udf_content_xml(secili)
            rapor["sekil"] = {
                "yol": secili, "kenar_pt": kenar_pt,
                "kenarlar_uygun": bool(xml) and _kenarlar_uygun_mu(xml, kenar_pt),
                "istisari": _sekil_istisari_uyarilar(xml or ""),
            }
            prov_yolu = secili + ".prov.json"
            if not os.path.isfile(prov_yolu):
                rapor["prov_tazelik"] = {"yol": secili, "muhur_var": False,
                                         "taze": None}
            else:
                try:
                    with open(prov_yolu, encoding="utf-8") as f:
                        kayit = json.load(f)
                except Exception:
                    kayit = None
                if kayit is None:
                    rapor["prov_tazelik"] = {"yol": secili, "muhur_var": True,
                                             "taze": None,
                                             "not": "mühür okunamadı"}
                else:
                    guncel = _sha256_dosya(secili)
                    rapor["prov_tazelik"] = {
                        "yol": secili, "muhur_var": True,
                        "taze": kayit.get("artifact_sha256") == guncel,
                        "muhur_sha256": kayit.get("artifact_sha256"),
                        "guncel_sha256": guncel,
                    }
                    uretici = str(kayit.get("was_generated_by") or "")
                    rapor["yerel_damga"] = {
                        "yol": secili, "yerel": "yerel" in uretici.lower(),
                        "was_generated_by": uretici,
                    }
        rapor["tazelik_uyarilari"] = _tazelik_uyarilari_topla(kok)
    except Exception as e:
        rapor["hata"] = "advisory denetim tamamlanamadı: %r" % (e,)
    return rapor


def _advisory_yazdir(rapor):
    """B4 — advisory raporunu tek raporun içinde GÖRÜNÜR kılar (makbuza ek).
    Bu satırlar bilgi verir; hiçbiri kapı değildir."""
    _bolum("[adv] ADVISORY DENETİMLER — kapı DEĞİL, görünürlük "
           "(ilk-engelde-dur davranışı değişmedi)")
    adaylar = rapor.get("devralma_adaylari") or []
    if not adaylar:
        print("    [ADVISORY] devralınabilir .udf adayı yok.")
    for aday in adaylar:
        print("    [ADVISORY] devralma adayı: %s (%s)"
              % (aday["yol"], "hafif-geçerli" if aday["hafif_gecerli"]
                 else "GEÇERSİZ: %s" % aday["sebep"]))
    sekil = rapor.get("sekil")
    if sekil is not None:
        if sekil["kenarlar_uygun"]:
            print("    [ADVISORY] şekil: pageFormat 4 kenar %s pt uygun."
                  % sekil["kenar_pt"])
        else:
            print("    [ADVISORY] şekil: pageFormat kenarları %s pt DEĞİL — "
                  "engel giderilince zincir yeniden koşulduğunda yamalanacak "
                  "(372 kanıtı: künye BLOK'u kenar ihlalini görünmez bırakmıştı)."
                  % sekil["kenar_pt"])
        for u in sekil.get("istisari") or []:
            print("    [ADVISORY] şekil-istişari: %s" % u)
    pt = rapor.get("prov_tazelik")
    if pt is not None:
        if not pt.get("muhur_var"):
            print("    [ADVISORY] prov-tazelik: aday mühürsüz (.prov.json yok).")
        elif pt.get("taze") is False:
            print("    [ADVISORY] prov-tazelik: mühür BAYAT (sha uyuşmuyor) — "
                  "engel giderilse bile bu mühürle teslim RED olurdu.")
        elif pt.get("taze") is True:
            print("    [ADVISORY] prov-tazelik: mühür taze (sha uyumlu).")
        else:
            print("    [ADVISORY] prov-tazelik: %s" % pt.get("not", "belirsiz"))
    yd = rapor.get("yerel_damga")
    if yd is not None and yd.get("yerel"):
        print("    [ADVISORY] yerel-damga: was_generated_by=%r — yerel-motor "
              "ürünü teslime GİREMEZDİ." % yd.get("was_generated_by"))
    for u in rapor.get("tazelik_uyarilari") or []:
        print("    [ADVISORY] tazelik: %s" % u)
    if rapor.get("graf_kapisi"):
        _graf_kapisi_yazdir(rapor["graf_kapisi"])
    if rapor.get("ifsa_durumu"):
        print("    [ADVISORY] ifşa [%s]: %s" % (rapor["ifsa_durumu"]["seviye"], rapor["ifsa_durumu"]["satir"]))
    if rapor.get("hata"):
        print("    [ADVISORY] %s" % rapor["hata"])


# ── P0-5 (v0.5.5) — pipeline_kayit.py İN-PROCESS import (dairesel bağımlılık
# kırıcı, P0-4'ün tasarım kuralıyla simetrik: 'kapı başka kapıyı subprocess
# ile çağırmaz'). (d) adımı artık `sys.executable pipeline_kayit.py --denetle`
# subprocess'i KOŞTURMAK YERİNE `denetle_calistir(kok, makbuz_kontrolu=False)`
# çağırır — makbuz bütünlüğü kontrolü (d)'nin AMACI DEĞİLDİR (defter boşluğu
# amacı), zaten teslim_paketi'nin KENDİSİ zincirin SONUNDA makbuzu üretir;
# aksi hâlde kendi üreteceği makbuzun YOKLUĞU yüzünden kendine engel koyan
# bir döngü doğar (yaz→denetle→yaz — fiziksel olarak imkânsız önkoşul).
_PIPELINE_KAYIT_MOD = None


def _pipeline_kayit_modulu():
    global _PIPELINE_KAYIT_MOD
    if _PIPELINE_KAYIT_MOD is not None:
        return _PIPELINE_KAYIT_MOD
    betik = _script("oa-pipeline", "pipeline_kayit.py")
    if not os.path.isfile(betik):
        return None
    try:
        spec = importlib.util.spec_from_file_location(
            "_oa_teslim_paketi_pipeline_kayit_inproc", betik)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except Exception as e:
        print(f"UYARI: pipeline_kayit.py import edilemedi ({e}) — tam yol: {betik}")
        return None
    _PIPELINE_KAYIT_MOD = mod
    return _PIPELINE_KAYIT_MOD


def _defter_var_mi(kok):
    """oa-pipeline'ın pipeline_kayit.py --baslat ile açtığı olay defteri bu kökte
    var mı? tam_tur.py'deki _defter_var_mi ile AYNI kural (v-jsonl mimarisinde
    gerçeğin kaynağı pipeline-olaylar.jsonl, durum.json türev/eski görünüm):
    jsonl mevcut ve boş DEĞİLSE VEYA (jsonl'den önceki eski görünüm olarak)
    durum.json varsa defter var sayılır. İki kapı arasında bu kural tutarlı
    olmazsa 'defter yok — atlandı' denip fiilen doğrulanmamış bir tur teslime
    çıkabilir."""
    olaylar = os.path.join(kok, "_oa", "defter", "pipeline-olaylar.jsonl")
    if os.path.isfile(olaylar) and os.path.getsize(olaylar) > 0:
        return True
    durum = os.path.join(kok, "_oa", "defter", "pipeline-durum.json")
    return os.path.isfile(durum)


def _kapi(skill_ad, arglar, kok, engelleyici=True):
    """Bir kapıyı çalıştırıp raporlar. Döndürür: 'ATLA' | 'OK' | 'BLOK' | 'BILGI', rc.

    P0-5 DÜZELTME (d) — "script bulunamadı" = KAPI KAPALI (fail-closed): bir
    ENGELLEYİCİ kapının scripti bulunamaz/çalıştırılamazsa artık sessizce
    devam EDİLMEZ — ATLA, BLOK ile EŞDEĞER muamele görür (rc=None, çağıran
    tarafta zincir orada durur). Yalnız BİLGİ kapıları (`engelleyici=False`)
    bu kuraldan MUAFTIR (zaten hiçbir zaman teslimi durdurmuyorlardı)."""
    bulundu, rc, cikti = _kos(skill_ad, arglar, kok)
    if not bulundu:
        _alt_cikti_yaz(cikti)
        if not engelleyici:
            print("    [ATLA] script yok — bilgi kapısı olduğundan teslim engeli SAYILMAZ.")
            return "ATLA", rc
        print("    [ATLA→BLOK] script bulunamadı — FAIL-CLOSED: kapı KAPALI sayılır "
              "(sessiz atlama yok).")
        return "ATLA", rc
    _alt_cikti_yaz(cikti)
    if not engelleyici:
        print("    [BILGI] bilgi kapısı — teslim engeli SAYILMAZ (exit %s)." % rc)
        return "BILGI", rc
    if rc != 0:
        print("    [BLOK] KAPI KAPALI (exit %s)." % rc)
        return "BLOK", rc
    print("    [OK] kapı açık (exit 0).")
    return "OK", rc


def _kismi_ingest_alani(kok):
    """P1-9 KUCUK-DÜZELTME (sinav bulgusu) — makbuza `kismi_ingest` alanını
    pipeline_kayit._kismi_ingest_durumu (TEK KAYNAK) üzerinden ekler: kısmi
    (--onbakis) bir taramadan geçilmiş bir kökte teslim denemesi/başarısı,
    ad ne olursa olsun makbuzda GÖRÜNÜR kalır. pk yüklenemezse `None` (sessiz
    varsayım YOK, alan makbuzda yok/None kalır)."""
    pk = _pipeline_kayit_modulu()
    if pk is None or not hasattr(pk, "_kismi_ingest_durumu"):
        return None
    try:
        kismi, n, m = pk._kismi_ingest_durumu(kok)
    except Exception:
        return None
    if not kismi:
        return None
    return {"n": n, "m": m}


OA_SURUM = "0.6.0"  # P0-5 — makbuz şemasındaki olay-bazlı sürüm damgası


def _makbuz_yaz(kok, veri, basarili):
    """P0-5(a) — _oa/defter/teslim-makbuz.json (başarı) ya da teslim-makbuz-
    RED.json (başarısız deneme) ATOMİK yazılır. Başarısız denemeler de İZLİDİR
    (T2) — sessizce kaybolmaz, bir SONRAKİ denetim ('adım-9 UYGULANDI ama
    makbuz RED') bunu görür."""
    defter = os.path.join(kok, "_oa", "defter")
    os.makedirs(defter, exist_ok=True)
    ad = "teslim-makbuz.json" if basarili else "teslim-makbuz-RED.json"
    hedef = os.path.join(defter, ad)
    tmp = f"{hedef}.tmp.{os.getpid()}"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(veri, f, ensure_ascii=False, indent=2)
    os.replace(tmp, hedef)
    _MAKBUZ_DURUM["yazildi"] = True  # GÖREV 2 — garanti kolu ikinci kez yazmasın
    # Görev A (B2 kapanışı, v0.5.5 devamı) — DURUM.md üretimi artık YALNIZ
    # pipeline_kayit.py'nin --isle/--katman çağrısına bağlı DEĞİLDİR:
    # teslim_paketi.py de HER makbuz (başarılı/RED) yazımından sonra TEK
    # KAYNAKTAN (pipeline_kayit._durum_md_yaz) DURUM.md'yi tazeler. Defter bu
    # kökte hiç açılmamışsa sessizce no-op — best-effort, ASLA çökmez/bloklamaz.
    pk = _pipeline_kayit_modulu()
    if pk is not None and hasattr(pk, "_durum_md_yaz"):
        try:
            pk._durum_md_yaz(kok)
        except Exception:
            pass
    return hedef


def _makbuz_taban(a, taslak, kok, kapilar, exit_kodu, udf_yolu, durdu,
                  sebep=None, ekstra=None):
    """Makbuz gövdesinin TEK üreticisi (v0.5.8.4 — beş ayrı el-yazımı dict'in
    tekilleştirilmesi): şema alanları her yolda aynı kalır; `sebep` ve `argv`
    GÖREV 2 gereği eklenir, `ekstra` başarı yoluna özgü alanları taşır."""
    veri = {
        "zaman": datetime.datetime.now().isoformat(timespec="seconds"),
        "taslak_yol": taslak, "taslak_sha256": _sha256_dosya(taslak),
        "tip": a.tip, "taraf": a.taraf or None,
        "kapilar": kapilar, "exit_kodu": exit_kodu, "udf_yolu": udf_yolu,
        "udf_atlandi_istekle": bool(a.udf_yok),
        # v0.5.18 — Layer 0 neden koştu (None = koşmadı; 'udf-cli' = UDF
        # teslimi dış araç çağrısı sayıldı; 'dis-arac' = --dis-arac)
        "layer0_tetik": getattr(a, "layer0_tetik", None),
        # v0.5.18 — (c2) HALÜSİNASYON MOTORLARI kapısının cevabı (None = kapıya
        # ulaşılmadı: zincir (a)-(c)'de durdu)
        "halusinasyon_kapisi": getattr(a, "halusinasyon_kapisi", None),
        "ictihat_muhakeme_kanali": "b2-tekil", "surum": OA_SURUM,
        "kismi_ingest": _kismi_ingest_alani(kok),
        "durdu": durdu,
        "argv": sys.argv[1:],
        # v0.5.11 (1865-T4a): makbuz hangi oturumun ürünü — hook'ların
        # `.hook-son-iz.json`a yazdığı son_oturum köprüsünden. Kesin kimlik
        # DEĞİLDİR (en-son-aktif-oturum); alan adı bunu dürüstçe taşır.
        "oturum_izi": _son_oturum_izi(kok),
    }
    if sebep is not None:
        veri["sebep"] = sebep
    if ekstra:
        veri.update(ekstra)
    return veri


def _kaynakca_isle(taslak, kok):
    """v0.5.12 — İÇTİHAT KAYNAKÇASI (link zinciri tamamlayıcısı; 2026-08-27
    "linkler tüm çıktılarda" kuralı B-20 kararıyla (2026-10-06) İÇ TASLAKLA sınırlandı).
    Kardeş `kaynakca_uret.py` İN-PROCESS çağrılır (subprocess yasak);
    taslağın sonuna işaretli kaynakça bloğu işlenir. B-20 avukat kararı
    (2026-10-06): blok İÇ TASLAKTA kalır, mahkemeye giden UDF/PDF/40-UYAP
    nüshalarına GİRMEZ (md_udf_html.yorumlari_ayikla ayıklar).
    Döner: makbuz alanı {linkli, linksiz} (+hata varsa 'hata').
    ASLA fırlatmaz — kaynakça işlenemezse teslim KIRILMAZ, alanda hata
    görünür kalır (bu bir kapı değil tamamlayıcıdır; linksizlik zaten
    görünür uyarıdır)."""
    try:
        yol = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "kaynakca_uret.py")
        spec = importlib.util.spec_from_file_location(
            "_teslim_kaynakca_inproc", yol)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        r = mod.taslaga_isle(taslak, kok)
        return {"linkli": r["linkli"], "linksiz": r["linksiz"]}
    except Exception as e:
        return {"linkli": None, "linksiz": None, "hata": repr(e)[:120]}


def _son_oturum_izi(kok):
    """T4a köprü okuyucusu (pipeline_kayit._son_oturum_oku simetriği —
    teslim_paketi bağımsız kalır, import etmez). Yoksa/hata → None."""
    try:
        yolu = os.path.join(kok, "_oa", "defter", ".hook-son-iz.json")
        with open(yolu, encoding="utf-8") as f:
            return json.load(f).get("son_oturum") or None
    except Exception:
        return None


def _erken_red_makbuz(exit_kodu):
    """GÖREV 2 — MAKBUZ GARANTİSİ emniyet kolu: zincir makbuz yazamadan ölen
    HER başarısız çıkış (taslak yok, kök yok, argparse hatası, beklenmeyen
    çökme) için RED makbuzu düşer (zaman + sebep + argv). Bu emniyet yazımı
    KENDİSİ asla yeni bir çöküş üretmez (best-effort; hook felsefesiyle
    simetrik: emniyet katmanı akışı bloklamaz)."""
    try:
        kok = _MAKBUZ_DURUM.get("kok") or os.path.abspath(_argv_kok_tahmini())
        if not os.path.isdir(kok):
            # B-24: VAR OLMAYAN kök ağacını makbuz yazmak için KURMA — sahte
            # dava kökü işareti yaratmak, makbuz izinden daha zararlıdır.
            print("RED MAKBUZU YAZILMADI: kök klasör yok (%s) — makbuz için "
                  "dizin AÇILMAZ (B-24: kullanıcı hatası dosya sistemini "
                  "değiştirmez)." % kok, file=sys.stderr)
            return
        veri = {
            "zaman": datetime.datetime.now().isoformat(timespec="seconds"),
            "sebep": (_MAKBUZ_DURUM.get("sebep")
                      or "erken çıkış — zincir kapılara ulaşamadan sonlandı"),
            "argv": sys.argv[1:],
            "erken_cikis": True,
            "taslak_yol": None, "taslak_sha256": None, "tip": None, "taraf": None,
            "kapilar": [], "exit_kodu": exit_kodu if isinstance(exit_kodu, int) else 1,
            "udf_yolu": None, "udf_atlandi_istekle": False,
            "ictihat_muhakeme_kanali": "b2-tekil", "surum": OA_SURUM,
            "kismi_ingest": None, "durdu": "(erken çıkış)",
        }
        _makbuz_yaz(kok, veri, basarili=False)
        print("RED MAKBUZU (erken çıkış — makbuz garantisi): "
              "_oa/defter/teslim-makbuz-RED.json", file=sys.stderr)
    except Exception:
        pass


def main():
    """GÖREV 2 — try/finally MAKBUZ GARANTİSİ sarmalayıcısı: `_zincir()` hangi
    yoldan çıkarsa çıksın, başarısız (exit != 0) VE henüz makbuz yazılmamış
    her durumda RED makbuzu düşer. 372 kanıtı: makbuz hiç üretilmedi çünkü
    tek üretici zincirin SONUNDAYDI ve erken çıkışlar makbuzsuz ölüyordu."""
    _MAKBUZ_DURUM["yazildi"] = False
    _MAKBUZ_DURUM["kok"] = None
    _MAKBUZ_DURUM["sebep"] = None
    _MAKBUZ_DURUM["arg_ayristi"] = False
    kod = 0
    try:
        _zincir()
    except SystemExit as e:
        kod = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
        raise
    except BaseException as e:
        kod = 1
        if not _MAKBUZ_DURUM.get("sebep"):
            _MAKBUZ_DURUM["sebep"] = "beklenmeyen hata: %r" % (e,)
        raise
    finally:
        if (kod != 0 and not _MAKBUZ_DURUM.get("yazildi")
                and _MAKBUZ_DURUM.get("arg_ayristi")):
            _erken_red_makbuz(kod)


def _zincir():
    ap = argparse.ArgumentParser(
        description="oa-kontrol tek komut teslim zinciri — ilk engelde durur, tek rapor basar.")
    ap.add_argument("taslak", help="Teslim edilecek taslak (.md/.txt)")
    ap.add_argument("--tip", default="genel",
                    help="dilekçe tipi (dava|cevap|istinaf|temyiz|aym_bireysel|yemin|"
                         "idari-kanal|genel); dilekce_denetim.py'ye VE "
                         "ictihat_muhakeme_denetim.py'ye geçer (varsayılan: genel)")
    # v0.5.18 — icra tarafları (alacakli/borclu/ucuncu-kisi) ve musteki:
    # dilekce_denetim.py (a) kapısı bu sıfatların müvekkil-aleyhi kalıp
    # setlerini taşıyor; zincir onları REDDEDİYORDU (argparse hatası) —
    # icra dosyasında tek komut teslim hiç koşamıyordu. Değer (a)'ya AYNEN
    # geçer; liste dilekce_denetim'in kabul ettiği kümenin ALT kümesidir
    # (test_v0518_teslim_layer0.py kilitler).
    ap.add_argument("--taraf", default="",
                    choices=["", "davaci", "davali", "sanik", "katilan", "mudahil",
                             "musteki", "alacakli", "borclu", "ucuncu-kisi"],
                    help="taraf sıfatı (müvekkil-aleyhi taraması için); boş bırakılabilir")
    ap.add_argument("--dis-arac", action="store_true",
                    help="çıktı dış araca gidecekse Privacy Layer 0 (gizlilik_tara) kapısını ekle")
    ap.add_argument("--kok", default=".",
                    help="çalışma kökü; _oa/... göreli yolları buradan çözülür (varsayılan: .)")
    ap.add_argument("--dis-gonderim-onayi", action="store_true", dest="dis_gonderim_onayi",
                    help="UDF teslimde Layer 0 kapanırsa metni dış araca (udf-cli) AVUKAT "
                         "ONAYIYLA gönderir (avukat kararı 2026-12-01). Bayrak tek başına "
                         "yetmez: onayı izin penceresi alır, izin o sürümün özetine bağlıdır "
                         "ve tek kullanımlıktır; udf_yaz.py izni bulamazsa teslim RED olur. "
                         "Onayı sohbette sorma.")
    ap.add_argument("--udf-yok", action="store_true", dest="udf_yok",
                    help="P0-5(c): kurucu kural 'varsayılan çıktı UDF'yi BİLİNÇLİ olarak "
                         "atla — bu tercih makbuza yazılır (varsayılan: UDF ÜRETİLİR).")
    a = ap.parse_args()
    # B-24: buradan İTİBAREN her başarısız yol RED makbuzu düşürür; argparse
    # bu satıra gelmeden SystemExit(2) atarsa hiçbir dosya yazılmaz.
    _MAKBUZ_DURUM["arg_ayristi"] = True

    taslak = os.path.abspath(a.taslak)
    kok = os.path.abspath(a.kok)
    _MAKBUZ_DURUM["kok"] = kok  # GÖREV 2 — erken-RED makbuzunun düşeceği kök

    if not os.path.isfile(taslak):
        _MAKBUZ_DURUM["sebep"] = "taslak bulunamadı: %s" % taslak
        print("HATA: taslak bulunamadı: %s" % taslak, file=sys.stderr)
        sys.exit(1)
    if not os.path.isdir(kok):
        _MAKBUZ_DURUM["sebep"] = "kök klasör yok: %s" % kok
        print("HATA: kök klasör yok: %s" % kok, file=sys.stderr)
        sys.exit(1)

    # v0.5.18 — Layer 0 tetiği (UDF teslimi = udf-cli dış araç çağrısı)
    a.layer0_tetik = _layer0_tetigi(a)

    print(CIZGI)
    print("TESLİM PAKETİ — tek komut teslim zinciri (oa-kontrol)")
    print(CIZGI)
    print("Taslak    : %s" % taslak)
    print("tip/taraf : %s / %s" % (a.tip, a.taraf or "—"))
    if a.dis_arac:
        print("Dış araç  : EVET (Layer 0 taraması dahil)")
    elif a.layer0_tetik:
        print("Dış araç  : UDF/udf-cli (Layer 0 taraması ZORUNLU — v0.5.18)")
    else:
        print("Dış araç  : hayır")
    print("Kök (_oa) : %s" % kok)

    gecen = []           # açılan (OK) kapılar
    atlanan = []         # script bulunamadığı için atlanan (fail-closed) kapılar
    dis_onay = False     # 2026-12-01 — (c) kapısı avukat onayına devredildi mi (UDF adımı okur)
    kapanan = None       # ilk kapanan kapı: (ad, rc)
    kapilar_makbuz = []  # P0-5(a) — makbuz şeması: [{"ad","durum","exit"}, ...]

    # ── (a) dilekçe denetimi — zorunlu unsur + müvekkil-aleyhi ──────────────
    # P1-7 çift-[F] tekilleştirme (P0-5 DÜZELTME c, sinav-turu ile SIKILAŞTIRILDI):
    # bu çağrıya BİLİNÇLİ olarak `--ictihat-muhakeme` GEÇİLMEZ VE ayrıca AÇIKÇA
    # `--ictihat-muhakeme-yok` geçilir — İçtihat Muhakeme Zinciri kapısı YALNIZ
    # (b2)'de (aşağıda) çalışır; tek yetkili yol (b2)'dir, bu tercih makbuza
    # `ictihat_muhakeme_kanali` alanıyla yazılır. `--ictihat-muhakeme-yok` AÇIK
    # override'dır: dilekce_denetim.py'nin `--ictihat-muhakeme` VARSAYILANI
    # ileride (P1-7 ile) AÇIK'a çevrilse dahi bu çağrı [F]'yi HER KOŞULDA kapalı
    # tutar — yalnız "bayrağı geçmemek" örtük varsayılana güvenmek, o varsayılan
    # değiştiğinde çift-[F] koşumunu SESSİZCE geri getirirdi.
    # YENİ-2 (Paket D DÜZELTME) — `--kok` AÇIKÇA geçilir: [G] kapısının
    # `_antitez_matris_dosyalari` (dilekce_denetim.py) çağrısı `a.kok`a bakar;
    # bu argüman eksikse kapı CWD'ye örtük güvenmek ZORUNDA kalırdı — `_kos`
    # zaten `cwd=kok` veriyor olsa da, kök AÇIK parametreye dayanmalı (tek
    # başına CWD'ye güvenmek doğrudan-CLI kullanımını açıkta bırakırdı).
    _bolum("[a] DİLEKÇE DENETİMİ — zorunlu unsur + müvekkil-aleyhi  (dilekce_denetim.py)")
    arglar_a = ([taslak, "--tip", a.tip, "--kok", kok]
                + (["--taraf", a.taraf] if a.taraf else [])
                + ["--ictihat-muhakeme-yok"])
    sonuc, rc = _kapi(S_DILEKCE, arglar_a, kok)
    kapilar_makbuz.append({"ad": "(a) DİLEKÇE DENETİMİ", "durum": sonuc, "exit": rc})
    if sonuc == "ATLA":
        atlanan.append("(a) dilekce_denetim.py")
        kapanan = ("(a) DİLEKÇE DENETİMİ", rc)
    elif sonuc == "BLOK":
        kapanan = ("(a) DİLEKÇE DENETİMİ", rc)
    elif sonuc == "OK":
        gecen.append("(a) dilekçe denetimi")

    # ── (b) atıf/künye izi ─────────────────────────────────────────────────
    if kapanan is None:
        _bolum("[b] ATIF/KÜNYE DOĞRULAMA — teyitsiz atıf teslim engeli  (kunye_teyit.py)")
        sonuc, rc = _kapi(S_KUNYE, [taslak], kok)
        kapilar_makbuz.append({"ad": "(b) ATIF/KÜNYE DOĞRULAMA", "durum": sonuc, "exit": rc})
        if sonuc == "ATLA":
            atlanan.append("(b) kunye_teyit.py")
            kapanan = ("(b) ATIF/KÜNYE DOĞRULAMA", rc)
        elif sonuc == "BLOK":
            kapanan = ("(b) ATIF/KÜNYE DOĞRULAMA", rc)
        elif sonuc == "OK":
            gecen.append("(b) atıf/künye")

    # ── (b2) İçtihat Muhakeme Zinciri — çıplak/ALEYHE/eksik-alanlı atıf ─────
    if kapanan is None:
        _bolum("[b2] İÇTİHAT MUHAKEME ZİNCİRİ — çıplak/ALEYHE/eksik-alanlı atıf "
               "(ictihat_muhakeme_denetim.py)")
        sonuc, rc = _kapi(S_ICTIHAT_MUHAKEME, [taslak, "--kok", kok, "--tip", a.tip], kok)
        kapilar_makbuz.append({"ad": "(b2) İÇTİHAT MUHAKEME ZİNCİRİ", "durum": sonuc, "exit": rc})
        if sonuc == "ATLA":
            atlanan.append("(b2) ictihat_muhakeme_denetim.py")
            kapanan = ("(b2) İÇTİHAT MUHAKEME ZİNCİRİ", rc)
        elif sonuc == "BLOK":
            kapanan = ("(b2) İÇTİHAT MUHAKEME ZİNCİRİ", rc)
        elif sonuc == "OK":
            gecen.append("(b2) içtihat muhakeme zinciri")

    # ── (c) gizlilik / Privacy Layer 0 — --dis-arac YA DA UDF teslimi (udf-cli)
    # v0.5.18 (avukat kararı): UDF yazıcısı udf-cli ağ + oturum kullanan bir
    # DIŞ ARAÇTIR; metnin sunucuya gidip gitmediği ölçülmedi → UDF teslimde
    # «içerik dışarı çıkmıyor» varsayımı YAPILMAZ, tarama ZORUNLU koşar (fail-
    # closed; semantik --dis-arac kapısıyla AYNI). UDF'siz teslim değişmez.
    if kapanan is None:
        _bolum("[c] GİZLİLİK / PRIVACY LAYER 0  (gizlilik_tara.py)")
        if not a.layer0_tetik:
            print("    [BILGI] --dis-arac verilmedi; içerik dışarı çıkmıyor sayıldı — "
                  "Layer 0 taraması ATLANDI.")
            kapilar_makbuz.append({"ad": "(c) GİZLİLİK / LAYER 0", "durum": "BILGI", "exit": None})
        else:
            if "udf-cli" in a.layer0_tetik:
                print("    [ZORUNLU] teslim ürünü UDF ve UDF yazıcısı udf-cli (npx %s; ağ + "
                      "oturum) — dış araç çağrısıdır (anayasa m.10: Layer 0 her dış-araç "
                      "çağrısını sarar). «İçerik dışarı çıkmıyor» varsayımı UDF teslimde "
                      "YAPILMAZ; tarama --dis-arac olmadan da koşar." % _udf_cli_paket_metni())
            sonuc, rc = _kapi(S_GIZLILIK, [taslak], kok)
            kapilar_makbuz.append({"ad": "(c) GİZLİLİK / LAYER 0", "durum": sonuc, "exit": rc,
                                   "tetik": a.layer0_tetik})
            # Avukat kararı 2026-12-01 (2026-10-05 tarihli "katı engel, onay bayrağı yok"
            # kararının yerine): ONAYLI YOL. Bayrak verilmişse ve tarama YALNIZ udf-cli
            # için koşuyorsa kapı kapanmaz, karar UDF adımına DEVREDİLİR: udf_yaz.py izin
            # defterinde bu sürüm için avukatın izin penceresinden verdiği onayı arar;
            # bulamazsa göndermez ve teslim orada RED olur (fail-closed). Bu betik onayı
            # kendisi VARSAYMAZ. `--dis-arac` taraması (başka dış araç) bu onayın kapsamı
            # dışındadır; süzgeç hiç koşamadıysa (ATLA) devir de yoktur.
            dis_onay = (sonuc == "BLOK" and a.layer0_tetik == "udf-cli"
                        and bool(getattr(a, "dis_gonderim_onayi", False)))
            if dis_onay:
                kapilar_makbuz[-1].update({"durum": "ONAYLI",
                                           "onay": "izin-penceresi (udf_yaz.py doğrular)"})
                print("    [ONAYLI YOL] Layer 0 bulgusu var; --dis-gonderim-onayi verildi — karar "
                      "UDF adımına devredildi. udf_yaz.py bu sürüm için avukatın izin "
                      "penceresindeki onayını arar; yoksa GÖNDERMEZ ve teslim RED olur.")
                gecen.append("(c) gizlilik/Layer 0 — avukat onayına devredildi")
                sonuc = "ONAYLI"
            if sonuc in ("BLOK", "ATLA") and "udf-cli" in a.layer0_tetik:
                print("    [BILGI] UDF teslimde Layer 0 kapandı: metin dış araca (udf-cli) "
                      "GÖNDERİLMEDİ. YOL: teslim_paketi'ni --udf-yok ile yeniden koş ve "
                      "UDF'i yerelde UYAP editöründe üret. Avukat bu sürümün dış araca "
                      "gitmesini isterse: aynı komutu --dis-gonderim-onayi ile koş — onayı "
                      "sohbette SORMA, izin penceresi avukata sorar (yalnız o sürüm, tek "
                      "kullanımlık). Dilekçede TCKN zorunlu "
                      "olduğundan (HMK m.119/1-c) maskeleme çoğu zaman uygun değildir; "
                      "yalnız zorunlu OLMAYAN hassas veri çıkarılabilir.")
            if sonuc == "ATLA":
                atlanan.append("(c) gizlilik_tara.py")
                kapanan = ("(c) GİZLİLİK / LAYER 0", rc)
            elif sonuc == "BLOK":
                kapanan = ("(c) GİZLİLİK / LAYER 0", rc)
            elif sonuc == "OK":
                gecen.append("(c) gizlilik/Layer 0")

    # ── (c2) halüsinasyon motorları — damga DİSKTE mi? (v0.5.18 saha testi) ──
    # NEDEN VAR: saha testinde vakıa/illiyet/antitez/kıyas motorları hiç koşmadı;
    # motor parçaları BILGI-EKSIK yazılıp geçildi (5 kez) ve (d) kapısı yalnız
    # statünün VARLIĞINA baktığı için açık kaldı. (c2) statüye değil DİSKE bakar:
    # motorun KENDİ yazdığı damgalı, çökmemiş ve taze denetim çıktısı. Karar
    # pipeline_kayit.halusinasyon_kapisi_durumu'ndan gelir (adım-8 kapısıyla TEK
    # kaynak). Tek çıkış adım-8'deki gerekçeli avukat şerhidir; şerhli her geçiş
    # ortak istisna defterine yazılır. Defter yoksa (d) gibi BİLGİ (sorulmadı).
    if kapanan is None:
        _bolum("[c2] HALÜSİNASYON MOTORLARI — vakıa/illiyet/antitez/kıyas damgası  "
               "(pipeline_kayit, in-process)")
        sonuc, alan = _halusinasyon_kapisi(kok)
        a.halusinasyon_kapisi = alan
        eksik_metni = ", ".join(alan.get("eksik") or []) or "yok"
        if sonuc == "BILGI":
            print("    [BILGI] pipeline defteri yok — halüsinasyon kapısı bu teslimde "
                  "SORULMADI (motor damgası eksik: %s)." % eksik_metni)
            kapilar_makbuz.append({"ad": "(c2) HALÜSİNASYON MOTORLARI", "durum": "BILGI", "exit": None})
        elif sonuc == "ATLA":
            print("    [ATLA→BLOK] pipeline_kayit.py yüklenemedi/çöktü — FAIL-CLOSED: kapı "
                  "KAPALI sayılır (sessiz atlama yok).")
            atlanan.append("(c2) pipeline_kayit.py")
            kapanan = ("(c2) HALÜSİNASYON MOTORLARI", None)
            kapilar_makbuz.append({"ad": "(c2) HALÜSİNASYON MOTORLARI", "durum": "ATLA", "exit": None})
        elif sonuc == "BLOK":
            print("    [BLOK] KAPI KAPALI — %s" % alan.get("mesaj"))
            print("    Bilinçli geçiş yalnız avukat şerhiyle: adım-8'i --serh \"gerekçe "
                  "(>=30 kr)\" --serh-kapi halusinasyon --serh-onay avukat ile işle "
                  "(yalnız avukatın kendi gerekçesi; model şerhi bu kapıyı açmaz).")
            kapanan = ("(c2) HALÜSİNASYON MOTORLARI", 1)
            kapilar_makbuz.append({"ad": "(c2) HALÜSİNASYON MOTORLARI", "durum": "BLOK", "exit": 1})
        else:
            if alan["durum"] == "serh":
                gerekce = alan.get("serh_gerekce") or alan.get("serh_metni") or ""
                print("    [ŞERH] kapı adım-8 avukat şerhiyle geçildi — motor damgası eksik: %s; "
                      "gerekçe: %s (istisna defterine yazıldı)." % (eksik_metni, gerekce))
                _istisna_kaydi_dus(kok, "halusinasyon-kapisi", _goreli_guvenli(kok, taslak),
                                   "eksik motor damgası: %s — avukat şerhi: %s"
                                   % (eksik_metni, gerekce), onay="avukat-serhi")
                gecen.append("(c2) halüsinasyon motorları (ŞERHLİ)")
            else:
                print("    [OK] dört motorun damgalı ve taze denetim çıktısı diskte.")
                gecen.append("(c2) halüsinasyon motorları")
            kapilar_makbuz.append({"ad": "(c2) HALÜSİNASYON MOTORLARI", "durum": "OK", "exit": 0})

    # ── (d) pipeline defter boşluğu — yalnız defter varsa ──────────────────
    # P0-5 dairesel-bağımlılık kırıcı: İN-PROCESS `denetle_calistir(kok,
    # makbuz_kontrolu=False)` — subprocess YOK; makbuz bütünlüğü kontrolü BU
    # kapının amacı DEĞİLDİR (bkz. _pipeline_kayit_modulu üstü not).
    if kapanan is None:
        _bolum("[d] PİPELİNE DEFTER BOŞLUĞU  (pipeline_kayit.py --denetle, in-process)")
        if not _defter_var_mi(kok):
            print("    [BILGI] pipeline defteri yok (%s)" %
                  os.path.join(kok, "_oa", "defter", "pipeline-olaylar.jsonl"))
            print("            → bu dosya pipeline defteri kullanmıyor; defter denetimi ATLANDI.")
            kapilar_makbuz.append({"ad": "(d) PİPELİNE DEFTER BOŞLUĞU", "durum": "BILGI", "exit": None})
        else:
            pk = _pipeline_kayit_modulu()
            if pk is None:
                print("    [ATLA→BLOK] pipeline_kayit.py import edilemedi — FAIL-CLOSED: "
                      "kapı KAPALI sayılır (sessiz atlama yok).")
                atlanan.append("(d) pipeline_kayit.py")
                kapanan = ("(d) PİPELİNE DEFTER BOŞLUĞU", None)
                kapilar_makbuz.append({"ad": "(d) PİPELİNE DEFTER BOŞLUĞU", "durum": "ATLA", "exit": None})
            else:
                # P0-5×P0-6 dairesel-KİLİT sinav-turu düzeltmesi (BLOKER): (d)
                # kapısı `teslim_oncesi=True` ile de çağrılır — adım-9 (KONTROL) /
                # adım-10 (KAPANIŞ) BEKLIYOR durumu bu kapıda sorun SAYILMAZ
                # (bunlar tanım gereği TAM DA bu kapının üreteceği makbuzla
                # teslimden SONRA kapanır — aksi hâlde (d) hiçbir zaman UYGULANDI
                # adım-9'dan önce açılamaz, adım-9 de makbuzsuz UYGULANDI
                # yazılamayacağından döngü --serh dışında kapanmazdı).
                temiz, cikti = pk.denetle_calistir(kok, makbuz_kontrolu=False,
                                                    teslim_oncesi=True)
                _alt_cikti_yaz(cikti)
                if temiz:
                    print("    [OK] kapı açık (defter boşluksuz).")
                    gecen.append("(d) pipeline defteri")
                    kapilar_makbuz.append({"ad": "(d) PİPELİNE DEFTER BOŞLUĞU", "durum": "OK", "exit": 0})
                else:
                    print("    [BLOK] KAPI KAPALI (defter boşluklu).")
                    kapanan = ("(d) PİPELİNE DEFTER BOŞLUĞU", 1)
                    kapilar_makbuz.append({"ad": "(d) PİPELİNE DEFTER BOŞLUĞU", "durum": "BLOK", "exit": 1})

    # ── (e) tam tur / delta durumu — BİLGİ (engel değil, exit 3 dahil) ──────
    if kapanan is None:
        _bolum("[e] TAM TUR / DELTA DURUMU — BİLGİ (teslim engeli değil)  (tam_tur.py --durum)")
        sonuc, rc = _kapi(S_TAMTUR, ["--durum"], kok, engelleyici=False)
        kapilar_makbuz.append({"ad": "(e) TAM TUR / DELTA DURUMU", "durum": sonuc, "exit": rc})
        if sonuc == "ATLA":
            atlanan.append("(e) tam_tur.py")
        # BILGI / diğer: hiçbir zaman engel değil (exit 3 = tam tur yok/delta bekliyor — sadece bilgi)

    # ── ilk engelde durduysa: RED makbuzu + rapor + çık ─────────────────────
    if kapanan is not None:
        ad, rc = kapanan
        # B4 — advisory tamamlanma: EXIT DAVRANIŞI DEĞİŞMEZ (ilk engelde dur),
        # ama engelleyici-olmayan denetimler yine de koşulur ve hem raporda
        # hem RED makbuzunda (`advisory_denetimler`) görünür — 372/754 saha
        # kanıtı: künye BLOK'u kenar ihlalini görünmez bırakmıştı.
        advisory = _advisory_denetimler(taslak, kok)
        _advisory_yazdir(advisory)
        print()
        print(CIZGI)
        print("SONUÇ: TESLİM DURDURULDU — İLK KAPANAN KAPI: %s (exit %s)." % (ad, rc))
        print("Zincir bu noktada durdu; SONRAKİ KAPILAR ÇALIŞTIRILMADI (ilk engelde dur ilkesi).")
        if gecen:
            print("Bu kapıya kadar açılan: " + ", ".join(gecen) + ".")
        if atlanan:
            print("Not — script bulunamadığı/çalıştırılamadığı için (FAIL-CLOSED) BLOK sayılan "
                  "kapı(lar): " + ", ".join(atlanan) + ".")
        print("UDF ÜRETİLMEDİ. Kapanan kapıyı gider ve teslim_paketi'ni yeniden koş.")
        print(CIZGI)
        _makbuz_yaz(kok, _makbuz_taban(
            a, taslak, kok, kapilar_makbuz, 1, None, ad,
            sebep="kapı kapandı: %s (exit %s)" % (ad, rc),
            ekstra={"advisory_denetimler": advisory}), basarili=False)
        sys.exit(1)

    # ── v0.5.12 — İÇTİHAT KAYNAKÇASI (UDF üretiminden ÖNCE iç taslağa işlenir;
    # B-20: mahkeme nüshasına GİRMEZ; kapı DEĞİL, tamamlayıcı) ─────────────
    _bolum("[≡] İÇTİHAT KAYNAKÇASI — iç taslak (v0.5.12; B-20: mahkeme nüshasına girmez)")
    kaynakca_alani = _kaynakca_isle(taslak, kok)
    if kaynakca_alani.get("hata"):
        print("    [UYARI] kaynakça işlenemedi: %s — teslim sürer, alan "
              "makbuzda görünür." % kaynakca_alani["hata"])
    else:
        print("    [OK] kaynakça iç taslağa işlendi (mahkemeye giden UDF'ye girmez — B-20): "
              "%s linkli, %s linksiz."
              % (kaynakca_alani["linkli"], kaynakca_alani["linksiz"]))
        if kaynakca_alani.get("linksiz"):
            print("    [UYARI] linksiz künye var — teyit kaydına --kaynak-url "
                  "eklenmeli (link UYDURULMAZ; yokluk görünür bırakılır).")

    # ── tüm engelleyici kapılar açık → UDF devralma/üretim (--udf-yok yoksa) ─
    # v0.5.10 — çift-uzantının KAYNAĞI burasıydı: `taslak + ".udf"` kuralı
    # 'x.md' taslağından 'x.md.udf' üretiyordu (307/923 saha kanıtı: 40-UYAP
    # kopyaları çift-uzantılı doğdu). Doğru türetim: taslağın uzantısı düşer.
    udf_cikti = os.path.splitext(taslak)[0] + ".udf"
    udf_uretildi = False
    udf_devralindi = None    # GÖREV 1 — {"yol","sha256"} | None (makbuza girer)
    kenar_duzeltildi = False  # GÖREV 5 — kenar yaması uygulandı mı (makbuza girer)
    sekil_imzali_sapma = False  # v0.5.8.5 e-imza guard: imzalı nüshada kenar sapması (yama YOK)
    if a.udf_yok:
        _bolum("[+] UDF ÜRETİMİ — ATLANDI (--udf-yok BİLİNÇLİ istekle)")
        print("    [BILGI] --udf-yok verildi; UDF üretimi kullanıcı isteğiyle atlandı "
              "(kurucu kural 'varsayılan çıktı UDF' bilinçli olarak devre dışı — makbuza yazıldı).")
        kapilar_makbuz.append({"ad": "(+) UDF ÜRETİMİ", "durum": "BILGI", "exit": None})
    else:
        # ── GÖREV 1 — MEVCUT-UDF DEVRALMA: üretimden ÖNCE aday ara (372'nin
        # çift-UDF tuzağı: mevcut geçerli .udf dururken koşulsuz ikinci üretim) ──
        _bolum("[+] UDF DEVRALMA — mevcut aday arama (üretimden ÖNCE)")
        for aday in _udf_adaylari(taslak, kok):
            gecerli, aday_sebep = _udf_hafif_gecerli_mi(aday)
            if gecerli:
                udf_cikti = aday
                udf_uretildi = True
                udf_devralindi = {"yol": aday, "sha256": _sha256_dosya(aday)}
                print("    [OK] mevcut UDF DEVRALINDI — yeniden üretim YOK: %s" % aday)
                kapilar_makbuz.append({"ad": "(+) UDF DEVRALMA", "durum": "OK", "exit": 0})
                break
            hedef = _karantinaya_tasi(kok, aday)
            print("    [UYARI] geçersiz aday (%s)" % aday_sebep)
            print("            → karantinaya taşındı (silinmedi): %s" % hedef)
        if udf_devralindi is None:
            print("    [BILGI] devralınabilir geçerli aday yok — taze üretime geçiliyor.")
            _bolum("[+] UDF ÜRETİMİ — udf_yaz.py --girdi <taslak> --cikti <taslak>.udf")
            print("    [BILGI] GERÇEK UYAP yazıcısı çağrılıyor (npx udf-cli html2udf, "
                  "rehbere birebir) — ağ + oturum gerektirir. `--yerel-motor` KALDIRILDI "
                  "(B5 saha bulgusu: o motorun ürettiği .udf UYAP'ta açılmıyordu); "
                  "npx/oturum yoksa bu adım FAIL-CLOSED BLOK olur (bkz. oa-dilekce/"
                  "scripts/udf_yaz.py, 'npx -y %s login' — sürüm udf_yaz.py "
                  "UDF_CLI_SURUM sabitine bağlı)." % _udf_cli_paket_metni())
            bulundu, rc, cikti = _kos(
                S_UDF, ["--girdi", taslak, "--cikti", udf_cikti]
                + (["--dis-gonderim-onayi"] if dis_onay else []), kok)
            if not bulundu:
                _alt_cikti_yaz(cikti)
                print("    [ATLA→BLOK] script bulunamadı — FAIL-CLOSED: UDF üretilemedi "
                      "(kurucu kural: varsayılan çıktı UDF; atlamak için --udf-yok kullan).")
                atlanan.append("(+) udf_yaz.py")
                kapilar_makbuz.append({"ad": "(+) UDF ÜRETİMİ", "durum": "ATLA", "exit": None})
                print()
                print(CIZGI)
                print("SONUÇ: TÜM KAPILAR AÇIK ama UDF ÜRETİLEMEDİ (script bulunamadı) — "
                      "kurucu kural gereği bu bir TESLİM ENGELİDİR.")
                if atlanan:
                    print("Not — atlanan kapı(lar): " + ", ".join(atlanan) + ".")
                print(CIZGI)
                _makbuz_yaz(kok, _makbuz_taban(
                    a, taslak, kok, kapilar_makbuz, 1, None, "(+) UDF ÜRETİMİ",
                    sebep="udf_yaz.py bulunamadı (FAIL-CLOSED)"), basarili=False)
                sys.exit(1)
            _alt_cikti_yaz(cikti)
            if rc != 0:
                print("    [BLOK] UDF üretimi başarısız (exit %s)." % rc)
                kapilar_makbuz.append({"ad": "(+) UDF ÜRETİMİ", "durum": "BLOK", "exit": rc})
                print()
                print(CIZGI)
                print("SONUÇ: TÜM KAPILAR AÇIK ama UDF ÜRETİLEMEDİ — udf_yaz.py çıktısına bak.")
                if atlanan:
                    print("Not — atlanan kapı(lar): " + ", ".join(atlanan) + ".")
                print(CIZGI)
                _makbuz_yaz(kok, _makbuz_taban(
                    a, taslak, kok, kapilar_makbuz, 1, None, "(+) UDF ÜRETİMİ",
                    sebep="udf_yaz.py üretimi başarısız (exit %s)" % rc), basarili=False)
                sys.exit(1)
            udf_uretildi = os.path.isfile(udf_cikti)
            kapilar_makbuz.append({"ad": "(+) UDF ÜRETİMİ", "durum": "OK", "exit": rc})
            print("    [OK] UDF üretildi.")

        # ── GÖREV 3/4/5 — UDF TESLİM KAPILARI: mühür-tazelik → yerel-damga →
        # şekil (kenar 42.52) → mühür üret/güncelle + doğrula. "Üretilen .udf
        # doğrulanmadan YÜKLENMEZ" kuralının mekanik karşılığı. ───────────────
        _bolum("[++] UDF TESLİM KAPILARI — PROV tazelik / yerel-damga / şekil / mühür")

        def _udf_red(durdu_ad, sebep_metni):
            print("    [BLOK] %s" % sebep_metni)
            kapilar_makbuz.append({"ad": durdu_ad, "durum": "BLOK", "exit": 1})
            print()
            print(CIZGI)
            print("SONUÇ: TESLİM DURDURULDU — %s" % sebep_metni)
            print(CIZGI)
            _makbuz_yaz(kok, _makbuz_taban(
                a, taslak, kok, kapilar_makbuz, 1, None, durdu_ad,
                sebep=sebep_metni,
                ekstra={"udf_devralindi": udf_devralindi,
                        "kenar_duzeltildi": kenar_duzeltildi,
                        "sekil_imzali_sapma": sekil_imzali_sapma,
                        # B4 — UDF-kapısı RED'lerinde de advisory tamamlanır
                        "advisory_denetimler": _advisory_denetimler(taslak, kok)}),
                basarili=False)
            sys.exit(1)

        # (i) mevcut mühür okunur; YEREL-DAMGA (GÖREV 4) yeniden mühürlemeden
        # ÖNCE denetlenir — aksi hâlde suç delili kendi elimizle silinirdi.
        # B5b — E-İMZA MÜHÜR HALKASI: teslim-sınıfı UDF'de sign.sgn varsa
        # imza, dosyanın baytlarını değiştirmiştir; imza-öncesi mühürle sha
        # uyuşmazlığı BAYAT değil TÜREV'dir. was_derived_from zinciri kurulmuş
        # e-imzali-nusha mührü → YEŞİL; kurulmamışsa "imzalı türev mühürsüz"
        # uyarısı + best-effort e-imzali-nusha mührü ((iv)'te basılır).
        imzali = _udf_imzali_mi(udf_cikti)
        e_imza_turev = False    # (iv)'te e-imzali-nusha mührü basılacak mı
        imza_oncesi_sha = None  # was_derived_from zincirinin kaynağı
        prov_yolu = udf_cikti + ".prov.json"
        muhur_kaydi = None
        if os.path.isfile(prov_yolu):
            try:
                with open(prov_yolu, encoding="utf-8") as f:
                    muhur_kaydi = json.load(f)
            except Exception as e:
                _udf_red("(+) PROV-TAZELİK",
                         "mühür (.prov.json) OKUNAMADI (%s) — güvenilmez mühürle "
                         "teslim YOK (fail-closed)" % e)
            uretici = str(muhur_kaydi.get("was_generated_by") or "")
            if "yerel" in uretici.lower():
                _udf_red("(+) YEREL-DAMGA",
                         "YEREL-MOTOR ÜRÜNÜ TESLİME GİREMEZ — üretilen .udf "
                         "doğrulanmadan yüklenmez kuralı (372 A/B hükmü: suçlu "
                         "yerel-motor content.xml; was_generated_by=%r)" % uretici)
            # (ii) GÖREV 3 — PROV-TAZELİK: mühürdeki sha güncel sha ile uyuşmalı
            guncel_sha = _sha256_dosya(udf_cikti)
            if muhur_kaydi.get("artifact_sha256") != guncel_sha:
                if imzali:
                    # B5b — sign.sgn'li dosyada uyuşmazlık = TÜREV (bayat değil)
                    imza_oncesi_sha = muhur_kaydi.get("artifact_sha256")
                    e_imza_turev = True
                    print("    [UYARI] imzalı türev mühürsüz — sign.sgn tespit "
                          "edildi; sha uyuşmazlığı BAYAT değil TÜREV sayıldı "
                          "(imza-öncesi mühür %s…). Best-effort e-imzali-nusha "
                          "mührü basılacak (was_derived_from = imza-öncesi sha)."
                          % str(imza_oncesi_sha or "?")[:12])
                    _istisna_kaydi_dus(
                        kok, "dogrulama-toleransi", _goreli_guvenli(kok, udf_cikti),
                        "sign.sgn'li imzalı türev: sha uyuşmazlığı PROV-BAYAT "
                        "RED'i yerine TÜREV toleransıyla geçirildi; e-imzali-nusha "
                        "mührü was_derived_from=%s… ile basıldı"
                        % str(imza_oncesi_sha or "?")[:12])
                else:
                    _udf_red("(+) PROV-TAZELİK",
                             "PROV-BAYAT: mühürdeki sha güncel dosyayla uyuşmuyor "
                             "(mühür %s… ≠ şimdiki %s…) — 372 kanıtı: cikti/10 mührü "
                             "bayat kalmıştı; bayat mühürle teslim YOK"
                             % (str(muhur_kaydi.get("artifact_sha256", "?"))[:12],
                                str(guncel_sha or "?")[:12]))
            elif (imzali and muhur_kaydi.get("entity_type") == "e-imzali-nusha"
                    and muhur_kaydi.get("was_derived_from")):
                print("    [OK] e-imzalı nüsha — was_derived_from zinciri kurulmuş, "
                      "mühür taze (sha uyumlu) ve yerel-damgasız (YEŞİL).")
            else:
                print("    [OK] mühür taze (sha uyumlu) ve yerel-damgasız.")
        elif imzali:
            # B5b — imzalı ama HİÇ mühürsüz: zincir kurulamıyor (imza-öncesi
            # sha bilinmiyor) — uyarı + best-effort e-imzali-nusha mührü.
            e_imza_turev = True
            print("    [UYARI] imzalı türev mühürsüz — sign.sgn var ama mühür yok; "
                  "imza-öncesi sha bilinmediğinden was_derived_from zinciri "
                  "KURULAMADI. Best-effort e-imzali-nusha mührü basılacak.")
            _istisna_kaydi_dus(
                kok, "dogrulama-toleransi", _goreli_guvenli(kok, udf_cikti),
                "sign.sgn'li imzalı türev mühürsüz bulundu; best-effort "
                "e-imzali-nusha mührü was_derived_from=None ile basıldı "
                "(imza-öncesi sha bilinmiyor)")
        else:
            print("    [BILGI] mühür yok — şekil kapısından sonra OTOMATİK "
                  "mühürlenecek (mühürsüz teslim fiziksel olarak imkânsız).")

        # (iii) GÖREV 5 — ŞEKİL KAPISI: pageFormat 4 kenar 42.52 pt (Yönetmelik
        # 2646 m.8); değilse udf_yaz'ın GERÇEK yamasıyla düzeltilir (AB3 tanığı:
        # bu yama UYAP'ta açılan dosya üretir), düzeltilemezse RED.
        uy_mod = _udf_yaz_modulu()
        kenar_pt = getattr(uy_mod, "_KENAR_PT", _KENAR_PT_YEDEK) if uy_mod else _KENAR_PT_YEDEK
        xml = _udf_content_xml(udf_cikti)
        if xml is None:
            _udf_red("(+) ŞEKİL", "content.xml okunamadı — şekil denetimi "
                     "yapılamadı (fail-closed)")
        if not _kenarlar_uygun_mu(xml, kenar_pt):
            if e_imza_turev:
                # E-İMZA GUARD (v0.5.8.5 — 1. dalga ajan bulgusu): imzalı
                # nüshayı yamalamak zip'i yeniden yazar ve e-imzayı BOZAR.
                # Yama YOK, RED YOK (karar avukatındır — dosya zaten imzalı);
                # sapma GÖRÜNÜR uyarı + makbuz alanı + istisna defteri kaydı.
                print("    [UYARI] imzalı nüsha (sign.sgn) kenarları %s pt "
                      "DEĞİL — kenar yaması e-imzayı bozacağı için "
                      "UYGULANMADI. Düzeltme imza ÖNCESİ sürümde yapılıp "
                      "yeniden imzalanmalıdır." % kenar_pt)
                _istisna_kaydi_dus(kok, "dogrulama-toleransi",
                                   os.path.relpath(udf_cikti, kok),
                                   "imzalı nüshada kenar sapması — yama "
                                   "e-imzayı bozacağından uygulanmadı")
                sekil_imzali_sapma = True
            else:
                kenar_fn = (getattr(uy_mod, "_sayfa_kenari_yonetmelik", None)
                            if uy_mod else None)
                if kenar_fn is None:
                    _udf_red("(+) ŞEKİL", "pageFormat kenarları %s pt değil ve "
                             "udf_yaz._sayfa_kenari_yonetmelik yüklenemedi — "
                             "DÜZELTİLEMEDİ" % kenar_pt)
                print("    [BILGI] %s" % kenar_fn(udf_cikti))
                xml = _udf_content_xml(udf_cikti)
                if xml is None or not _kenarlar_uygun_mu(xml, kenar_pt):
                    _udf_red("(+) ŞEKİL", "pageFormat 4 kenar %s pt'ye "
                             "DÜZELTİLEMEDİ — düzeltilemeyen şekil teslime "
                             "giremez" % kenar_pt)
                kenar_duzeltildi = True
                print("    [OK] kenarlar düzeltildi (4x%s pt) — makbuza "
                      "yazıldı." % kenar_pt)
        else:
            print("    [OK] pageFormat 4 kenar %s pt (Yönetmelik 2646 m.8)." % kenar_pt)
        for istisari in _sekil_istisari_uyarilar(xml):
            print("    [İSTİŞARİ] %s (kapı KAPATMAZ)" % istisari)

        # (iv) GÖREV 3 devamı — MÜHÜR: hiç yoksa teslim_paketi KENDİSİ üretir;
        # kenar yaması sha'yı değiştirdiyse GÜNCELLER (bayat mühür bırakma).
        mm = _muhur_modulu()
        if mm is None:
            _udf_red("(+) MÜHÜR", "muhur_yaz.py yüklenemedi — mühürsüz teslim "
                     "YOK (fail-closed)")
        if muhur_kaydi is None or kenar_duzeltildi or e_imza_turev:
            try:
                if e_imza_turev:
                    # B5b — imzalı türev: e-imzali-nusha mührü (was_derived_from
                    # = imza-öncesi sha; bilinmiyorsa None kalır). Kardeş modül
                    # eski sürümse (helper yok) aynı şema muhur_uret ile kurulur
                    # ('opsiyonel yeni bayraklara güvenme' notu — fail-open değil,
                    # aynı kayıt her iki yoldan da üretilir).
                    e_fn = getattr(mm, "e_imza_muhur_uret", None)
                    if e_fn is not None:
                        yeni_kayit = e_fn(kok, udf_cikti, imza_oncesi_sha,
                                          girdiler=[taslak],
                                          arac="teslim_paketi (e-imza halkası)")
                    else:
                        yeni_kayit = mm.muhur_uret(
                            kok, udf_cikti, "e-imzali-nusha",
                            "e-imzali-nusha:%s" % os.path.basename(udf_cikti),
                            [taslak], onceki=imza_oncesi_sha,
                            arac="teslim_paketi (e-imza halkası)")
                else:
                    onceki = (muhur_kaydi.get("artifact_sha256")
                              if (muhur_kaydi and kenar_duzeltildi) else None)
                    yeni_kayit = mm.muhur_uret(
                        kok, udf_cikti, "dilekce_udf",
                        "dilekce:%s" % os.path.basename(udf_cikti),
                        [taslak], onceki=onceki,
                        arac="teslim_paketi (html2udf zinciri)")
                prov_dosya, muhur_hata = mm.muhur_yaz(kok, udf_cikti, yeni_kayit)
            except Exception as e:
                prov_dosya, muhur_hata = None, str(e)
            if muhur_hata:
                _udf_red("(+) MÜHÜR", "mühür YAZILAMADI (%s) — mühürsüz teslim "
                         "fiziksel olarak imkânsız" % muhur_hata)
            print("    [OK] mühür %s: %s" % (
                "basıldı (e-imzalı nüsha, best-effort)" if e_imza_turev
                else ("GÜNCELLENDİ (kenar yaması sonrası)" if muhur_kaydi
                      else "üretildi"),
                os.path.basename(prov_dosya)))
        if mm.dogrula(udf_cikti) != 0:
            _udf_red("(+) MÜHÜR", "mühür doğrulaması BAŞARISIZ — mühür↔dosya "
                     "uyuşmazlığıyla teslim YOK")
        kapilar_makbuz.append({"ad": "(++) UDF TESLİM KAPILARI", "durum": "OK", "exit": 0})

    # ── v0.5.10 — FİLO-TAZELİK KAPISI (BLOKLAYICI; 307-K1/K2 kilidi) ───────
    # Seçili aday (++) kapısından geçti; ama 307 kanıtladı ki teslim edilen
    # ürün SEÇİLİ olmayabilir. Dava kökü + 40-UYAP'taki TÜM teslim-sınıfı
    # UDF'ler burada mühür-tazelik hükmünden geçer; bayat/mühürsüz-ürün → RED.
    _bolum("[+++] FİLO-TAZELİK KAPISI — kök + %s (v0.5.10; 307-K1/K2)"
           % UYAP_DIZIN_ADI)
    filo_sorunlar, filo_uyarilar, filo_kayitlar = _filo_tazelik_denetimi(kok)
    for fu in filo_uyarilar:
        print("    [UYARI] %s" % fu)
    for fk in filo_kayitlar:
        if fk["muhur"] in ("taze", "turev"):
            print("    [OK] %s — mühür %s (sha %s…)"
                  % (fk["dosya"], fk["muhur"], fk["sha12"]))
    if filo_sorunlar:
        for fs in filo_sorunlar:
            print("    [BLOK] %s" % fs)
        kapilar_makbuz.append({"ad": "(+++) FİLO-TAZELİK", "durum": "BLOK",
                               "exit": 1})
        print()
        print(CIZGI)
        print("SONUÇ: FİLO-TAZELİK RED — teslim-sınıfı ürünlerden en az biri "
              "mühürsüz/bayat (üstte [BLOK] satırları).")
        print(CIZGI)
        _makbuz_yaz(kok, _makbuz_taban(
            a, taslak, kok, kapilar_makbuz, 1,
            (udf_cikti if udf_uretildi else None), "(+++) FİLO-TAZELİK",
            sebep="; ".join(filo_sorunlar)[:500],
            ekstra={"teslim_sinifi_urunler": filo_kayitlar}),
            basarili=False)
        sys.exit(1)
    kapilar_makbuz.append({"ad": "(+++) FİLO-TAZELİK", "durum": "OK",
                           "exit": 0})
    gecen.append("(+++) filo-tazelik")

    # ── GÖREV 6 — TAZELİK BİLGİ KAPISI (advisory; kapı KAPATMAZ) ────────────
    tazelik_uyarilari = _tazelik_uyarilari_topla(kok)
    _tazelik_bolumu_yazdir(tazelik_uyarilari)

    # ── B-5 (v0.5.18) — GRAF KAPISI ADVISORY (K2 sorusu teslimde yeniden) ───
    # Avukat kararı (2026-10-07): zincirde bir halka değişince (çevrimli graf)
    # teslimde GÖRÜNÜR UYARI — makbuzda satır; teslimi DURDURMAZ.
    graf_kapisi = _graf_kapisi_advisory(kok)
    _bolum("[g] GRAF KAPISI — advisory (K2 sorusu teslimde yeniden; kapı KAPATMAZ — "
           "avukat kararı 2026-10-07)")
    _graf_kapisi_yazdir(graf_kapisi, onek="    [ADVISORY] graf kapısı")
    print("    [BILGI] makbuza `graf_kapisi` olarak geçti; karar avukatın.")

    # ── v0.5.18 Faz B — İFŞA DURUMU (advisory; teslimi DURDURMAZ — Ruling 11) ──
    # Avukat talimatı (2026-10-07): karşı tarafın gizli talimatı dilekçeye girsin. Makbuz,
    # bölümün dilekçede olup olmadığını / bilinçli atlandığını / denetlenemediğini taşır.
    ifsa_durumu = _ifsa_durumu(kok, taslak)
    _bolum("[if] İFŞA DURUMU — advisory (gizli_talimat_ifsa; kapı KAPATMAZ — karar avukatın)")
    print("    [%s] %s" % (ifsa_durumu["seviye"], ifsa_durumu["satir"]))
    print("    [BILGI] makbuza `ifsa_durumu` olarak geçti.")

    # ── A2 (v0.5.9 ÇIKTI ŞEMASI) — 40-UYAP dış-çıktı dizini (ADVISORY) ──────
    # YEŞİL makbuz kesiliyor → dava kökünde muhatap-nötr dış-çıktı dizini
    # doğar; ürün KOPYALARI (asıl yerinde kalır) + damgalı makbuz-kopyası.
    # Kopya hatası teslimi KIRMAZ (görünür uyarı; exit değişmez). RED
    # yollarında bu blok HİÇ koşmaz (makbuz RED/yokken 40-UYAP üretilmez).
    _bolum("[40] DIŞ-ÇIKTI ŞEMASI — %s (advisory; kapı DEĞİL)" % UYAP_DIZIN_ADI)
    uyap_kopya, uyap_urun_kopyalari, uyap_uyarilar = _uyap_disa_kopya(
        kok, taslak, udf_cikti, udf_uretildi and not a.udf_yok)
    if uyap_kopya is not None:
        print("    [OK] %s/ kuruldu — muhatap-nötr dış-çıktı dizini "
              "(UYAP'a yükleme dahil DIŞA giden her şey buradan)." % UYAP_DIZIN_ADI)
        for k in uyap_urun_kopyalari:
            print("    [OK] ürün kopyası: %s (asıl yerinde — tek-nüsha ilkesi)" % k)
        if not uyap_urun_kopyalari:
            print("    [BILGI] kopyalanacak ürün yok (--udf-yok ya da ürün "
                  "bulunamadı) — dizinde yalnız makbuz-kopyası olacak.")
    for u in uyap_uyarilar:
        print("    [UYARI] %s" % u)

    # v0.5.18 (saha testleri) — AVUKAT KARARI BEKLEYEN (advisory; teslimi DURDURMAZ).
    akb_alani = _avukat_karari_bekleyen_alani(kok)
    _bolum("[ak] AVUKAT KARARI BEKLEYEN — advisory (karar avukatın; kapı KAPATMAZ)")
    if akb_alani["sayi"] is None:
        print("    [ADVISORY] DENETLENEMEDİ — bekleyen kalem listesi okunamadı; 'yok' SAYILMAZ.")
    elif akb_alani["sayi"]:
        for k in akb_alani["kalemler"]:
            print("    [BEKLİYOR] %s" % k)
    else:
        print("    [OK] avukat kararı bekleyen kalem yok.")
    print("    [BILGI] makbuza `avukat_karari_bekleyen` olarak geçti.")

    # v0.5.18 (Fable denetimi T2) — udf_yaz'ın bıraktığı `.DOGRULANMADI` işareti (üretim de
    # devralma da) sonuç satırını niteler ve makbuza girer; teslimi DURDURMAZ.
    udf_isaret = _udf_dogrulanmadi_isareti(udf_cikti) if udf_uretildi else None
    print()
    print(CIZGI)
    print(_teslime_hazir_satiri(udf_isaret, bekleyen=akb_alani["sayi"]))
    print(CIZGI)
    print("Açılan engelleyici kapı(lar): " + (", ".join(gecen) if gecen else "—") + ".")
    print("Üretilen / ilgili dosyalar:")
    print("   - Taslak : %s" % taslak)
    if udf_uretildi:
        print("   - UDF    : %s" % udf_cikti)
        if udf_isaret:
            print("   - UYARI  : %s — resmî okuyucu dosyayı doğrulayamadı" % udf_isaret)
    elif a.udf_yok:
        print("   - UDF    : (üretilmedi — --udf-yok istekle)")
    else:
        print("   - UDF    : (üretilemedi — udf_yaz.py yok/atlandı)")
    if atlanan:
        print("UYARI — script bulunamadığı için ATLANAN kapı(lar): " + ", ".join(atlanan) + ".")
        print("        Bu kapılar DENETLENMEDİ; teslimden önce elle doğrula (sessiz geçilmedi).")
    print("Not: bu zincir mekanik kapıların açık olduğunu gösterir; içerik/esas doğruluğu ve")
    print("     nihai göz AVUKATINDIR (oa-kontrol A-listesi muhakeme işidir).")

    makbuz_veri = _makbuz_taban(
        a, taslak, kok, kapilar_makbuz, 0,
        (udf_cikti if udf_uretildi else None), None,
        ekstra={"udf_devralindi": udf_devralindi,        # GÖREV 1
                "kenar_duzeltildi": kenar_duzeltildi,    # GÖREV 5
                "sekil_imzali_sapma": sekil_imzali_sapma,  # v0.5.8.5 e-imza guard
                "tazelik_uyarilari": tazelik_uyarilari,   # GÖREV 6
                "graf_kapisi": graf_kapisi,               # B-5 (v0.5.18) — advisory
                "ifsa_durumu": ifsa_durumu,               # v0.5.18 Faz B — advisory
                "avukat_karari_bekleyen": akb_alani,      # v0.5.18 saha testleri — advisory
                # v0.5.18 Fable T2 — resmî okuyucu doğrulayamadıysa işaret yolu (yoksa None)
                "udf_dogrulanmadi_isareti": udf_isaret,
                # A2 (v0.5.9) — dış-çıktı şeması izi: makbuz-kopyasının köke-
                # göreli yolu (40-UYAP kurulamadıysa None) + ürün kopyaları
                "uyap_kopya": uyap_kopya,
                "uyap_urun_kopyalari": uyap_urun_kopyalari,
                # v0.5.10 (307-K2): makbuz, SEÇİLİ ürünle sınırlı kalamaz —
                # kök + 40-UYAP'taki TÜM teslim-sınıfı ürünler mühür durumuyla
                # makbuza girer (kopya SONRASI yeniden ölçülür ki 40-UYAP'a az
                # önce düşen kopyalar da kapsansın).
                "teslim_sinifi_urunler": _filo_tazelik_denetimi(kok)[2],
                "filo_uyarilari": filo_uyarilar,
                # v0.5.12 — link zinciri izi: kaynakçadaki linkli/linksiz
                # sayıları makbuza girer; linksiz>0 görünür borçtur.
                "ictihat_kaynakca": kaynakca_alani})
    makbuz_yolu = _makbuz_yaz(kok, makbuz_veri, basarili=True)
    print("TESLİM MAKBUZU  : %s" % makbuz_yolu)
    # A2 — damgalı makbuz-kopyası (advisory: hata teslim exit'ini DEĞİŞTİRMEZ)
    if uyap_kopya is not None:
        try:
            kopya_yolu = _uyap_makbuz_kopyasi_yaz(kok, makbuz_veri)
            print("40-UYAP KOPYASI : %s" % kopya_yolu)
        except Exception as e:
            print("UYARI: %s makbuz-kopyası YAZILAMADI (%r) — teslim GEÇERLİ; "
                  "asıl makbuz: %s" % (UYAP_DIZIN_ADI, e, makbuz_yolu))
    sys.exit(0)


if __name__ == "__main__":
    main()
