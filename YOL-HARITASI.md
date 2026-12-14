# Ortak Avukat — Geliştirme Yol Haritası

> Fable 5 mimari danışmanlığı + Av. Bayram Can Çapar'ın kararları ışığında (2026-07).
> Bu belge canlıdır; tamamlanan maddeler ✅, kalanlar ⏳/⬜ ile işaretlidir.

## DURUM — son (2026-10-12 · v0.6.0)

- **Sürüm 0.6.0 (avukat kararı):** v0.5.18 çizgisinin yayını; vitrin tüm sistemi anlatan
  yeni düzende ("Sistem bir bakışta"). Kod davranışı v0.5.18 çizgisinin son hâliyle aynıdır.
- **Saha turu (PR #8):** iki gerçek saha testinin (icra, ceza) ve bağımsız denetimlerin
  bulguları kapatıldı. Kapatılanlar:
  - halüsinasyon kapısı (dört motor fiilen koşar);
  - avukat onayı, hükmü, şerhi ve kararının sahibi;
  - okunamayan evrak ve Excel (arşiv içi dahil);
  - makbuz–ürün eşleşmesi;
  - Layer 0 çağrı yerinde;
  - kanca katmanı Windows'ta ayakta (Mağaza kısayolu, UTF-8 kod sayfası);
  - Çırak'ın sekiz dersi playbook'larda.

  Tam süit Python 3.14 ve 3.12'de yeşil. Kanca gecikmesinde fark yok (PERFORMANS-STATUS §13).
  Sıçrama ölçütüyle 0.6.0 yok.
- **Sıradaki (v0.5.19):**
  - kaldığı yerden süren alım (kalem önbelleği; seri ve paralel çıktı bayt bayt eşit kalmalı);
  - avukat onayının avukatın kendi mesajına kanıtla bağlanması;
  - döküm kaynak sınıfı;
  - usul satırları kapısı;
  - dosya-içi akıbet bayrağı;
  - ✅ Excel'de gizli satır/sütun ve yazı rengi — 2026-10-15 denetim dalında kapatıldı
    (`tests/test_v0519_excel_gizli_katman.py`); gerçek evrak ölçümü eldeki tek .xls ile sınırlı,
    saha kalibrasyonu açık;
  - avukat kavşağı kapısı;
  - makbuzun nihai UDF özetini taşıması;
  - çapraz denetim önbelleği.
- **Avukat kararı bekleyen:** anayasa m.6 şerh önerisi ("dayanak akıbetiyle ve kapsamıyla anılır").
- **2026-10-15 — bağımsız denetim dalı (`denetim/fable-2026-10-15`, birleştirme kararı avukatın):**
  `<ol start>`, kaynak hijyeni kapısı (ruff + CI `lint`), pyproject sürüm damgası, kök dizin →
  `docs/arsiv/` + bağlantı kapısı, katmanlı README, `.github` güvenlik bildirimi ve PR şablonu;
  ardından v0.5.19 kalemi Excel gizli katmanı (gizli satır/sütun, yazı rengi, `;;;`, punto).
  Bulgular ve plan: [docs/DENETIM-2026-10-15.md](docs/DENETIM-2026-10-15.md). Açık: GitHub açıklaması/etiketleri (B-8), PR #6.
- **2026-10-15 — hibrit teyit kanalı (avukat kararı; dal `teyit/resmi-kaynak-beyaz-listesi`):**
  eklenti MCP sunucusu ilan etmez; teyidin kanıtı resmî portal adresi (beyaz liste) + diske inmiş
  tam metin; model portallara `WebFetch`/`WebSearch` ile ulaşır; canlı metinler kanal-bağımsız.
  **Sıradaki kalem — `oa-kaynak` yerel MCP (resmî portalları saran keşif katmanı):** mevzuat.gov.tr,
  Bedesten, Yargıtay/Danıştay karar arama, UYAP Emsal, AYM bilgi bankaları, Resmî Gazete ve HUDOC'u
  saran, açık kodlu, yerelde koşan arama / sayfalama / tam metin çekme araçları; beyaz liste dışına
  çıkmaz, sorgu Layer 0 süzgecinden geçer, teyit kanıtı yine adres + döküm. Kurulana kadar keşif
  `WebSearch`/`WebFetch` ile. Kurulmadı; tasarım ve kurulum kararı avukatın.
- **2026-10-17 — main'e birleştirme sonrası (aynı dal):** heyet KARAR-3 K-18 … K-26 kapatıldı (WebFetch
  tam-metin ölçütü, kanca ağında WebFetch/WebSearch Layer 0, araç ↔ adres türü, metin artıkları, ZAYIF Excel
  tespiti iç nota, SECURITY, önbellek tavanı); K-17 / K-27 / K-28 / K-29 ayrı onarım oturumunda. Saha metinleri
  anonim ve sayısız ([docs/TESTLER-VE-SAHA-DENEYLERI.md](docs/TESTLER-VE-SAHA-DENEYLERI.md)).
  **Sıradaki — Yargı Pro boşluklarının repoda tamamlanması** (avukat talimatı; kaynak:
  [docs/YARGI-PRO-BOSLUK-ANALIZI-2026-10-15.md](docs/YARGI-PRO-BOSLUK-ANALIZI-2026-10-15.md) §0 sırası):
  (a) metin çelişkileri (oa-musteki-vekili m.260, oa-mudafii:158 kataloğu aşan cümle, oa-pipeline:295 ↔
  anayasa m.1); (b) oa-sure kural kataloğu — ceza / HMK / İİK / AYM-AİHM / yeniden yargılama, her kural resmî
  kaynak teyidiyle ve önce kırmızı testle, teyitsiz kural TEYİT BEKLİYOR; (c) `dilekce_denetim.py` tipleri;
  (d) kayıt katmanı (`--olay`/`--kol`/`--agirlik`, `baglam_cikar.py`, `icra_asama_haritasi.py`);
  (e) oa-ictihat arama bölümleri; (f) `usul_matris.py`. Bilinçli alınmayanlar (plan §4) yeniden açılmaz.

