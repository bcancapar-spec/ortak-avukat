# DURUM — Ortak Avukat

**Tarih:** 2026-10-16 · **Sürüm:** 0.6.0 · **Commit:** v0.6.0 = dal `guncelleme/0.5.18`, PR #8 (main `4b2f029` üzerine); dal `denetim/fable-2026-10-15` 2026-10-16'da avukat kararıyla push edildi — PR #9; main'e birleştirme avukatın 2026-10-16 talimatıyla, üçüncü heyet koşumu + şart kapanışı doğrulaması + CI sonrası (bkz. CHANGELOG; [docs/heyet/2026-10-17/KARAR.md](docs/heyet/2026-10-17/KARAR.md))
*(önceki kayıtlar: 2026-10-12 · 0.6.0 · PR #8 — 2026-10-06 · 0.5.18 · dal `guncelleme/0.5.18` — 2026-10-06 · 0.5.17.1 · `4b2f029` — 2026-09-12 · 0.5.17 · `10aa5c1`+ — 2026-08-26 · 0.5.11 · `26bd278` — 2026-08-22 · 0.5.9 · `46bd1d3` — 2026-08-15 · 0.5.8.4 · `fc9cb31` — 2026-08-07 · 0.5.7 · `2804eef` — 2026-08-06 · 0.5.6.1 · `d69187f` — 2026-07-29 · 0.5.5.5 · `a1b9d18`)*

> **2026-12-14 — dal `guncelleme/0.6.0-promptlar`: push öncesi heyet koşumu ve onarım turları** (taban
> `origin/main`, ortak ata `ceffae2`; sürüm numarası değişmedi, 0.6.0; `main`'e birleştirme avukatın ayrı
> kararı). Dalın işi, sırayla: 2026-11-24 geliştirme turu (`3342911`, `239b1f1`, `218a6b3`); alım tamlığı
> ve bayat künye kapısı (`021b91d`); gelen UDF evrakı (`98a61c8`); illiyet grafında zincir derinliği
> (`de38cdb`); ilk canlı testte ölçülen dokuz kusur (`cbc6ed4`); dış gönderim onayı — avukat kararı
> 2026-12-01 (`d1e2d7a`); CI ayarında kırmızı kalan test (`9b263c4`); dilekçede açılı tırnak yasağı
> (`1078bfb`); sayı ve kapsam sınırı yok (`a3b4da4`). Heyet (HEAD `a3b4da4`, 11 commit): USUL ŞARTLI PUSH,
> ESAS ŞARTLI PUSH, GÜVENLİK PUSH ETME. Tek BLOKLAYICI (Layer 0 plaka muafiyeti beyan edilenden genişti)
> `4623f8f` ile, bu oturumun getirdiği gerileme (sınırsız uyarı listesi belge güvenlik bloğunu bağlam
> tavanının dışına itebiliyordu) `b6264a3` ile önce kırmızı testle kapatıldı. Doğrulama üç tur sürdü: ilk
> turda plakada kalan dar bir kaçış ölçüldü (`f9fcbd3`: muafiyet yalnız kurulu atıf biçiminde); ikinci
> turda aynı kapıda dalın başından beri duran yutma kaçışı ve `f9fcbd3`'ün temiz kopyada bir kırmızı
> verdiği ölçüldü (`6013543`: muaf atıf ardındaki plakayı yutamaz; vitrindeki test sayısı işaretçiyle
> birlikte). GÜVENLİK'in üçüncü doğrulaması: G-25 ve G-26 "ŞART KAPANDI" (10.080 kurgunun tamamı; yeniden taramanın açabileceği kaçış arandı, bulunmadı; 1.276.000 kurguda geri adım 0), G-28 ve G-29 kapandı, yeni bulgu yalnız NOT (G-32, G-33, G-34); kod içermeyen kayıt commit'i yerine gelince öneri PUSH. Bütün turların toplamı: BLOKLAYICI 1 · UYARI
> 18 · NOT 39. Ölçüm (`6013543`, commit ağacının temiz kopyası): tam süit CI ayarında
> 5007 geçti · 12 atlandı · 0 kırmızı; gerçek UDF yazıcısıyla 5018 geçti · 1 atlandı · 0 kırmızı; zamanlama
> 1 geçti; toplanan 5020 = OA-SUIT-SAYISI; aile yapı denetimi TEMİZ; ruff temiz; sıcak yolda ağır modül
> yok. Kayıt commit'inin ağacı: sonucu commit iletisindedir (bir belge kendi ağacının ölçümünü taşıyamaz). Karar materyali:
> [docs/heyet/2026-12-14/KARAR.md](docs/heyet/2026-12-14/KARAR.md).
>
> **Açık (2026-12-14):** (1) dış gönderim izni soru anında yazılıyor; avukat pencerede reddetse de satır
> 600 saniye geçerli kalıyor (heyet E-1 / G-4) — onarım tasarım kararı, avukatta; (2) dış gönderim
> kilidinin ret listesi dar ve iki kanca metni dış aracın doğrudan çağrısını hâlâ "resmî hat" diye
> anlatıyor (G-3); `udf_metin.py` ikinci dış okuma yolu (G-5); (3) bu dalın commit'leri CI'de hiç koşmadı:
> PR açılmadan push CI'yi tetiklemez, Ubuntu ve Python 3.12/3.13 ölçülmedi (U-4); (4) teslim makbuzu testi
> CI ayarında beş commit boyunca kırmızıydı (`021b91d` … `d1e2d7a`), yerel koşular gerçek yazıcıyla
> yapıldığı için görülmedi — "commit öncesi süit CI ayarıyla da koşulur" kuralı ve `--udf-yok` + kökte
> taslak hâlinde "KÜNYE BAYAT" reddinin istenen davranış olup olmadığı avukat kararı bekliyor (U-3);
> (5) `--baslat` var olan olay defterini sıfırlar (N-5; miras); (6) yarım yazım artığı sayısı CHANGELOG'da
> "on", kod açıklamasında ve testte "üç" — kaynağı doğrulanamadı (N-4); (7) sürüm defteri tablosu ve ölçüm
> aracında sıkıştırma kipi yok (N-2, N-3); (8) dal `main`'den ayrışmış: `main`'in beş commit'i dalda yok,
> kuru birleştirmede dört kayıt dosyasında çakışma çıkıyor (N-8); (9) gönderim öncesi web kapısı plaka ve
> ad-soyad tanımıyor (G-11; miras); (10) heyet GÜVENLİK tanımındaki "katı engel" ölçütü avukatın güncel
> kararına göre güncellenmedi (G-2); (11) avukat talimatı (2026-12-14, heyet soruları sırasında): dış araca
> gönderim hafifletilecek — "onay alınması yeterli", bayraksız koşudaki katı engel kalkacak. Layer 0 tasarım
> değişikliğidir; UYGULANMADI, onayın kanalı ve kapsamı avukata sorulacak; (1) ve (2) bu tasarımla birlikte
> yeniden ele alınır; (12) plaka muafiyetinin beyanlı artığı: kurulu atıf biçimini birebir taşıyan gerçek
> plaka muaf kalır ("madde 34 BK 123", "Yargıtay 34 HD 2019"); meşru sorguda yanlış alarm sınıfları sürüyor
> ve ret iletisi noktalı yeniden yazımı göstermiyor (E-9); ardıl bakışı araya giren sayıyı ve listede
> olmayan taşıt adlarını görmüyor (G-19); (13) uyarı listesinin payı Python karakteriyle sayılıyor, tavanın
> birimi platformda ölçülmedi (G-21 / E-11); belge güvenlik bloğu ilk sırada değil (G-22); paylı liste
> kurulumu karesel (G-23 / E-12); (14) plaka muafiyeti bu koşumda üç kez onarıldı ve doğrulamanın ilk iki
> turu her seferinde yeni bir kaçış buldu — muafiyetin bu hâliyle kalması, daraltılması ya da kaldırılması
> avukat kararı; zincirin ardından gelen BÜYÜK kısaltma + sayı dizisi yeni yanlış alarm sınıfıdır; çok
> atıflı uzun metinde süre karesel ve `6013543` ile arttı (G-31); (15) "commit öncesi süit commit ağacının
> temiz kopyasında koşulur" (G-26 dersi) kural olarak yazılmadı.

> **2026-10-15 — bağımsız kod ve vitrin denetimi** (dal `denetim/fable-2026-10-15`; o sırada push
> edilmemişti — 2026-10-16'da avukat kararıyla push edildi, PR #9; sürüm numarası değişmedi, birleştirme kararı avukatın). v0.6.0 ölçümle denetlendi;
> 11 bulgunun sekizi bu dalda önce kırmızı testle kapatıldı: `<ol start>` (PR #6 bulgusu),
> kaynak hijyeni kapısı (ruff hata sınıfı + CI `lint`), ham görünmez karakterler kaçışa,
> pyproject sürüm damgası, kök dizin → `docs/arsiv/` + bağlantı kapısı, katmanlı README,
> `.github` güvenlik bildirimi ve PR şablonu; ardından v0.5.19 kalemi Excel gizli katmanı (gizli
> satır/sütun, yazı rengi, `;;;` biçimi, punto; `tests/test_v0519_excel_gizli_katman.py`). Ölçüm: tam süit 3800 geçti · 12 ortam gerekçesiyle atlandı (udf-cli oturumu, saha referansı) · 0 kırmızı (87,0 s, paralel); zamanlama testi 1 geçti; aile yapı denetimi TEMİZ; ruff kapısı temiz; kurulu eklentide 6/6 kanca olayı sağlıklı; toplanan test 3813, OA-SUIT-SAYISI ile birebir. Avukat kararı bekleyen:
> GitHub açıklaması ve konu etiketleri (B-8), PR #6'nın kapatılması, dalın birleştirilmesi.
> Belge: [docs/DENETIM-2026-10-15.md](docs/DENETIM-2026-10-15.md).

> **2026-10-16 — heyet koşumu** (dal `denetim/fable-2026-10-15`; o sırada push edilmemişti, aynı gün avukat
> kararıyla push edildi — PR #9). Üç kıdemli avukat
> denetçi ajan (usul, esas, güvenlik) dalın bütününü (`origin/main..HEAD`, 14 commit) temiz kopyada
> ölçtü: üçü de ŞARTLI PUSH, BLOKLAYICI 0 · UYARI 8 · NOT 18; tam süit 3800 geçti · 12 atlandı ·
> 0 kırmızı (93,99 s). Push'tan önce istenen iki kalem Excel gizli katman kapısında (seyrek dev
> sayfada ızgara tavanı, tablo stili zemini; önce kırmızı test). Karar materyali:
> [docs/heyet/2026-10-16/KARAR.md](docs/heyet/2026-10-16/KARAR.md). Push kararı avukatın.
> Avukat kararı (aynı gün): push yok, önce K-1 ve K-2 — kapatıldı (Excel kapısı var olan hücreleri gezer;
> boyut sınırı `xl/` bütününe; tablo stili aralığı ZAYIF; önce kırmızı test, +3); ikinci heyet koşumu bu
> onarımdan sonra.
> İkinci koşum (HEAD `ca37539`): usul ve esas ŞARTLI PUSH, güvenlik PUSH — BLOKLAYICI 0 · UYARI 4 · NOT 22;
> K-1/K-2 kapandı; usulün kayıt şartları bu kayıtla kapatıldı; push öncesi açık şart kalmadı, kalanlar aynı
> dalda ayrı commit ya da açık kalem (K-3, K-4, K-10 … K-16):
> [docs/heyet/2026-10-16-2/KARAR.md](docs/heyet/2026-10-16-2/KARAR.md) §4. Avukat kararı: push ve PR #9;
> ardından "0.6'yı geliştir": K-3, K-10…K-15 aynı dalda önce kırmızı testle kapatıldı (Excel testi +12,
> OA-SUIT-SAYISI 3828); üçüncü heyet koşumu birleştirmeden önce.
> Üçüncü koşum (2026-10-17, HEAD `c94e982`, main'e birleştirme öncesi bütün): üçü de ŞARTLI PUSH — BLOKLAYICI 0 ·
> UYARI 9 · NOT 25; tam süit 3887 geçti · 12 atlandı · 0 kırmızı; birleştirme öncesi şartlar tur 4'te (`d6e5550`)
> önce kırmızı testle kapatıldı (nesne sayacı etiket dilbilgisi, `--kaynak-url` Layer 0, dürüst sınır cümleleri, bayat
> kayıtlar; test +7, OA-SUIT-SAYISI 3907); kalanlar K-17 … K-26 aynı dalda ayrı commit, avukat kararı bekleyenler §7.1:
> [docs/heyet/2026-10-17/KARAR.md](docs/heyet/2026-10-17/KARAR.md). Birleştirme: avukatın 2026-10-16 talimatıyla,
> üç üyenin fark üzerinde şart kapanışı doğrulaması ve CI sonrası orkestra eliyle (PR #9 birleştirme commit'i
> kaydın kendisidir; dal silinmez).
> Doğrulama (2026-10-17, fark `c94e982..ef03fd8`): üçü de ŞART KAPANDI, BLOKLAYICI 0 (usul PUSH 0·0·2, güvenlik PUSH
> 0·2·2, esas ŞARTLI 0·1·5 — şartı birleştirme sonrası ilk commit); yeni açık kalemler K-27 (adres taramasında 0 ile
> başlayan telefon ve kullanıcı bilgisi), K-28 (ASCII dışı ad alanı öneki), K-29 (`--sorgu-onayli` izi): KARAR-3 §8.
> **Birleştirme sonrası (2026-10-17, aynı dal, ayrı commit'ler):** saha metinleri anonim ve sayısız — CHANGELOG
> üstündeki iki saha bölümü kelimesi kelimesine `docs/arsiv/SAHA-BOLUMU-2026-10-12.md`'ye taşındı, yerine sayı /
> hüküm / etiket içermeyen kısa bölüm; tek belge [docs/TESTLER-VE-SAHA-DENEYLERI.md](docs/TESTLER-VE-SAHA-DENEYLERI.md)
> (mekanik süit, sentetik veri tanımı, "kırmızı test"in üç anlamı ve çözümü, anonim saha koşuları); kök README
> "Testler ve saha deneyleri", tests/README "Kırmızı test ne demektir", SOZLUK dört terim. K-18 … K-26 bu dalda
> kapatıldı (önce kırmızı test: `tests/test_heyet3_kalemler.py`; OA-SUIT-SAYISI 3949; kapı ölçümü CHANGELOG'da).
> Yargı Pro boşluk analizi belgesi yazıldı: [docs/YARGI-PRO-BOSLUK-ANALIZI-2026-10-15.md](docs/YARGI-PRO-BOSLUK-ANALIZI-2026-10-15.md)
> (17 aile; uygulama sırası §0; madde atıfları teyitsiz, koda girerken resmî kaynaktan teyit).
> **K-17 / K-27 / K-28 / K-29 kapatıldı** (avukat kararıyla ayrı onarım oturumu, 2026-10-17, tek commit, önce kırmızı —
> 14 kırmızı + 7 regresyon bekçisi, test +21 → OA-SUIT-SAYISI 3970): adres taraması maskesiz (TCKN dalı sağlamalı; 0 ile
> başlayan telefon yakalanır), kullanıcı bilgili adres RET, ağ konumu taranır, ayraç paritesi (`/`, `=`, `&`); [G7]
> dayanak kaydının adresi aynı Layer 0 taramasından (bulgu → teslim engeli; tarayıcı yüklenemezse fail-closed); nesne
> sayacı önek sınıfı ASCII dışı harfi kapsar; bilinçli geçiş `[LAYER0-ONAYLI GEÇİŞ: <desen>; yüzey: sorgu|adres]` iziyle
> kütükte ve kayıtta, `--kaynak-url-onayli` yalnız adres yüzeyi, [G7] izli dayanakta görünür UYARI; oa-ictihat SKILL ve
> `resmi-kaynaklar.md` "adres de anonimdir": KARAR-3 §4 (K-17), §8 (K-27 … K-29).

> **2026-10-16 — v0.5.19 adayı, çapraz denetim sonuç önbelleği** (dal `performans/0.5.19-capraz-onbellek-r2`,
> denetim dalının — PR #9 — üzerine yığılı; sürüm numarası değişmedi): ölçek kökünde Stop kancasının
> v0.5.18'deki +79 ms'si, çapraz denetim sonucunun içerik özetine bağlı türetilmiş önbellekle isabet
> turlarında geri alındı (eşleştirilmiş ABBA, v0.5.18'e göre −96,5 ms; PERFORMANS-STATUS §14), tam süit
> 3840 geçti · 12 ortam gerekçesiyle atlandı · 0 kırmızı; birleştirme kararı avukatın.

> **2026-10-16 — hibrit teyit kanalı** (dal `teyit/resmi-kaynak-beyaz-listesi`, denetim dalına yığılı PR;
> 2026-10-15 avukat kararı): eklenti üçüncü taraf MCP sunucusu ilan etmez, içtihat/mevzuat teyidinin
> kanıtı resmî portalın adresi (beyaz liste `kunye_ortak.RESMI_KAYNAKLAR`) + diske inmiş tam metindir,
> kanal hibrittir (`WebFetch` tam metin / `WebSearch` keşif), `oa_hafiza.py teyit` tam metin çeken
> araçlarda `--kaynak-url` ister, `ictihat_muhakeme_denetim.py` [G7] beyaz liste dışı dayanağı teslim
> engeli sayar ve canlı metinler kanal-bağımsız yazıldı (87 dosya / 290 satır → 0). Kilitler:
> `tests/test_teyit_kanali.py`, `tests/test_kanal_bagimsiz_metin.py`. Ölçüm (denetim dalının ucuyla birleşik
> ağaç): tam süit 3887 geçti · 12 atlandı · 0 kırmızı; OA-SUIT-SAYISI 3900. Yerel `oa-kaynak` MCP yol
> haritasında. Birleştirme kararı
> avukatın; ayrıntı CHANGELOG "Sürümsüz" kaydında.

> **v0.6.0 (2026-10-12, PR #8) — v0.5.18 çizgisinin yayını; sürüm numarası avukat kararıdır.** Saha turu: iki gerçek saha testi (icra ve ceza
> dosyası) ve bağımsız denetimler, yürürlükteki anayasa maddelerinin sahada işlemediği
> yerleri gösterdi; hepsi kırmızı testle yakalanıp kapatıldı:
> - halüsinasyon kapısı: dört motor dilekçeden önce fiilen koşar (m.8);
> - avukat onayı, hükmü, şerhi ve kararı uydurulmaz (m.9);
> - okunamayan evrak ve Excel tabloları kaybolmaz (m.1);
> - Layer 0 süzgeci çağrı yerindedir (m.10);
> - makbuz ile ürün ayrışmaz;
> - kanca katmanı Windows'un Mağaza kısayolu ve UTF-8 kod sayfası altında da ayaktadır;
> - ceza saha testinin sekiz dersi playbook'lara işlendi.
>
> Bağımsız antitez turu (Fable 5.1) altı bulgu verdi. Beşi kapatıldı; aralarında gerçek bir veri
> kaybı vardı (bayat boyut beyanlı tabloda satırlar sessizce atılıyordu). Altıncısı dürüst sınırdır:
> onay bayrakları beyandır.
>
> Ölçülen: tam süit Python 3.14 ve 3.12'de yeşil (OA-SUIT-SAYISI). Kanca gecikmesinde fark yok
> (PERFORMANS-STATUS §13). 0.6.0'a sıçrama yok: bulguların tamamı yürürlükteki maddelerin sahada
> icrasıdır.
>
> **Açık (v0.5.19):**
> - kaldığı yerden süren alım;
> - avukat onayının avukatın kendi mesajına bağlanması;
> - ~~Excel'de gizli satır/sütun ve yazı rengi~~ (2026-10-15 denetim dalında kapatıldı; saha kalibrasyonu açık);
> - usul satırları kapısı;
> - dosya-içi akıbet bayrağı.
>
> **Avukat kararı bekleyen:** anayasa m.6 şerh önerisi.

> **v0.5.18 son tur (2026-10-07/08, PR #8):** zincirleme tepki (zincir tüketicileri + üreticiler),
> v0.5.18 adayının iki hukuki kusuru (istifa süresi, vergi davasında maktu vekâlet), gizli talimat
> ifşası Faz A + Faz B (dilekçeye bağlama), DOCX metin sadakati ve iki XML çözücüsünün tek kuralı
> (nüsha fail-open kapandı), kurulum motoru, anayasa m.11 ek düzenlemesi, künye + ölçülmüş satır
> sayıları, CI'nın yakaladığı üretim hataları (npx önbellek yarışı dahil). Her adım tam süit Python
> 3.14 ve 3.12'de yeşil (OA-SUIT-SAYISI). Zincir gerçek motorlarla uçtan uca sınandı. GATE G titrek
> testinin kaynağı test sırasıydı, ürün değişmedi. Kanca gecikmesi sürüm defterinde
> (PERFORMANS-STATUS §12): standart kökte fark yok, zincir ürünleri olan büyük dosyada Stop +79 ms.
> **Açık:** son bütün-dal incelemesi, DURUM.md ifşa satırı.

> **v0.5.18 (2026-10-06):** belge güvenlik kapısı (B-22) + görünürlük kâhini, OCR v1.9, Yargı PRO
> uyarlamaları, 2026-10-06 kod denetimi düzeltmeleri (R1-R7, R9). Ölçülen: tam süit Python 3.12 ve
> 3.14'te yeşil, kanca gecikmesi PERFORMANS-STATUS §11, OCR motor kıyası yeni donanımda (OCR planı
> §10). **Ölçülmeyen (avukat kararı):** görünürlük kâhini ve 2026-10-06 düzeltmeleri gerçek evrakta
> koşulmadı; OCR açık 2. geçiş ve büyük, zemin görselli PDF'lerde DENETLENEMEZ oranı v0.5.19'a kaldı.
> Açık hukuki noktalar: [docs/YARGI-PRO-UYARLAMA-PLANI.md](docs/YARGI-PRO-UYARLAMA-PLANI.md) §6.

> **Saha sonucu (tek prompt, gerçek istinaf dosyası, Fable 5 max):**
> [SAHA-SONUCU.md](docs/arsiv/SAHA-SONUCU.md) — ~200 evrak · 49 dk · 45,6k token ·
> teslim edilebilir ek beyan + geçerli UDF. v0.5.7 o koşunun bulgularından
> doğdu (bayat-tohum aşısı · [G4] bağlantı kapısı · yerel motor v2 ·
> anayasa m.0 · hook doktoru).

Bu dosya deponun **o anki gerçek** durumunu tutar: neyin ölçüldüğü, neyin
açık kaldığı, sıradaki sürümün neden değiştiği. Beyan değil **ölçüm** yazılır;
bir satır ölçülmeden buraya girmez.

---

## 0. Durum özeti (2026-09-10 · backend kırık taraması — DAL, sürüm damgası ATILMADI)

- **Ne yapıldı:** `plugins/ortak-avukat` tüm skill setinde **backend (Python) katmanı**,
  "bir avukatın müvekkili lehine olan sonucu bozacak sistemsel kırık" sorusuyla tarandı
  (20 skill · 35 script · 32.278 satır · `tools/hook_doktor.py` · CI · kurulum belgesi).
  Tam rapor: [_gorus/denetim-2026-09-10-backend-muvekkil-lehine-kiriklar.md](_gorus/denetim-2026-09-10-backend-muvekkil-lehine-kiriklar.md).
- **Beş bulgu — dördü aynı sınıftan:** kapı çökmüyor, **çalıştığı sanılan bir yokluk**
  üretiyordu (sistemin tek vaadi "model kurar → script denetler" olduğu için en ağır sınıf budur).
  - **B1** `tam_tur.py` Python <3.12'de İMPORT EDİLEMİYORDU (f-string içi ters bölü, iki satır).
    Gate G fail-closed yazılmış ama `dosya-analiz.json` hiç doğmadığı için kapı kendini
    kapatmıyor, **yok sayıyordu**. `README.md` üç yerde "Python 3.10+" derken `pyproject.toml`
    `>=3.12` istiyor ve CI yalnız 3.12/3.13 koşuyordu → README'ye uyan kurulum Gate G'yi düşürüyordu.
  - **B2** `--taraf` verilmeden koşulan müvekkil-aleyhi taraması yalnız 2 desenli `genel` setini
    tarıyor, ama çıktı `[OK] … bulunamadı` diyordu: dört ikrar cümlesi taşıyan cevap dilekçesine
    **TEMİZLİK BEYANI**. Sessiz atlama değil, **yanlış güvence** (HMK m.188 — ikrar kesin delil).
  - **B3** `NEG` deseni `\bkabul\s*etme` kelime sınırsızdı; Türkçede `-me` hem olumsuzluk hem
    mastar ekidir → `kabul **etmektedir**` (olumlu ikrar) olumsuzlama sayılıp sinyali susturuyordu.
  - **B4** `mudahil` CLI'de var, `ALEYHE` sözlüğünde yoktu → avukat taraf sıfatını DOĞRU verdiği
    hâlde kör tarama alıyordu (B2'den sinsi).
  - **B5** Hook katmanında **teşhis aracı ters yönü gösteriyordu**: `hook_doktor.py` + 4 test,
    `plugin.json`'da `hooks` kaydının yokluğunu "v0.5.6 arızası" sayıyordu. Oysa `hooks/hooks.json`
    standart konumdur ve otomatik yüklenir (resmî plugin referansı ile teyitli); manifestte
    yeniden bildirmek "Duplicate hooks file detected" verip **eklentinin tamamını (20 skill)**
    yüklenmez yapıyor (commit `08441f5`). Yani yanlış alarm, gerçek arızadan yıkıcı bir
    "onarıma" çağırıyordu. **Av. Bayram Can ÇAPAR kararı (2026-09-10):** sözleşme yeni gerçeğe
    çevrildi — kilitlenen şey aynı (*kaydı düşen hook, olmayan hooktur*), mekanizması düzeltildi.
- **Kırık BULUNMAYAN hatlar (dürüst negatif kayıt):** **süre motoru temiz** — adli tatil ilk/son
  günü, CMK m.331/4 (3 gün), HMK m.104 (1 hafta), İYUK m.8/3 (7 gün), ay ekleme, artık yıl, yıl
  geçişi fiilen koşuldu, hepsi doğru ve sınırda **güvenli tarafta** (erken tarih). **Gizlilik
  temiz** — fail-closed; checksum tutmayan kimlik dizileri de düşürülmüyor.
- **Ölçüm (2026-09-10):** süit toplama **2329** (2318 + 11 yeni kilit) ·
  `python3.12 -m pytest tests` → CI hedef sürümünde koşuldu ·
  Python 3.11'de derlenmeyen script **1 → 0** · hook katmanı kırmızısı **4 → 0** ·
  ikrarlı taslakta yakalanan sinyal (`--taraf davali`) **3 → 5**.
- **İŞ MAHKEMELERİ SAHA TESTİ (aynı gün, avukat talebi):** avukatın yerel evrak klasörüne bu
  oturumdan erişim YOK (bulutta izole konteyner) — test *gerçek dosya* yerine **gerçek ve
  güncel kaynak** üzerinden kuruldu (Yargı Pro MCP · Yargıtay 9. HD kararları).
  - **Süre motoru GEÇTİ (4/4).** Y. 9. HD E.2016/10425 K.2017/8620: ikale 29.08.2015 →
    motor `2015-09-29`; ilk derece "30 Eylül" demişti, Yargıtay bunu *"yasanın
    düzenlemesine AÇIKÇA AYKIRI"* buldu. Arabuluculuk 2 haftalık süresi üç ayrı gerçek
    vakada mahkeme kararındaki son günle birebir tuttu.
  - **B6 — KIRIK BULUNDU ve ONARILDI:** teslim öncesi son kapı **iş hukukunu hiç
    tanımıyordu**; müvekkili bitiren ikrarların **işçi yanında 0/7, işveren yanında 0/5**'i
    yakalanıyordu (istifa · kendi isteğiyle ayrılma · ibraname · ikale · alacağı kalmadı ·
    devamsızlık · haklı fesih / haksız fesih · kıdeme hak kazanma · ödenmemiş fazla mesai ·
    sigortasız çalıştırma · ihbar öneli). Sistemin kendi içinde asimetriydi: `oa-alan`
    iş hukukunu BİLİYOR (`ise-iade.md`, `kidem-ihbar.md`), son kapı bilmiyordu. İki
    **taraf-asimetrik** eksen eklendi → **24/24** (Türkçe + OCR bozulmuş metinde ayrı ayrı),
    ters-taraf yanlış alarm **0/4**. Türkçe morfoloji çıpası (ünlü düşmesi `fesih→feshin`,
    ünsüz yumuşaması `sebep→sebebe`) B3'ün akrabası olarak kayda geçti.
  - **B7 — kapsam boşluğu (onarılmadı, karar sizin):** kural tabanındaki 21 kuralın hiçbiri
    iş hukuku değil; bilinmeyen kural **fail-closed reddediliyor** (sessiz yanlış hesap YOK).
    Aday üç süre: arabulucuya başvuru 1 ay · dava 2 hafta (başlangıcı **tartışmalı** —
    Y. 9. HD E.2024/10170 K.2024/14797, 18.11.2024: uyuşmazlığın giderilmesine YER OLMADI,
    BAM 29. HD ↔ 31. HD ayrılığı SÜRÜYOR) · işe başlatma başvurusu **10 İŞ GÜNÜ** — motor
    "iş günü" birimini tanımıyor (takvim günü sayar; erken = güvenli ama dar).
- **YARGI PRO İLE BACKEND TESTİ (aynı gün, avukat talebi):** backend, Yargı Pro'nun
  **gerçek verisiyle** uçtan uca sınandı — gerçek kararlar çekildi, teyit kütüğüne
  işlendi, dilekçeye kondu, kapılar koşturuldu.
  - **Çalışan her şey (gerçek veriyle doğrulandı):** künye ayrıştırma 10 farklı merci
    biçiminde **10/10** (HGK · daire · BAM · Danıştay · AYM BB · iyelik/sonek/sıkışık) ·
    AYM bireysel başvurusu doğru (`aym_bb`, karar no yok — 6216 m.45-49) · **halüsinasyon
    kapısı** uydurma verbatim alıntıyı **RET** ediyor (exit 1) · damgasız kayıt RET ·
    DAVAYA-BAĞ <40 kr RET · LEHE künye [OK] · çıplak künye BLOK · **ALEYHE künye BLOK**
    (anayasa m.6).
  - **B8 — KIRIK BULUNDU ve ONARILDI:** [F]/[G2] kapısı dilekçenin **kendi künye
    bloğundaki dosya numarasını** çıplak atıf sayıp TESLİM ENGELİ üretiyordu. Bu, 346
    sahasının *«yeşil makbuzu imkânsız kılan»* yanlış-pozitifidir; muafiyet
    `kunye_ortak`+`kunye_teyit`'e yazılmış ama **kardeş kapıya taşınmamıştı** (tek kaynak
    ilan edilmiş, tek TÜKETİCİ varsayılmıştı). Muafiyet gerçekten tek kaynağa taşındı
    (`ko.kendi_dosya_no_mu`) ve dar/fail-closed tutuldu; kapıyı gevşetmediği ölçüldü
    (gerçek çıplak künye · DOSYA NO satırındaki tam künye · ALEYHE — üçü de hâlâ BLOK).
    **Neden önemli:** yanlış-pozitif kapı müvekkile doğrudan zarar vermez ama avukatı
    `--serh` ile geçmeye alıştırır; o alışkanlık gerçek çıplak künyede de işler.
- **B7 KAPATILDI — İŞ MAHKEMESİ SÜRELERİ + İŞ GÜNÜ BİRİMİ (avukat talebi, dördüncü tur):**
  kural tabanı 21 → **27**; motorun hiç tanımadığı **`isgunu`** birimi eklendi.
  - **6 kural (MCP teyitli 2026-09-10, JSON + gömülü ikiz):** `is_ise_iade_arabulucu`
    1 ay/fesih tebliği · `is_ise_iade_dava` 2 hafta/son tutanağın DÜZENLENMESİ (olay) ·
    `is_ise_iade_arabulucu_ret` 2 hafta · `is_ise_baslatma_basvuru` **10 İŞGÜNÜ** ·
    `is_ise_baslatma_isveren` 1 ay/işçinin başvurusu · `is_zamanasimi_5yil` 5 yıl.
  - **`isgunu` ölçümü:** 06.03.2026 + 10 işgünü = **23.03.2026**; takvim günü 16.03.2026
    ederdi (**7 gün fark**; 20 Mart dini bayram da atlandı). Bu birimde adli tatil
    uzatması UYGULANMAZ ve bu GÖRÜNÜR uyarıyla söylenir (m.21/5 mahkemeye değil
    İŞVERENE başvuru süresidir; uzatma GEÇ tarih üretirdi, geç tarih hak kaybettirir).
  - **Hesabın dışındaki üç mekanizma uyarı olarak basılır:** 7036 m.3 dava şartı ·
    6325 m.18/A-15 süre DURUR (script günleri düşmez, elle eklenir) · HMK m.103/1-ç
    (bent DAVACI sıfatına bağlı). Ayrıca `is_ise_iade_dava`'ya BAŞLANGIÇ TARTIŞMALI
    (BAM 29↔31 HD; Y.9.HD 2024/14797 ile giderilmedi → güvenli plan ERKEN tarih) ve
    `is_ise_baslatma_basvuru`'ya m.21/6 sonucu uyarısı. Uyarılar yalnız `is_`
    kurallarında basılır.
  - **Çapraz doğrulama:** Y. 9. HD E.2016/10425 K.2017/8620 — 29.08.2015 + 1 ay →
    `2015-09-29` (Yargıtay'ın "açıkça aykırı" bulduğu ilk derece hatası tekrarlanmıyor).
  - **Bir test yeniden yazıldı:** `test_v0516_I5::test_tarih_kurallari_tablosu_degismedi_21_kural`
    → `..._asama_kurallarindan_AYRI_yasar`. «21» sabiti I5'in KAPSAM beyanıydı, kalıcı
    sözleşme değil (ve sayıyı iki yerde tutmak B-35'in tersi); kalıcı sözleşme —
    aşama ↔ tarih kuralları KESİŞMEZ, her kural geçerli birim + MCP teyidi taşır —
    korundu ve genişletildi.
- **Ölçüm (2026-09-10, üçüncü tur · Python 3.12):** `2349 passed, 15 skipped` → süit
  **2364** · `aile_dogrula` 20 parça TEMİZ · CI 6/6 yeşil (önceki tur).
- **Ölçüm (2026-09-10, ikinci tur · Python 3.12):** `2343 passed, 15 skipped` → süit **2358** ·
  `aile_dogrula` 20 parça TEMİZ · `hook_doktor` exit 0.
- **Açık / avukat kararı bekleyen:** (a) `gizlilik_tara._MASKE` listesi IBAN desenine
  `MUTLAK_DENY[4]` diye **konum üzerinden** bağlı — bugün doğru, ama liste sırası değişirse
  IBAN maskesiz kalır (ada göre arama önerildi, uygulanmadı). (b) **Sürüm damgası ATILMADI**
  (plugin/marketplace/iki script birlikte artar kuralı) — sürüm ve CHANGELOG girişi kararı sizin.
  (c) Raporun §4'ündeki **canlı doğrulama** beş adımı kendi makinenizde koşulmalı; mekanik test
  hook katmanının canlılığını ikame edemez.

## 0. Durum özeti (2026-09-07 · v0.5.16)

- **v0.5.16 — İki Denetimin İnfazı** (kök CHANGELOG): iki dış denetim raporunun
  (2026-09-06) reçetesi 15 sahiplik grubunda (`v0516/A…I6` dalları) uygulandı →
  adversarial hakem → onarım → Yargı Pro hakem (49 MCP çağrısı; kritik 0) → `--no-ff`
  birleşim → entegrasyon hizalamaları H1–H5 (`tests/test_v0516_entegrasyon.py`).
- **Ölçüm (2026-09-07):** süit toplama **2301** (`pytest --collect-only`; OA-SUIT-SAYISI
  aynı) · tam süit: **2300 yeşil / 1 atlama / 0 kırmızı** (`python -m pytest tests -q -p no:cacheprovider`, 2026-09-07, 8 dk 11 sn; bayatlık taraması sonrası koşu) · `aile_dogrula` **TEMİZ** (20 parça; kör kilit yok; sürüm
  işaretçisi uyarısı 0) · `tools/hook_doktor.py`: depo tarafı temiz, kurulu kanal **0.5.9.1
  BAYAT** (§11 yerel kurulum güncellemesi bekliyor) · 15/15 dal main'de (merge-base teyidi).
- **Damgalar:** plugin.json / marketplace.json / iki README / `pipeline_kayit.py` +
  `teslim_paketi.py` OA_SURUM = 0.5.16 (birlikte).
- **Açık işler (bu sürümde YAPILMADI — sessiz atlama yasağı):**
  - Saha **"SONRA" ölçümü** (11 anonim dosya kopyası, v0.5.16 araçları) ve önce/sonra
    tablosu; docs/arsiv/DENETIM-v0516.md kök tablosu buna bağlı.
  - `git push origin main` (kimlik engeli — `gh auth login -h github.com`).
  - Avukat kararı bekleyen: **B-4** `git filter-repo` (geçmiş commit'lerde dosya kimliği —
    geçmiş yeniden yazımı yalnız avukat kararıyla) · ~~**udf-cli pin**~~ (A5/B-6 — 2026-10-05
    karara bağlandı: sabitle + Layer 0, v0.5.18 adayı) · **tarife doldurma** (`maliyet_cetveli` tarife.json — AAÜT ek tabloları MCP'den
    alınamadı; fail-closed boş kalır).
  - Belge bayatlık taraması (DEVAM-PLANI §9) H2 kalemiyle sınırlı yapıldı; tam tarama açık.
  - MCP'den teyit edilemeyen çıpalar CHANGELOG v0.5.16 «Yapılamayanlar» listesinde
    (kod/belgede «çıpa — teyit edilmedi» etiketli; kullanım anında teyit şartı).

## 0. Durum özeti (2026-08-26 · v0.5.11)

- **v0.5.10 — Kusursuz UDF Dönüşümü** (`83969e4`, 307 karnesi K1/K2 + 923
  çift-kanıt): atomik mühür (üretim=mühür, üç yolda) · FİLO-TAZELİK kapısı
  (kök+40-UYAP tüm teslim-sınıfı UDF'ler makbuza) · çift-uzantı kaynağında
  öldü · kopyalar mühürleriyle gider · sunum kilidi makbuz-sonrası değişiklik
  penceresini kapattı. Süit o gün 1371 yeşil.
- **v0.5.11 — Kit Güvenlik Katmanı** (`c428aa4`, 1865 karnesi T1-T7): rpm
  karantinası ('ask') · kilitli çekirdek (salt-okunur + 'ask') · yönlü
  tazelik (bayat/kanaldan-yeni/özdeş) · oturum damgası (defter+makbuz
  session_id) · çok-oturum görünürlüğü · dizin + MANİFEST-önce bekçileri.
- **Tam süit: 1385 yeşil / 1 tasarımsal atlama** · aile denetimi temiz ·
  CI 4'lü matris yeşil · kurulu kanal 0.5.11.
- **Saha:** 149 gerçek dava toplam; v0.5.x döngüsünde 9 belgeli koşu
  ([SAHA-DENEYLERI.md](docs/arsiv/SAHA-DENEYLERI.md)); ilk ORGANİK yeşil makbuz 923
  sahasında; 1865 çok-oturumlu + müdahaleli-yetkili sınıf
  ([KARNE-1865.md](docs/arsiv/KARNE-1865.md)).
- **Açık işler:** v0.5.12 adayı P1-4b (çok-oturum kilit sahipliği) ·
  1865 içerik hükümleri avukatta · yeni saha koşusu v0.5.11 korumalarının
  canlı sınavı olacak.

## 0. Durum özeti (2026-08-22 · v0.5.9)

v0.5.8.4'ten bu yana **iki saha koşusu** daha yapıldı ve zincir dört sürüm
ilerledi:

- **346 sahası** (bilirkişi itirazı — v0.5.8.4'ün ilk saha provası): künye
  kapısı **gerçek bir açığı** yakaladı ve model dürüst davrandı; tek bir
  ayrıştırıcı yanlış-pozitifi (taslağın kendi DOSYA NO satırı) yeşil makbuzu
  imkânsız kıldı; hook katmanı klon-klasörde ölüydü → **v0.5.8.5** (`1ed49c4`):
  **A1 mutlak triyaj [G6]** (MCP'den çekilen her karar istisnasız tam metniyle
  okunur; LEHE → dilekçe, ALEYHE → cephanelik; NOTR artık BLOK) + [Y]/[M]/[N]/[T]
  denetimleri + kendi-dosya-no istisnası + hook dirilişi + e-imza halkası.
  160 yeni test; o günkü tam süit 1207 yeşil / 1 atlama.
- **777 sahası** (banka/kefalet ikinci cevap + 24 kök çapraz taraması): kök
  neden **bayat araç kiti**; ilk gerçek LEHE/ALEYHE triyajı (23/11) ölçüldü;
  resmî araç zinciriyle üretilen UDF dört kenarı 42,52 pt ile ilk
  **tam-standart ürün** olarak UYAP editöründe açıldı → **v0.5.8.6**
  (`ef018d2`): sürüm kilidi (bayat-nesil parmak izi) + kanonik makbuz kuralı +
  triyaj köprüsü. 45+ yeni test; tam süit 1256 yeşil / 1 atlama.
- **v0.5.9 Faz A** (`aee52cc`) — dört ilke (deterministik · tamamlayıcı ·
  kesintisiz · sürtünmesiz): **sunum kilidi** (yeşil kanonik makbuz yokken
  teslim-sınıfı dosya gönderimi "ask" kararına bağlı) + **inline zincir**
  (her dilekçe-taslak yazımında hızlı denetim in-process; bulgu modele geri
  akar) + **kesintisiz akış** (her prompt'a ≤3 satır ZİNCİR DURUMU). 50 yeni
  test; tam süit **1317 yeşil / 1 atlama**; 4 damga birlikte 0.5.9.
- **v0.5.9 borç-kapatma** (`4b861a2`) — iki bağımsız Fable 5 hakem denetiminin
  konsolide **T1–T26** raporu yerli uygulandı: hook_doktor onarımı + ilk kez
  testli · aile_dogrula **Kapı-A** (manifest "N skill" sayımı — "22 skill"
  hatasını canlı yakaladı → 20) ve **Kapı-B** (hook kapsamı) · çift-kanal
  dedup · oran araçları. 24 yeni test. Ardından `46bd1d3` ci-fix (ubuntu
  exec-bit).

**Bugünkü ölçüm (2026-08-22, bu makine):** toplanan test **1357**
(tam süit bugün koşulmadı; son tam ölçüm 1317 yeşil / 1 atlama, `aee52cc`) ·
vitrin alt-kümesi `-k "skill or sablon or anayasa or referans or readme"` →
**39 yeşil / 1 tasarımsal atlama** · `aile_dogrula` **TEMİZ (20 parça)** ·
plugin.json = marketplace.json = **0.5.9**.

- **CI:** `46bd1d3` ci-fix push'landı; bu kayıt anında koşu sonucu bu
  makineden doğrulanmadı — sürüm etiketlemeden önce `gh run list` (§6b kuralı).
- **Vitrin:** README kökten yeniden yazıldı (hedef okuyucu: Türk avukatı) —
  prompt şablonu, saha metodolojisi, 20 parça kataloğu, kolay kurulum,
  `_oa/` + 40-UYAP; telif blokları ana repodaki son hâlinden (68217f4/7692966)
  birebir taşındı.
- **Sırada:** v0.5.9'un kendi **saha provası** (organik yeşil makbuz hâlâ 0 —
  sınanmamış kapı beyandır) + 40-UYAP çıktı dizini entegrasyonunun saha teyidi.

---

## 1. Yeşil olanlar (2026-08-15 v0.5.8.4 ölçümü — güncel sayılar §0'da)

| Ne | Değer | Nasıl doğrulanır |
|---|---|---|
| Test — avukatın ortamı (yazıcı VAR, cp1254) | **1049 toplandı · 1048 yeşil · 1 tasarımsal atlama · 0 kırmızı** | `python -m pytest tests -q -rs` |
| Test — saha referansı verilince | atlanan test de koşar | `OA_SAHA_REFERANS=<dava>/_oa/metin python -m pytest tests/test_oa_ingest_ocr_nobetci.py -rs` |
| Test — CI ortamı (yazıcı YOK, taklit) | **0 kırmızı** (yazıcı gerektiren testler görünür gerekçeyle atlanır) | `OA_TEST_UDF_YAZICI=0 python -m pytest tests -q -rs` |
| CI — gerçek | `fc9cb31` **yeşil** (zincirin ilk yeşil koşusu) | `gh run list --limit 5` |
| Aile yapı denetimi | **temiz**, 20 parça | `python plugins/.../aile_dogrula.py plugins/ortak-avukat/skills` |
| Sürüm damgaları | dört damga eşzamanlı (`0.5.8.4`) | `test_hooks_wiring.py` |
| Hook katmanı — sahada | 372 sahasında **ilk kez uçtan uca canlı** ateşledi (v0.5.8.2 sonrası) | koşu artefaktları + defter `{"tip":"hook"}` satırları |

**Üç ortamda da koşuluyor artık:** avukatın makinesi (oturum açık) · CI
taklidi (yazıcısız) · gerçek CI. Yazıcısız ortam v0.5.5.1'den beri
ölçülmüyordu — §6b.

Onarım, çalışan ortamda **tek bir yeni atlama üretmedi** — kapsam aynen
duruyor. Kalan tek atlama, saha referansı verilmediğinde ortaya çıkan OCR
testidir; `OA_SAHA_REFERANS` tanımlanınca o da koşar (§6c).

---

## 2. Kapatılanlar (sürüm sürüm)

| Sürüm | Ne | Neden |
|---|---|---|
| `v0.5.5` | Aktivasyon: advisory kapı → atlanamaz zincir | v0.5.4 sahada kapıları ateşleyememişti |
| `v0.5.5.1` | Saha tetikleri + UDF hattı kilidi | mekanizmalar sağlamdı, **çağrılmıyorlardı** |
| `v0.5.5.2` | UDF geçerlilik kapısı: iki yanlış-BLOK + resmî okuyucu tanığı | kapı, koruduğu teslimi kesiyordu |
| `v0.5.5.3` | Bağımsız içerik hakemi + sicil desenleri + içtihat bağlantıları | dilekçe kendi bölümüyle aritmetik çelişiyordu |
| `v0.5.5.4` | GitHub açılış sayfası aile tanıtımı (yalnız anlatım) | 20 parçanın hiçbiri açılış sayfasında görünmüyordu |
| `v0.5.5.5` | **P0 — teslim hattı avukatın kendi ortamında çöküyordu** | §6 |
| `v0.5.6` | Yükleme hatası düzeltmesi + Yargı Pro MCP işlem rehberleri | 22→20 parça sayımı ve yükleme kırığı |
| `v0.5.6.1` | **P0 — `hooks` kaydı geri kondu** + devir zorlayıcı + iki rehber sadeleştirildi | v0.5.6 `plugin.json`'dan `hooks` satırını düşürmüştü: dört hook olayı da ölüydü |
| *(sürümsüz)* | **CI onarımı — release kapısı 11 koşudur ölüydü** | §6b |
| `v0.5.7`–`v0.5.7.5` | Bayat-tohum aşısı · [G4] link kapısı · yerel motor v2 · anayasa m.0 · araç-adı hizalaması · bağlantı katmanı (Pro birincil + `yargi-mcp` yedek) · davadan gelen atıflar da link zinciri | ilk tam koşunun (SAHA-SONUCU) bulguları + kullanıcı kuralları |
| `v0.5.8` | Semantica+Graft **desen** devşirmesi: [G5] · KAYNAK-BLOĞU · oa-mühür (PROV-O) · özne eşleştirici · `--zincir` · yasak-nöbetçisi | kod alınmadı, desen alındı (m.0 protokolü) |
| `v0.5.8.1` | Tetik paketi: kompakt-kapanış kuralı + [K] cephanelik bekçisi + Stop mühür nöbetçisi | 447 provası: 22 parçadan 1'i çağrılmıştı — desenler ateşleyemedi |
| `v0.5.8.2` | **Hook yapısal onarımı:** polyglot `run-hook.cmd`, `\|\|` zinciri yasak | masaüstü hook'u kabuksuz koşturuyor; üç sahada sıfır-ateşlemenin kökü |
| `v0.5.8.3` | Şekil standardı v2 (Yönetmelik No. 2646): 4 kenar 42.52pt · 1,5 satır · linkler 11pt parantezde | Can emri + mevzuat teyidi |
| `v0.5.8.4` | **372 karnesinin infazı:** elle-UDF engeli (3 katman) · makbuz garantisi · mühür otomasyonu · şekil kapısı · desen onarımları · Gate A dirilişi | 5 kollu adli analiz; 93 yeni test; CI ilk yeşil |

---

## 3. Açık bulgular (v0.5.6 hazırlık analizinden)

Sıra, **müvekkile dokunma** ihtimaline göre.

### A1 · `.xlsx` bilirkişi raporu sessizce kayboluyor — YÜKSEK
`manifest_olustur.py` `.doc/.xls/.xlsx/.odt/.heic` uzantılarını "ofis belgesi —
metin" diye sınıflar; `oa_ingest.py` bunları **işleyemez**. Sonuç: bir bilirkişi
hesap tablosu manifestte okunabilir görünüp ingest'te "desteklenmeyen tür"
oluyor. Uzantı kümesi üç dosyada yaşıyor ve **ikisi zaten ayrışmış**.
→ Tek kaynağa indir, fark `INGEST_OKUYAMAZ` diye **adlandırılsın** (sessiz değil).

### A2 · ~~Test dağılımı ters~~ → **KAPANDI (v0.5.14)** — DÜŞÜK
İlk kayıt (2026-08-06) altı motoru "hiçbir testte anılmıyor" diye saymıştı;
o gün doğruydu, ama **defter bayatladı**: dördünün test dosyası 2026-08-11'de
eklendiği hâlde bu satır aylarca eski hâliyle kaldı ve kapatılmış dört kalemin
gürültüsü, gerçekten açık olan tek kalemi gizledi (v0.5.14 denetim bulgusu
B-36).

**Bu satır artık elle tutulmuyor.** Motor kapsamı mekanik olarak denetlenir:
`tests/test_v0514_vitrin.py::test_b37_testte_hic_yuklenmeyen_motor_defterle_ortusuyor`
`skills/*/scripts/*.py` altındaki her motoru tarar; hiçbir testte yüklenmeyen
bir motor kaldığında kırmızı yanar ve borç ADIYLA kapsam defterine yazılır.
Aynı kapı ters yönde de çalışır: kapatılmış bir borç defterde kalırsa (yani
bu sayfanın 2026-08 hâli tekrarlanırsa) yine kırmızı yanar. Kapsam defterinin
son ölçümü **boş**tur.

### A3 · Resmî okuyucu bacağının kendisi testsiz — ORTA
`npx_ile_udf_oku` gerçek hâliyle hiçbir testte koşmuyor; tüm testler sahte
okuyucu enjekte ediyor. Yani UDF kapısının **tek dış tanığı** doğrulanmamış.

### A4 · ~~Delilsiz-unsur uyarısı testsiz~~ → **YANLIŞ TEŞHİS, DÜZELTİLDİ** — DÜŞÜK
İlk analiz "tek testi fonksiyonun adının kaynakta geçtiğini doğruluyor" demişti.
**Yanlış.** `tests/test_durum_md.py:319` gerçek bir `04-vakia.json` yazıp gerçek
CLI'yı koşturuyor ve `DURUM.md`'de uyarının 🔴 ile göründüğünü doğruluyor;
negatif vakası da var. Hata bendeydi: fonksiyon *adını* gremiştim, ürettiği
*çıktı dizesini* değil.

Geriye **daha dar** bir boşluk kalıyor: test, `04-vakia.json`'u **elle yazıyor**
— `vakia_matris.py` üretmiyor. Yani üretici şeması kayarsa tüketici testi yine
yeşil kalır. Kilitlenmesi gereken şey uyarı değil, **üretici-tüketici
sözleşmesi**.

### ÇALIŞAN SÜRÜM TABANI (2026-07-29 ölçümü — kod yok, yalnız kayıt)
Sistem bugün **bu sürümlerle** yeşil: `udf-cli` **0.4.3** · Python **3.14.6** ·
`pymupdf` **1.28.0** · `pillow` **12.3.0** · `pytest` **9.1.1** · Node **v26.4.0** ·
ortam kodlaması **cp1254** (PYTHONUTF8 ayarsız).

Bu satırın tek işi şu: yarın bir şey bozulduğunda "önceden ne çalışıyordu"
sorusunun cevabı olsun. **Sabitleme değildir** — sabitleme UYAP biçim
değiştirdiğinde bizi eski sürümde çakılı bırakır. Karar: pinleme **ertelendi**,
gerçek bir kırılma görülene kadar aksiyon alınmayacak (kullanıcı kararı,
2026-07-29). Bozulma olursa ilk bakılacak yer bu satırdır.

### A5 · ~~`udf-cli@latest` 33 yerde pinsiz~~ → **KARARA BAĞLANDI (v0.5.18 adayı)** — ORTA
Teslim hattının tek yazıcısı ve tek doğrulayıcısı sürüm kilidi olmadan
çağrılıyordu. Pinlemek de bedelli: UYAP biçim değişirse pinli sürüm sessizce
bayatlar.

**Avukat kararı (2026-10-05):** "Layer 0'a dahil + sürüm sabitle". Sürüm tek
sabitte: `oa-dilekce/scripts/udf_yaz.py` `UDF_CLI_SURUM = "0.5.6"` (bu
geliştirme makinesinin npx önbelleğinde 2026-09-30'dan beri fiilen çalışan sürüm; npm
kayıt defterinde o günün en son yayını). Diğer scriptler (`udf_metin.py`,
`teslim_paketi.py`) sabiti dosyadan SATIR olarak okur; bulunamazsa `@latest`'e
düşmez, FAIL-CLOSED hata verir. Aynı kural `docx2udf` için de uygulanır.
Bayatlama bedeli için yükseltme yöntemi: sürüm yalnız avukat onayıyla, yayım
notları okunarak ve testler geçerek değişir (oa-dilekce SKILL.md). Teslim
kapısı UDF ürününde Layer 0 gizlilik taramasını artık atlamaz (oa-kontrol).

**Bedel ölçüldü ve bilerek kabul edildi (2026-10-05):** 911 okunabilir gerçek
UDF metninin 908'i `gizlilik_tara` (strict) kapısından geçmiyor (430 kesin
engel: TC kimlik no, IBAN, "e-imza" ifadesi, KVKK m.6 verisi; 478 onay ister:
esas no + taraf adı, telefon). Dava dilekçesinde TC kimlik no zorunlu olduğundan
maskeleme çoğu zaman uygun değildir. Avukat kararı: **katı engel** — bulgu
varsa UDF udf-cli ile üretilmez; teslim `--udf-yok` ile sürer ve UDF UYAP
editöründe üretilir. Açık soru: udf-cli'nin dilekçe metnini sunucuya gönderip
göndermediği ölçülmedi (sentetik dilekçeyle ağ ölçümü — yapılırsa karar
yeniden değerlendirilebilir).

---

## 4. v0.5.6 — plan neden değişti

**Eski manda:** *"ateşlemeyen kapıyı sil, zırhı geri al; oran küçülmeli."*

Analiz bu mandayı **ampirik olarak çürüttü**:

- **Silinecek kütle yok.** 16.347 satır üretim kodunda ~8 satır ölü sembol var.
- **Zırh sandığımız şey dürüst kullanımda ateş ediyor.** 24 silme önerisinin
  24'ü çürütmede düştü; gerekçeler deneysel — ajanlar kodu silip koşturdu.
  `DAMGA=` normalizasyonu kaldırılınca sıradan bir avukat girdisiyle canlı
  fail-open üretti; `--dokum` satır-sonu kapısı "Windows'ta imkânsız" denen
  senaryoda bu makinede ateş etti; ZWSP katmanı `ictihat_getir` yanıtındaki
  **her markdown başlığında** ateşliyor.
- **Oran zaten sabit.** 5,26× → **5,41×**. Büyümedi, ama küçülmedi de.

**Yeni eksen: SADELEŞTİRME değil HİZALAMA.** Test ve denetim, işin *yapıldığı*
yere taşınır. Somut kapsam: A1 (evrak kaybı) · A2 (test dağılımı) · A3/A4
(sahte yeşil testler) · M8/M9 önkoşulları.

---

## 5. M8 / M9 önkoşulları — şu an **üretilmeyen** veri

Anatomi katmanı (kurgu kilitli) bu üç alan olmadan kurulamaz:

| Eksik | Nerede olmalı | Sonuç |
|---|---|---|
| **Karar tarihi** ayrıştırılmıyor | `kunye_ortak.py` (ESAS/KARAR/MERCİ/DAİRE var, TARİH yok) | M8'in zorunlu "örneklem beyanı → dönem" alanı kurulamaz |
| **Sayfa/satır izi** yok | `oa_ingest` UDF/DOCX/düz-metin hattı sayfa ayracı üretmiyor | M9 konkordansının `sayfa` sütunu boş kalır |
| **Taraf ve sonuç sınıfı** kalıcı değil | yalnız CLI argümanı + teslim makbuzu | M8'in taraf-bilinçli anatomisi dayanaksız kalır |

Ayrıca iki tasarım tuzağı ölçüldü: `_oa/arastirma/` dizini şu anda **sözleşme
dışıdır** (açılınca gölge-hat uyarısı üretir), ve `maruziyet.md` `_oa/cikti`
altına konursa `dosya-analiz.md`'ye **tam gömülür** — yani iç istihbarat
dilekçe yazıcısının bağlamına sızar.

---

### A6 · `maruziyet.md` gömülme tuzağı — plana bağlanmamıştı
`_oa/cikti` altındaki **her** dosya `dosya-analiz.md`'ye tam gömülür. `maruziyet.md`
(iç istihbarat: zayıf unsurlarımız) oraya konursa dilekçe yazıcısının bağlamına
**sızar** — anayasa m.6'nın anatomi düzlemindeki ihlali. §5'te ölçülmüştü ama
hiçbir iş kalemine bağlanmamıştı. Konum kararı M8'den **önce** verilmeli.

### A7 · Şema göçü riski — M8 örneklemini çarpıtır
Yeni alanlar (karar tarihi, paragraf izi, taraf/sonuç sınıfı) künye şemasını
değiştirir. Mevcut `_oa` klasörleri (441 ve 320 evraklık olanlar dâhil) eski
şemada kalır. M8 geldiğinde eski-yeni karışık külliyat **sessizce çarpık
örneklem** üretir. Şema sürümü + göç kararı, alan eklemeden önce verilmeli.

---

## 5b. Üç jüri hükmü (Fable 5, bağımsız, max efor)

**0 ONAY · 3 ŞARTLI-ONAY · 0 RET.** Üçü de eksen değişikliğini (sadeleştirme →
hizalama) ölçümle haklı buldu, üçü de **aynı itirazda** buluştu:

> Plan **içe dönük**. Elde dört bakir gerçek UYAP klasörü (idari, istinaf,
> aile, icra) dururken ağırlık sentetik test yazımına gidiyor. Oysa bu deponun
> **en ağır kusurlarının hiçbirini test bulmadı — hepsini saha buldu**:
> encoding çöküşü, elle yazılan defter, açılmayan UDF, geçerliyi kesen kapı.

Ortak şartlar: ölçüm ortamı sözleşmesi **mekanikleşsin** (CI'da `PYTHONUTF8`
unset ikinci koşu) · motor testleri **davranışsal** olsun ve en az bir **kırmızı
yol** içersin · her yeni teste "hangi saha arızasını yakalar" gerekçesi zorunlu,
gerekçesi yazılamayan test **yazılmaz** · motor başına en fazla ~150 satır bütçe
tavanı · `udf-cli`'nin gerçek sürümü teslim makbuzuna damgalansın.

**Jüri-3'ün açık uyarısı:** plan, şartlarla bile oranı ~5,41 → ~5,55'e
**büyütür**. "Oran küçülmeli" ölçütü ya açıkça yeniden onaylanmalı ya emekliye
ayrılmalı — **sessizce çiğnenmemeli**. (Bkz. §8/1.)

---

## 6. Bugünün asıl dersi

**Hata kodda değil, ölçüm ortamındaydı.**

Teslim hattı, avukatın kendi Windows ortamında (`PYTHONUTF8` ayarsız, cp1254)
çöküyordu: `subprocess.run(..., text=True)` çağrılarına `encoding=`
verilmediği için `udf-cli` çıktısı yerel kod sayfasıyla çözülüyor ve ilk
çok-baytlı karakterde `UnicodeDecodeError` fırlatıyordu. Sonuç sessiz bir hata
değil **teslim engeliydi**: geçerli bir dilekçe "GEÇERSİZ" ilan ediliyordu.

Görülmemesinin sebebi: geliştirme koşularının tamamı `PYTHONUTF8=1` ile
yapılmıştı ve o bayrak kusuru maskeliyordu. *"801 test yeşil"* beyanı **doğru
ama yanıltıcıydı** — sistemin fiilen çalıştığı ortam hiç sınanmamış, hep
düzeltilmiş bir ortam sınanmıştı.

Bu, günün tüm saha bulgularıyla aynı sınıftandır: **kapı yeşil görünüyordu,
değildi.** Defter elle yazılmıştı, UDF "üretildi" ama açılmıyordu, geçerlilik
kapısı geçerli dilekçeyi kesiyordu. Ortak kök: *doğru soruyu yanlış yerde
sormak.*

---

## 6b. Aynı ders, aynadan (2026-08-06) — CI

**Bu kez yerel yeşildi, CI kırmızıydı.** Aynı kanun, ters yön.

`v0.5.5.1`'de UDF hattı bilerek `npx udf-cli html2udf` tek yoluna kilitlendi
ve yerel motor kaldırıldı (B5: ürettiği `.udf` UYAP'ta açılmıyordu). `udf_yaz.py`
o günden beri **fail-closed**: oturum yoksa hiçbir `.udf` yazmaz. GitHub
koşucularında `npx` **var**, `udf-cli` **oturumu yok**. Zinciri sonuna kadar
koşturan **15 test** bu yüzden kırmızıya döndü — kod hatası değil, ortam.

Görülmemesinin sebebi: bildirimler okunmadı ve yerel koşu hep yeşildi.

**Bedeli, kırmızı testlerden büyüktü.** `ci.yml` şöyle diyordu: *"Release
kapısı: aile yapı denetimi + testler. İkisi de geçmeden yeşil olmaz."* Ama
`aile_dogrula` pytest'in **arkasında bir adımdı**; pytest patlayınca hiç
çalışmadı. Yani:

| | |
|---|---|
| Son yeşil koşu | `v0.5.5` — 28 Temmuz |
| Kırmızı koşu | **11** (v0.5.5.1 → v0.5.6.1) |
| Bu sürede çalışan yapı denetimi | **0 kez** |

Beş sürüm, var olmayan bir kapıdan geçti.

**Kanun:** *sürekli kırmızı bir kapı, olmayan kapıdır.* "Advisory kapı =
olmayan kapı" ile aynı hastalık — insan bakmayı bırakır. Ve: **bir kapı, başka
bir kapının arkasına saklanmamalı.**

**Onarım (yalnız `tests/` + `.github/`; `plugins/` altında tek satır değişmedi):**

1. `tests/oa_udf_ortam.py` — "gerçek yazıcı bu ortamda var mı" sorusunun **tek
   kaynağı**. Yoklamayı yeniden yazmaz; üretimdeki
   `udf_yaz.npx_kullanilabilir_mi()`yi çağırır ve **koşu başına bir kez**
   önbelleğe alır. (Aynı soru eskiden `test_udf_yaz.py`'de 5, `test_udf_metin.py`'de
   1 kez soruluyordu — her biri ayrı bir `npx … whoami` ağ turu. İkiz kaldırıldı;
   hem yerel hem CI koşusu hızlandı.)
2. **İki katman, "hepsini sustur" değil.** 15 testin 11'i aslında zincir
   *mantığını* sınıyordu, UDF'i tesadüfen istiyordu; bunlar `udf_arglari`
   fixture'ı ile koşar. Yazıcı **varsa fixture boştur** — avukatın makinesinde
   test bugünkünün aynısıdır, tam zinciri koşar. Yazıcı yoksa `--udf-yok`
   geçer; bu bayrak uydurma değildir, makbuza `udf_atlandi_istekle: true` diye
   yazılır. Gerçekten `.udf` artefaktı iddia eden 4 test görünür gerekçeyle
   atlanır; her birinin **ortamdan bağımsız ikizi** eklendi (818 → 821 test).
3. `aile_dogrula` **ayrı bir işe** alındı — bir daha testlerin arkasına
   saklanamaz. `pytest -rs`: atlanan her test gerekçesiyle listelenir.
4. Her koşunun başlık satırı durumu **basar**; sessiz atlama yok.

**Yeşil CI artık ne demek:** *"aile yapısı sağlam + teslim zincirinin mantığı
dört platformda ayakta."* **"UDF hattı çalışıyor" DEMEZ.** UDF hattı yalnız
avukatın kendi makinesinde (oturum açık) ve sahada doğrulanır. Bu ayrım
`ci.yml` başlığına da yazıldı — altı ay sonra rozet yanlış okunmasın.

**Reddedilen yol:** oturum jetonunu GitHub secret'a koymak. Dört iş × her
push ≈ 20 dönüşüm demekti; aylık kota tükenince **avukat gerçek dilekçesini
UDF'e çeviremezdi**. Test altyapısı müvekkil işini bloklayamaz. (Ayrıca jeton
kendini yalnız tutulduğu makinede tazeler; kopya bayatlar, CI yine kırmızıya
dönerdi.)

---

## 6c. Anonimleştirme sızıntısı (2026-08-06, aynı turda)

CI onarımının "2 atlanan test nedir" sorusundan çıktı.

`tests/test_oa_ingest_ocr_nobetci.py` v0.5.5'ten (`852fd3c`) beri depoda ve
depo **herkese açık**. İçinde bir müvekkil dosyasının **tam yolu sabit
yazılıydı**: kişisel Windows kullanıcı adı + `<yıl>_<esas>_<şehir>_<mahkeme>`
klasör adı; yanında iki gerçek evrak adı.

Anayasa m.7: *"hiçbir müvekkil, karşı taraf veya **dosya** ismen anılamaz"*
(Av.K. m.36 · KVKK). Esas numarası + mahkeme o dosyayı **tekilleştirir**.
`_saha/` klasörünü ve `SAHA-PB.md`'yi depo dışında tutmamızın gerekçesi tam
olarak buydu — ama bu, deponun **içindeydi** ve aylardır yayındaydı.

**İkinci bulgu, aynı satırda:** yol sabit yazılı olduğu için klasör yeniden
adlandırılınca test **sessizce atlanmaya** başladı. İki test bir süredir hiç
koşmuyordu ve kimse fark etmemişti — yine "ateşlemeyen kapı" sınıfı.

**Yapılan:** sabit yol kaldırıldı; referans `OA_SAHA_REFERANS` ortam
değişkeniyle verilir, beklenti listesi dava klasörünün kendi `_oa`'sında
(depo **dışında**) durur. Testlerdeki gerçek dosya kimlikleri kurgu ile
değiştirildi (`Örnek 1. İş Mahkemesi E. 2099/1` vb.); testlerin **amacı
korundu** — mahkeme deseni şehir adına değil `N. <tür> Mahkemesi` yapısına
bakar. Eklenti içindeki esas numarası 8 dosyada `saha dosyası A` ile
değiştirildi (yalnız açıklama satırları; **davranış değişmedi**).
Ve test **yeniden ateşler hâle geldi**.

**Dokunulmadı:** `Yargıtay 4. HD, E. 2023/1234` (uydurma test künyesi),
`E.2025/190` (Resmî Gazete'de yayımlanmış AYM kararı), sayı içermeyen şehir
anmaları (bir şehir bir dosyayı tekilleştirmez).

**Açık kalan — kullanıcı kararı:** bu içerik **geçmiş commit'lerde** duruyor.
Yalnız tepe temizlendi. Geçmişi silmek `git filter-repo` + force-push ister;
tüm SHA'lar değişir, etiketler ve mevcut klonlar kırılır.

---

## 7. Ölçüm

| Katman | Satır | 29 Tem (v0.5.5.5) |
|---|---|---|
| Doktrin (SKILL.md + references + README'ler) | 6.109 | 5.925 |
| Üretim kodu (`skills/*/scripts/*.py`) | 16.512 | 16.347 |
| Test | 16.142 | 15.736 |
| **Oran (kod+test)/doktrin** | **5,35×** | 5,41× (28 Tem tabanı: 5,26×) |

*(6 Ağu ölçümü; aradaki fark v0.5.6 + v0.5.6.1 + bu CI onarımının toplamıdır.
Oran **küçüldü** — doktrin, koddan ve testten hızlı büyüdü.)*

En büyük üç script tek başına 6.128 satır: `pipeline_kayit.py` (2.977),
`oa_hafiza.py` (1.581), `tam_tur.py` (1.570).

> **Ölçüm şerhi:** oran, paydanın tanımına duyarlıdır. Yalnız `SKILL.md` +
> `references` sayılırsa 7,16× çıkar. Yukarıdaki 5,41×, 28 Temmuz tabanıyla
> **karşılaştırılabilir** geniş tanımı kullanır (tüm `plugins/**/*.md`).
> İki sayıyı karıştırmak, oranın büyüdüğü yanılgısını üretir.

---

## 8. Karar bekleyen

1. **"Oran küçülmeli" ölçütü — geçerli mi?** Üç jüriden ikisi bunu doğrudan
   sordu. Plan, en dar hâliyle bile oranı büyütür. Üç seçenek: (a) ölçüt aynen
   geçerli → v0.5.6 yalnız A1+A5+önkoşullar olur, motor doğrulaması repo testi
   yerine **bakir klasörde saha koşusu** ile yapılır (net ~sıfır büyüme);
   (b) ölçüt "zırh/tören şişmesi" olarak yeniden tanımlanır; (c) emekliye ayrılır.
   **Sessizce çiğnenmeyecek** — karar buraya yazılacak.
2. **Ağırlık nereye?** Jürinin ortak itirazı: dört bakir klasör dururken
   sentetik test yazmak. v0.5.6 sahaya mı dönsün (playbook hazır), repoda mı
   kalsın?
3. ~~**`udf-cli` pinlensin mi?**~~ → **Karar verildi (2026-10-05):** sabitle +
   Layer 0'a dahil et (bkz. A5). Sürüm teslim makbuzuna damgalanır.
4. **`_oa/arastirma/` meşrulaştırılsın mı**, yoksa anatomi mevcut dizinlere mi
   yazsın? (gölge-hat bekçisini zayıflatmadan) — **ve `maruziyet.md` nereye?** (A6)

---

## 10. Saha test protokolü

`SAHA-PB v1.0` yazıldı: **depo dışında**, `uyap-evraklar/_saha/SAHA-PB.md`
(gerçek klasör adları taşıdığı için GitHub'a girmez). Özü: bir kapı ancak
avukatın **kendi ortamında**, gerçek dosyada, koşu penceresi içinde zaman
damgalı bir **eser** bırakmış ve o eser aşağı akışta **tüketilmişse**
ateşlemiştir; gerisi beyandır.

Bugünkü dersi yapısal olarak kapatan kural: koşu, ortam parmak izi almadan
başlamaz; `PYTHONUTF8` tanımlıysa koşu **başarısız değil HÜKÜMSÜZ** sayılır —
hiçbir çıktısı kanıt olamaz. Ayrıca koşu-içi onarım yasak (çökme bulgudur),
ölçümü avukat **ayrı terminalde** yapar (sistem kendi karnesini yazamaz), ve
başarı ölçütü koşu başlamadan yazılıp kilitlenir.

İlk adım **KOŞU-0**: kullanılmış bir klasörde ölçüm aygıtının provası — bakir
maliyeti sıfır. Gerekçe bugünün dersinin ta kendisi: doğrulanmamış ölçüm aygıtı
kıt bakir örneğe doğrultulmaz.

---

## 9. Nasıl doğrulanır

```bash
python -m pytest tests -q
```

```bash
python plugins/ortak-avukat/skills/oa-usta/scripts/aile_dogrula.py plugins/ortak-avukat/skills
```

**CI'ı YAZICISIZ ortamda taklit et** (avukatın gerçek oturumuna dokunmadan —
GitHub koşucusunun gördüğünü yerelde görmek için):

```bash
OA_TEST_UDF_YAZICI=0 python -m pytest tests -q -rs
```

**Sürüm etiketlemeden ÖNCE CI'a bak** (§6b dersi — sürekli kırmızı bir kapı,
olmayan kapıdır):

```bash
gh run list --limit 5
```

Avukatın gerçek ortamını sınamak için `PYTHONUTF8` **ayarlanmadan** koşulmalıdır
— aksi hâlde platforma özgü kusurlar maskelenir.