- **2026-11-24 — avukat talimatıyla geliştirme turu (dal `guncelleme/0.6.0-promptlar`; commit ve push kararı avukatın):**
  süre defteri veri kaybı kapatıldı (okunamayan `sureler.json` ezilmez, yazım atomik); ekli daire adı tanınır
  (`DAIRE_RE`); alıntı sadakati motoru (`oa-kontrol/scripts/alinti_sadakat.py` — bağımsız; teslim zincirine bağlanması
  avukat kararı); büro yazım şekli ve kısa hamle kartları (`oa-dilekce/references/buro-yazim-sekli.md`); (a) kaleminin
  müşteki vekili ayağı (CMK m.237 / m.260, resmî metinden teyitli); `tools/pc_hizlandir.ps1` Windows PowerShell 5.1'de
  ayrıştırılır hâle geldi; süre nöbeti açılış kancasına bağlandı ve PreCompact kancası (`hook-sikistirma`)
  eklendi (kanca ağı 7 olay); (b) kaleminin ceza ayağı — süre kataloğu 50 → 63, müdafi ve vekil
  süreleri resmî metinden teyitli, adli tatilde temkinli; dünya taramasından beş desen Türk hukukuna
  uyarlandı (alıntıyı kod kurar, kurgusal dava provası ve ölçüt cetveli, taraf verisi maskeleme,
  kronoloji çizelgesi, sözleşmede metin denetimi ve Word izli değişiklik —
  [docs/DEVSIRME-2026-11-24.md](docs/DEVSIRME-2026-11-24.md)). Ayrıntı: CHANGELOG «Sürümsüz — … (2026-11-24)». **Açık:** (a) kaleminin kalan iki ayağı ve
  (b)–(f); alıntı sadakatinin teslim zincirine bağlanması; süre defterine dosya kilidi; boş girdide «✓» basan iki
  matris motorunun kararı.

- **2026-12-01 … 2026-12-14 — canlı test onarımları, avukat kararları ve push öncesi heyet (dal `guncelleme/0.6.0-promptlar`):**
  alım tamlığı ve bayat künye kapısı; gelen UDF evrakı makbuzsuz üretim sayılmaz; illiyet grafında zincir derinliği ve
  şema uyarıları; ilk canlı testte ölçülen dokuz kusur; dış gönderim onayı (avukat kararı 2026-12-01: müvekkil metni
  dış araca yalnız izin penceresindeki avukat onayıyla, sürüme bağlı, tek kullanımlık); dilekçede açılı tırnak yasağı
  (avukat kararı 2026-12-08); sayı ve kapsam sınırı yok (avukat talimatı 2026-12-14); heyet koşumu ve onarım turu —
  Layer 0 plaka muafiyeti yalnız kurulu atıf biçiminde işler ve muaf atıf ardındaki plakayı yutamaz, uyarı listesi bağlam
  tavanına göre kurulur
  ([docs/heyet/2026-12-14/KARAR.md](docs/heyet/2026-12-14/KARAR.md)). Ayrıntı: CHANGELOG «Ek (…)» paragrafları.
  **Açık:** dış araca gönderimin hafifletilmesi (avukat talimatı 2026-12-14: onay yeterli, bayraksız katı engel
  kalkar — tasarım onayı bekliyor); dış gönderim izninin ret hâlinde kapatılması, kilidin ret listesi ve ikinci dış
  okuma yolu (heyet E-1, G-3, G-5); PR ile altı bacaklı CI ve `main` ile ayrışmanın giderilmesi (U-4, N-8); «commit öncesi süit CI ayarıyla
  da koşulur» kuralı; `--udf-yok` + kökte taslak davranış sorusu; `--baslat`ın var olan defteri sıfırlaması; hat
  açıkken gelen UDF evrakı için e-imza kaydına bakan ayrım; motoru köprüsüz boş grafla koşturan damgalı çıktı;
  istem metinlerinden sayı çıpasının kalkmasının davranış etkisi (ölçülmedi); gönderim öncesi web kapısında plaka ve
  ad-soyad deseni; plaka reddinde iletinin noktalı yeniden yazımı göstermesi ve muafiyetin beyanlı artığı (E-9, G-19);
  uyarı listesi payının ölçü birimi ve belge güvenlik bloğunun sırası (G-21, G-22); plaka muafiyetinde karesel süre
  (G-31) ve muafiyetin geleceği (kalsın, daralsın ya da kalksın — avukat kararı).

## DURUM — 2026-10-08 · v0.5.18 (önceki)

- Son tur (PR #8): zincirleme tepki, iki hukuki kusurun kapatılması, gizli talimat ifşası (Faz A + B), DOCX metin
  sadakati ve tek çözücü kuralı, kurulum motoru, anayasa m.11 ek düzenlemesi — her biri tam süit
  Python 3.14 ve 3.12'de yeşil. Bütünleşme testleri, GATE G analizi ve kanca ölçümü
  (PERFORMANS-STATUS §12) tamam. Sıradaki: son bütün-dal incelemesi; sonra avukatın gerçek dava
  testleri; v0.5.19 (Aşama 4 teyitli sonuçlar toplu; çapraz denetim önbelleği).

## DURUM — 2026-10-06 · v0.5.18 (önceki)
- **Paket v0.5.18:** belge güvenlik kapısı (B-22) ve görünürlük kâhini, OCR v1.9 (sayfa düzeyi yönlendirme, gerçek güven, kritik alan teyidi, yalnız yerel Paddle yönlendiricisi), Yargı PRO uyarlamaları (süre motoru, icra dilekçe ailesi, AYM/AİHM yolu, atıf kapısı), kaynak tüketimi sınırları ve 2026-10-06 kod denetimi düzeltmeleri (R1-R7, R9). CI'a Python 3.14 bacağı ve OCR işine `test_v0518_ocr.py` eklendi.
- **Sıradaki (v0.5.19):** gerçek evrak ölçümleri (kâhin yanlış alarmı, OCR açık 2. geçiş, DENETLENEMEZ oranı — avukat kararıyla bu sürümde yapılmadı); İP-1 teslim zinciri (dönüşüm sonrası HTML sızıntı kapısı, devralmada sürüm şartı); Paddle işçisinde 8 iş parçacığı + kalıcı işçi (ölçümle); hukuki teyit turunun onaylanan sonuçları.

## DURUM — 2026-10-06 · v0.5.17.1 (önceki)
- **Acil güvenlik yaması** (v0.5.18 adayından ayrıldı): B-23 sahipsiz yedek MCP ilanı kaldırıldı; B-19 kurulu önbellekteki `md_udf_html.py` / `kunye_ortak.py` saha yamaları depoya alındı (B-18 iç iz sızıntısı kapandı; B-20 kararı: kaynakça teslim nüshasına girmez). v0.5.18 işi `guncelleme/0.5.18` dalında sürüyor.

## DURUM — 2026-09-12 · v0.5.17 (önceki)
- **Paket v0.5.16 — İki Denetimin İnfazı** (birleşim ucu `10aa5c1`): 2026-09-06 iki dış denetimin reçetesi (K1–K5/G1–G12/H/P/D + A-1..A-28/B-1..B-8) 15 grup dalında uygulandı, hakem + Yargı Pro teyidinden geçti, main'e `--no-ff` birleşti; entegrasyon hizalamaları H1–H5; `aile_dogrula` TEMİZ; süit toplama 2301 (tam süit sonucu STATUS §0).
- **Kodda kapanan yol-haritası maddeleri (aşağıda ✅):** `hesapla_sure.py` adli tatil istisnası (`--adli-tatil-istisna`, ceza/tutuklu rejimi ayrımı; I5 ayrıca aşama tetikli süre sınıfı) · `_oa/` KVKK: senkron klasör uyarısı + şifreli konteyner/cihaz koruması önerisi (D, oa-gizlilik «Senkron klasör riski») — saklama (retention) ritüeli hâlâ açık.
- **Açık:** saha "sonra" ölçümü · push · B-4 filter-repo kararı · udf-cli pin · tarife doldurma · §11 yerel kurulu eklentinin 0.5.16'ya çekilmesi (hook_doktor: kurulu 0.5.9.1 BAYAT).

## DURUM — 2026-08-15 · v0.5.8.4 (önceki)
- **Paket v0.5.8.4** (`fc9cb31`) — zincirin **ilk yeşil CI** koşusu; iki saha koşusu (447 vergi + 372 aile/mal rejimi) ve 5 kollu adli analiz v0.5.8.4 infazıyla kapandı; tam süit 1048 yeşil / 1 tasarımsal atlama; sırada v0.5.8.4'ün kendi saha provası.
- **K4 KAPANDI:** gerçek dosyada uçtan uca prova + UDF gerçek UYAP editör teyidi yapıldı (ilk tam koşu, e-imzalı nüsha ölçümü v0.5.7.2, 372'de kenar-yaması A/B testi).

### (arşiv — v0.5.0 sign-off dönemi)
- **Fable↔Sonnet ultracode döngüsü: 4 tur, YAKINSADI.** Bulunan+düzeltilen kritik/yüksek: İYUK m.8/3 tarih hatası, kunye_teyit karar-no çıkaramama, oa_ingest önbellek sessiz külliyat bozulması, süre çıpası uyumsuzluğu, SKILL placeholder çökmesi.
- **Doğrulanmış:** aile_dogrula exit 0 · pytest 57+ · 22 script derleniyor · paket **v0.5.0** (plugin.json = marketplace.json, mekanik denetimli). *(arşiv — o günkü sayılar; güncel sayım `tests/README.md` OA-SUIT-SAYISI ve `ls plugins/ortak-avukat/skills/*/scripts`)*
- **Fable sign-off: KOŞULLU ONAY.** Kapatıldı → **K2** (marketplace bayatlığı + aile_dogrula manifest sürüm denetimi), **K3** (gizlilik m.6 sözlüğü genişletildi — HIV/hastane/kanser/hükümlü/uyuşturucu artık DENY), **description ≤800** (oa-kiyas/oa-sure/oa-usta tıraşlandı), **kapı pytest'leri** (aile_dogrula/teslim_paketi/sure_nobetci/oa_metrik/capraz_denetim).
- **Açık koşullar (bkz. Fable sign-off):** **K1** — kurulu kopyalar bayat/mükerrer (repo `.claude/plug-in/...` ≠ çalışan araç `.claude/plugins/cache/...0.3.20`; git init + reinstall gerekli); **K4** — gerçek dosyada uçtan uca prova + UDF gerçek UYAP testi.

## MUTABAKAT — 2026-08-11 (test fork provası; kod↔kutu eşleştirmesi)

> Semantica uyarlama analizi (bkz. `_gorus/semantica-uyarlama.md`) bu belgenin
> DURUM bloğunun v0.5.0 döneminde kaldığını, birçok ⬜ kutunun kodda fiilen
> bitmiş olduğunu satır kanıtıyla gösterdi. Aşağıdaki işaretler koda karşı
> MEKANİK doğrulanarak güncellendi (kanıt satırları not düşüldü). Paket bugün
> **v0.5.7.5** (plugin.json = marketplace.json).

**Koda karşı doğrulanan durum (2026-08-11):**
- ✅ **§6-B delta körlüğü — 4/4 kalem yapılmış:** KÜNYE BAYAT uyarısı (tam_tur.py:43,77,92),
  silinen raporu (tam_tur.py:387-400), sha imzası (tam_tur.py:121,372), delta-yutma engeli.
- 🔶 **§6-C — (i) append-only JSONL ✅ (pipeline_kayit.py:6,14) + (ii) `--kok` ✅
  (pipeline_kayit.py:27-39); (iii) "alt-ajan oturum-ac ÇAĞIRMAZ" doktrin cümlesi
  SKILL.md'de BULUNAMADI → AÇIK.**
- ✅ **§6-F kendi-kendini-teyit deliği:** `_oa/cikti` teyit kaynağı değil + MERCİ katmanı
  (kunye_teyit.py:38-49,123).
- 🔶 **§6-K description tıraşı:** kaba ölçümde yalnız çekirdek `ortak-avukat` ~800-819
  sınırında; kalan parçalar ≤800 → büyük ölçüde yapılmış, çekirdek ayrıca ölçülmeli.
- ✅ **§7 Fikir 1 (MCP döküm diski):** `_oa/teyit/dokum/` + oa_hafiza.py cmd_teyit.
- ✅ **§7 Fikir 2 (teslim paketi):** `oa-kontrol/scripts/teslim_paketi.py` mevcut + testli.
- ✅ **§7 Fikir 3 (süre nöbetçisi):** `oa-sure/scripts/sure_nobetci.py` mevcut + testli.
- ✅ **P1 dilekce_denetim.py / sureler.json çıpası / kunye_teyit+tam_tur bağlama /
  ajan-brif enjeksiyonu:** hepsi kodda (dilekce_denetim.py mevcut; oa_hafiza.py
  cmd_sure_flag:1205; teslim_paketi zinciri + Gate-G; §5'te zaten ✅).

**Güncellenmiş öncelik sırası (bayat "Fable öncelik sırası"nın yerine):**
1. ✅ **K4 — gerçek dosyada uçtan uca prova + UDF gerçek UYAP `format_id` testi** — KAPANDI (ilk tam koşu + gerçek e-imzalı nüsha ölçümü + 372 UYAP editör A/B testi).
2. §6-C(iii) doktrin cümlesi (SKILL.md'ye tek paragraf) + K1 canlı ölçüm (kurulu kopya senkronu).
3. `hesapla_sure.py` v3+ (HMK m.103/104 adli tatil istisnası — bilinen tek somut hukuki-hata riski).
4. P2: ortak kimlik uzayı (el-ID + FK denetçisi — `--json` ayağı 4 motorda tamam, bu fork'ta
   usul_matris'e de eklendi).

## 0. Onaylanan tasarım kararları (kurucu direktifler)

| # | Karar | Sonuç |
|---|---|---|
| Hedef kitle | Öncelikle avukatın kendisi; dağıtım optimizasyonu YOK | Kişisel araç önceliği |
| Dava tipi | Çok geniş; tipe-özgü yaklaşım İSTENMİYOR | "Tüm Türk hukuku" örnekleme ilkesi korunur |
| **TAM TUR** | İstisnasız tam tur; ama **bir kez** → kayıt belgesi → sonra **delta** | `tam_tur.py` ile mekanikleşti ✅ |
| Subagent | Aile tam turu **subagent'larla eşgüdümlü/paralel** yürütmeli | oa-pipeline doktrini aktifleştirildi ✅ |
| MCP | **Yalnız YargıPro** | Tek içtihat kaynağı |
| OCR | Çıta MUTLAK; okunamayan evrak listelenir + avukata bildirilir | oa-ingest zaten böyle ✅ |
| Çıktı | Aksi istenmedikçe **UDF** | `udf_yaz.py` eklendi ✅ |
| Anayasa | Tekilleştirme faydalı + **mekanik kapı** | dedup + aile_dogrula kapısı ✅ |
| Model/efor | **Kullanıcı tercihi** (dayatma kaldırıldı) | çekirdek+anayasa+pipeline güncellendi ✅ |
| Süre | `sureler.json` + dış takvim eşgüdümü; `event_create` YOK | çıktı düzeltildi ✅ |
| Release kapısı | `aile_dogrula` + `pytest` zorunlu | CI kuruldu ✅ |
| Otomasyon sınırı | Serbest; **tek katı sınır: müvekkil aleyhine dış çıktı ASLA** | anayasa §6 (mevcut) |
| Dilekçe | Avukata yakışan tertip-düzen | `dilekce_denetim.py` (P1) |
| oa-arsiv | Pratik faydası düşük (her dosya arşive giremez) | Deprioritize (P2/opsiyonel) |

## 1. YAPILDI — bu oturum (Windows'ta fiilen test edildi)

**P0 — kırık onarımı (sistem artık Windows'ta çalışıyor):**
- ✅ **Windows UTF-8 çökmesi** — 15 scriptin tümüne `__OA_UTF8_GUARD__`; hepsi cp1254'te çökmeden çalışıyor.
- ✅ **`gizlilik_tara.py` v2** — balanced-mod bug'ı (KVKK m.6 sessiz ALLOW) kapandı; fail-closed (hata→DENY exit 2); TCKN checksum + kart Luhn; `--maskele`; importable `tara()/maskele()`. Test: strict→DENY, balanced→ASK, TCKN/Luhn→DENY.
- ✅ **`oa_ingest.py` v1.1** — `.eyp` desteği (+ içinden PDF/UDF/TIFF/DOCX); göreli-yol çakışma çözümü; metin-PDF sayfa ayraçları; subprocess UTF-8; bilinmeyen uzantı künyeye (sessiz atlama sıfır).
- ✅ **`manifest_olustur.py` v2** — `_oa`/`.claude`/`__pycache__` dışlama; `--mutabakat` (ingest künyesiyle sayım mutabakatı).
- ✅ `python3→python` (Windows) tüm .md/.py'de; oa-ingest description 1184→992 (paketleme engeli kalktı).

**Yeni yetenekler:**
- ✅ **`tam_tur.py`** — TAM TUR yaşam döngüsü (durum/başlat/kaydet/delta/ekle). Snapshot = ingest künye imzaları; delta = ölçümle saptanan yeni evrak. Uçtan uca test edildi.
- ✅ **`udf_yaz.py`** — markdown/metin → geçerli `.udf` (ZIP+content.xml, offset bütünlüğü); round-trip `udf_metin.py` ile doğrulandı. (Gerçek UYAP'ta `format_id` test edilmeli — bkz. P1.)
- ✅ **`kunye_teyit.py`** — atıf/künye doğrulama kapısı: taslaktaki içtihat+mevzuat atıflarını çıkarır, teyit kütüğü/döküm ile çaprazlar, teyitsiz varsa exit 1. OCR ⚠ şerhi, m.49≠m.51 ayrımı.
- ✅ **Test + CI** — `pytest` (15 test geçiyor: gizlilik + hesapla_sure altın vakaları), `requirements.txt`, `pyproject.toml`, `.github/workflows/ci.yml` (windows+ubuntu matrix; release kapısı = pytest + aile_dogrula).

**Anayasa tekilleştirme (Bulgu 6 + dedup):**
- ✅ Çelişki çözüldü: çekirdek §0 + oa-pipeline Kural 1 harmonize (token verimliliği = yalnız mekanik katman; muhakemede asla).
- ✅ **`ortak-avukat/references/anayasa.md`** = tek kaynak (10 anayasal blok).
- ✅ 19 yaprak parçadan 3 boilerplate blok (Örnekleme/Çaba-token/Doğaçlama) kaldırıldı → tek işaretçi (yedek alındı).
- ✅ **Mekanik kapı** (`aile_dogrula.py`): eski model metni yasak + tek-kaynak işaretçisi zorunlu + anayasa.md mevcut; exit 0.
- ✅ Pipeline **aktif subagent orkestrasyonu** doktrini (fan-out/zincir/eşgüdüm + ajan-brif anayasa taşır).

## 2. P1 — sıradaki öncelikler (kısa vadeli)

- ✅ **UDF çıktısını pipeline'a bağla** — UDF hattı teslim paketinde (`md → UDF-HTML → npx html2udf`, fail-closed, v0.5.5); gerçek UYAP editör teyidi yapıldı (v0.5.7.2 e-imzalı nüsha + 372 A/B testi). v0.5.8.4: elle-UDF engeli 3 katman + üretim makbuzu.
- ✅ **`dilekce_denetim.py`** — kodda + testli; [F]/[G4]/[G5]/[H]/[I]/[J]/[K] kapıları sürüm sürüm eklendi.
- ✅ **`hesapla_sure.py` v3+** — adli tatil istisnası kodda (`--adli-tatil-istisna`; ceza kolunda CMK m.331 rejimi HMK m.104'ten ayrıldı), `--uets` +5, kural tablosu JSON, `--json`; v0.5.16/I5: **aşama tetikli süre sınıfı** (`tur: asama`, `sure_nobetci` [≡] bloğu, `oa_hafiza.py sure-flag --asama`). ⏳ Kalan: tatilde görülen iş kataloğunun (nafaka/işçi vb.) kural tablosuna otomatik bağlanması — bugün bayrak avukat kararıyla verilir.
- ✅ **`sureler.json` mekanik çıpası** — `oa_hafiza.py sure-flag` yazar; oturum açılışında `sure_nobetci.py` refleksi zorunlu (GEÇMİŞ/BUGÜN/D-7 → exit 3).
- ✅ **kunye_teyit + tam_tur'u pipeline defterine bağla** — `teslim_paketi.py` zinciri + Gate-G (bkz. MUTABAKAT).
- ✅ **`ajan-brif` anayasa enjeksiyonu** — yapıldı (bkz. §5).

## 3. P2 — olgunlaştırma (orta vadeli)

- ⏳ **`_oa/` KVKK yaşam döngüsü** — ✅ v0.5.16/D: **senkron klasör riski** (`oa_hafiza.py init` görünür uyarı + `_oa/defter/senkron-uyari.json` + DURUM.md; oa-gizlilik «Senkron klasör riski» — şifreli konteyner/cihaz koruması önerisi P1'e alındı); ⬜ dosya kapanınca **saklama** (retention) ritüeli hâlâ açık.
- ⬜ **Arşiv anonimleştirme mekanik kapısı** — `arsiv-yerel → genel` terfisinde gizlilik kütüphanesiyle isim/TCKN taraması; dosya adında esas-no KABUL. (oa-arsiv düşük öncelik; kapı hafif tutulur.)
- ✅ **graf/vakia/kiyas şema birleşimi + `--json`** — `--json` dört motorda + `usul_matris`'te; ilk gerçek tüketici `DURUM.md` advisory bağlantısı (v0.5.8 öncesi, `216e343`); ortak kimlik tarafında **özne eşleştirici M9 motoru** (`ozne_eslestirici.py`, v0.5.8) `oa-vakia` tetiğine bağlandı (v0.5.8.4).
- ✅ **`oa_metrik.py`** — kodda (v0.5.5'ten beri); analiz token raporu + override/şerh oranı + görünmez-kaçış sayaçları.
- ⬜ **Katman-2 özet indeksi** — ingest sonrası `00-OZET.md` (her md 3-5 satır); büyük klasörde ana bağlam onda bire.

## 4. Kararlar (çözüldü)

- ✅ **Sürüm:** paket 0.5.0, metodoloji v3.20 (tüm işaretçiler tutarlı).
- ✅ **oa-arsiv:** kaldırıldı; ders/öğrenme işlevi `_oa/dersler/` + `oa-usta` damıtmasına devredildi.
- ✅ **Description:** Fable kararı = kısalt (tetik için değil, bakım kırılganlığı + kontrast için). Hedef ≤800, mekanik tavan 850. **Uygulama backlog'da (§6-K).**

## 5. FABLE 5 — 2. tur: düzeltilen kritik bulgular (bu oturum)

- ✅ **oa-arsiv hayaleti `pipeline_kayit.py`** (ADIMLAR 3/10 + SCRIPTLI) — her defteri iki ölü BEKLIYOR satırıyla zehirliyordu; temizlendi.
- ✅ **8 doküman/docstring hayaleti** temizlendi; **aile_dogrula** artık hayalet-parça çapraz referansını HATA sayıyor.
- ✅ **dilekce_denetim olumsuzlama koruması** — "kabul anlamına gelmemek kaydıyla" artık sahte alarm üretmiyor.
- ✅ **ajan-brif anayasa enjeksiyonu** (10 madde; anayasa.md yoksa gömülü özet).

## 6. FABLE 5 — 2. tur: BACKLOG (öncelik sıralı, dosya→değişiklik)

- ✅ **B — tam_tur delta körlüğü:** 4/4 kalem kodda (koda karşı doğrulandı — bkz. MUTABAKAT).
- 🔶 **C — subagent orkestrasyon güvenliği:** (i) append-only JSONL ✅ + (ii) `--kok` ✅; (iii) "alt-ajan oturum-ac ÇAĞIRMAZ" doktrin cümlesi SKILL.md'de hâlâ YOK → açık.
- ✅ **F — kunye_teyit kendi-kendini-teyit deliği:** `_oa/cikti` teyit kaynağı değil + MERCİ katmanı (koda karşı doğrulandı — bkz. MUTABAKAT).
- 🔶 **K — description tıraşı:** 7 parçayı ≤800'e indir (takım-oynar/anayasa-özeti/script-adı çıkar; ayırt edici tetik + olumsuz kapsam + oto-tetik kalsın); `aile_dogrula` eşiğini >850 HATA'ya çek; `tetik-vakalari.md` regresyon listesi.
- 🔶 **G/H/I — küçük sağlamlaştırmalar:** udf_yaz UTF-16 offset ✅ (v0.5.7 yerel motor v2; motor v0.5.8.4'te emekli, offset bilgisi udf-ic-yapi.md'de); gizlilik politika notu + oa_ingest EYP-önbellek kalemleri ölçülmedi → açık.

## 7. FABLE 5 — geliştirme fikirleri (öncelik önerisiyle)

1. **MCP döküm diski** (`_oa/teyit/dokum/`) — oa-ictihat her MCP sonucunu ham diske yazar; kunye_teyit deliğini kapatır + delta'da araştırma tekrarlanmaz.
2. **Teslim paketi kapısı** (`teslim_paketi.py`) — dilekce_denetim→kunye_teyit→gizlilik→defter --denetle→udf_yaz tek komut zinciri.
3. **Süre nöbetçisi** (`sure_nobetci.py`) — oturum açılışında sureler.json'dan D-7/D-3/D-1/GEÇMİŞ uyarısı ("disk pasiftir" zaafını kapatır).
4. **Gelişme→refleks eşleyici** — tam_tur --delta yeni evrağın türünü tahmin edip refleks (ör. "bilirkişi → itiraz süresi") önerir.
5. **Karşı-iddia kapatma denetçisi** — cevap/istinaf taslağı karşı dilekçedeki her iddiaya cevap vermiş mi.
6. **EK eşleyici** — taslaktaki EK-N atıfları manifest evrakıyla eşleşiyor mu.
7. **Dilekçe şablon tek-kaynağı** (`dilekce_sablon.json`) — dilekce_denetim + udf_yaz aynı tertip tanımından okur.
8. **Kapanış dersi damıtıcısı** (`ders_damit.py`) — _oa/dersler kaydını gizlilik kütüphanesiyle anonimlik kapısından geçirir (oa-usta'ya).

**Fable öncelik sırası:** §6-C (defter yarışı + --kok) → §6-B (delta körlüğü) → §6-F (kendi-kendini-teyit) → §6-K (description) → §7-Fikir 2 (teslim paketi) → §7-Fikir 1/3.

---
© 2026 Av. Bayram Can Çapar — FSEK. İzinsiz çoğaltma/dağıtma/türev yasaktır.

---

## İleriye dönük yapısal not

Sistemin şeklini değiştirebilecek (ve bugün bilinçli olarak ertelenmiş) mimari
tartışma ayrı bir belgede durur: [SICRAMA-NOTU.md](docs/SICRAMA-NOTU.md).
