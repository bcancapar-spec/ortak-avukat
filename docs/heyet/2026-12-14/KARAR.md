# KARAR MATERYALİ — heyet koşumu 2026-12-14 (push öncesi)

**Dal:** `guncelleme/0.6.0-promptlar` · **Denetlenen HEAD:** `a3b4da4` · **Onarım turu:** `b6264a3` (ESAS E-3),
`4623f8f` (GÜVENLİK G-1), `f9fcbd3` (ESAS E-10; GÜVENLİK G-17, G-18), `6013543` (GÜVENLİK G-25, G-26, G-28, G-29) ·
**Taban:** `origin/main` = `7fff41d` (ortak ata
`ceffae2`) · **Kapsam:** `origin/main..a3b4da4` — 11 commit, 135 dosya, +18289/−498 · **Push:** bu belge yazılırken
yapılmadı; dal uzak depoda yok. Heyet karar vermez, karar materyali üretir (anayasa m.9); push yalnız avukatın
kararıyla.

**Niteliği.** Bu dalın ilk heyet koşumu. On bir commit'in ilk sekizi (`3342911`, `239b1f1`, `218a6b3`, `021b91d`,
`98a61c8`, `de38cdb`, `cbc6ed4`, `d1e2d7a`) daha önce heyet görmemişti; son üçü (`9b263c4`, `1078bfb`, `a3b4da4`) bu
oturumda yazıldı. Avukat talimatı (2026-12-14): commit'le, GitHub'a gönder, yerel eklentiyle eşle. Üç üye aynı anda
çağrıldı; her biri tanım dosyasını ([../ajanlar/](../ajanlar/)) okudu, kapılarını kendi geçici çalışma kopyasında
koşturdu ve kopyasını kaldırdı. Orkestra oturumunun çalışma raporu ([ajan-raporlari/00-INDEX.md](ajan-raporlari/00-INDEX.md))
beyan sayıldı, ağaçta ölçüldü. İlk sonuç PUSH ETME idi (tek BLOKLAYICI: G-1). Orkestra G-1'i ve kendi getirdiği
gerilemeyi (E-3) aynı gün önce kırmızı testle onardı; ilgili iki üye yalnız fark üzerinde doğruladı. O doğrulama iki
onarımı kapalı buldu, ama G-1 onarımından sonra da dar bir sınıfta gerçek plakanın aklandığını ölçtü; GÜVENLİK bunun
push'tan önce kapanmasını şart koştu. Orkestra üçüncü onarımı yazdı (`f9fcbd3`); GÜVENLİK ikinci doğrulamada onu kapalı
buldu, ama aynı kapıda dalın başından beri duran bir yutma kaçışını (G-25) ve o commit'in temiz kopyada bir kırmızı
verdiğini (G-26) ölçtü, ikisini de push'tan önceye koydu. Orkestra dördüncü onarımı yazdı (`6013543`); GÜVENLİK üçüncü
doğrulamada onu da fark üzerinde ölçtü ve kapalı buldu (§5). Doğrulama üç tur sürdü ve ilk iki tur aynı kapıda yeni bir
açık buldu;
bu, kapının bugünkü durumu hakkında başlı başına bir veridir (§7).

**Karar kuralı** (protokol m.3, [../README.md](../README.md)): tek BLOKLAYICI bile varsa PUSH ETME; üçü de PUSH diyorsa
PUSH; ŞARTLI PUSH şartları birleştirilir, her şart bir onarım kalemi olur.

## 1. Üç öneri yan yana

**İlk tur (denetlenen HEAD `a3b4da4`)**

| Üye | Rapor | Öneri | BLOKLAYICI | UYARI | NOT | Kendi koşturduğu ana kapılar (son satır) |
|---|---|---|---|---|---|---|
| USUL | [01-usul.md](01-usul.md) | ŞARTLI PUSH | 0 | 4 | 8 | tam süit (CI ayarı) `4871 passed, 12 skipped in 134.19s` · zamanlama `1 passed` · toplanan 4884 = OA-SUIT-SAYISI · aile `TEMİZ` (20) · ruff `All checks passed!` · satır sayacı güncel · kurulu eklentide kanca denetimi `TÜM MEKANİK KONTROLLER GEÇTİ` · sıcak yolda ağır modül yok |
| ESAS | [02-esas.md](02-esas.md) | ŞARTLI PUSH | 0 | 3 | 5 | 39 test dosyası `1146 passed, 2 skipped` · vitrin ve kanal kümesi `82 passed` · deneyler sentetik veriyle |
| GÜVENLİK | [03-guvenlik.md](03-guvenlik.md) | PUSH ETME (G-1 onarılana dek) | 1 | 4 | 11 | b38 `3 passed` · metin ve kaynak hijyeni `7 passed` · güvenlik kümesi (51 dosya) `1233 passed` · eklenen 18.289 satırda sır deseni 0 |
| **Bütün** | | **PUSH ETME → onarım turu** | **1** | **11** | **24** | |

**Doğrulama turları (yalnız fark)**

| Üye | Rapor | Fark | Kapanış | Yeni bulgu | Öneri | Kendi koşturduğu kapılar (son satır) |
|---|---|---|---|---|---|---|
| ESAS | [04-dogrulama-esas.md](04-dogrulama-esas.md) | `a3b4da4..4623f8f` | E-3 ŞART KAPANDI | UYARI 2 (E-9, E-10) · NOT 2 (E-11, E-12) | ŞARTLI PUSH; push'tan önce esas şartı yok | hedefli küme `602 passed` · belge hijyeni `28 passed` |
| GÜVENLİK | [04-dogrulama-guvenlik.md](04-dogrulama-guvenlik.md) | `a3b4da4..4623f8f` | G-1 ŞART KAPANDI · E-3 (güvenlik yönü) ŞART KAPANDI | UYARI 3 (G-17, G-18, G-21) · NOT 5 (G-19, G-20, G-22, G-23, G-24) | ŞARTLI PUSH; push'tan önce G-17 + G-18 ve G-2 teyidi | güvenlik kümesi (52 dosya) `1299 passed` · tam süit (CI ayarı) `4906 passed, 12 skipped` · eklenen 284 satırda sır deseni 0 |
| GÜVENLİK | [05-dogrulama-guvenlik.md](05-dogrulama-guvenlik.md) | `4623f8f..f9fcbd3` | G-17, G-18 ŞART KAPANDI | UYARI 2 (G-25, G-26) · NOT 5 (G-27 … G-31) | ŞARTLI PUSH; push'tan önce G-25, G-26 ve bu belgenin kesinleşmesi | test dosyası `163 passed` · güvenlik kümesi (52 dosya) `1384 passed` · tam süit temiz kopyada (CI ayarı) `1 failed, 4990 passed, 12 skipped` (G-26) · eklenen 239 satırda sır deseni 0 |
| GÜVENLİK | [06-dogrulama-guvenlik.md](06-dogrulama-guvenlik.md) | `f9fcbd3..6013543` | G-25 ŞART KAPANDI · G-26 ŞART KAPANDI · G-28, G-29 kapandı | NOT 3 (G-32, G-33, G-34) | kayıt commit'i (kod yok; bu belge kesinleşmiş; temiz kopyada süit yeşil) yerine gelince PUSH; yeniden güvenlik turu gerekmez | tam süit temiz kopyada (CI ayarı) `5007 passed, 12 skipped` · test dosyası `179 passed` · güvenlik kümesi (52 dosya) `1400 passed` · zamanlama `1 passed` · eklenen 116 satırda sır deseni 0 |

Bütün turların toplamı (üye sayımlarının toplamı; iki üyenin aynı kusuru ayrı saydığı kalemler iki kez sayılır):
BLOKLAYICI 1 · UYARI 18 · NOT 39.

## 2. Bütünleşik sonuç

**İlk sonuç: PUSH ETME.** Tek BLOKLAYICI G-1'dir: Layer 0 kayıt kapısında plaka muafiyeti beyan edilen dar bağlamdan
genişti; ana dalın yakaladığı plaka bu dalda geçiyordu. Bunun dışında: sır sızıntısı yok; yeni uç nokta ve üçüncü taraf
ilanı yok; kanca ağına tek, standart ekleme var; hiçbir test atlanmadı; "önce kırmızı" on commit'te yeniden üretildi;
süre kurallarının teyit izi var.

**Onarım turlarından sonra: ŞARTLI PUSH; push'tan önceki şartların tamamı yerine geldi.** G-1 `4623f8f` ile, E-3 `b6264a3` ile kapandı (iki üyenin doğrulaması: ŞART
KAPANDI). Doğrulamanın bulduğu kalan plaka kaçışı (E-10, G-17, G-18) `f9fcbd3` ile kapandı (GÜVENLİK ikinci doğrulama:
ŞART KAPANDI). İkinci doğrulamanın bulduğu yutma kaçışı ve kapı kırmızısı (G-25, G-26) `6013543` ile ele alındı;
GÜVENLİK'in üçüncü doğrulaması: G-25 ŞART KAPANDI (sekiz kurgunun sekizi; 10.080 kurgunun tamamı; bitişik yazım 6.048/6.048; yeniden taramanın açabileceği kaçış arandı, bulunmadı; 1.276.000 kurguda geri adım 0, ana dala göre yeni alarm 0), G-26 ŞART KAPANDI, G-28 ve G-29 kapandı; yeni bulgu yalnız NOT (G-32, G-33, G-34); push'tan önce kalan iki kayıt işi — bu belgenin kesinleşmesi ve kod içermeyen kayıt commit'inin temiz kopyada yeşil olması. "Push'tan önce" şartlarının durumu §4'tedir.

## 3. Bulgular — tek liste

**BLOKLAYICI**

- **G-1** (GÜVENLİK; `cbc6ed4`; `oa_hafiza.py` plaka muafiyeti). Öncül kümesi kurumsal sözcük kümesinin tamamıydı;
  gündelik hukuk sözcüğü gerçek plakayı aklıyordu. **KAPANDI** — `4623f8f`; kalan dar sınıf `f9fcbd3` (§5).

**UYARI**

- **U-1** (USUL). `STATUS.md` on bir commit'in hiçbirini, `YOL-HARITASI.md` son sekiz commit'in açık kalemlerini
  taşımıyordu. **KAPANDI** — kayıt commit'i.
- **U-2** (USUL) = **E-2** (ESAS). Vitrin ve sözlük "onay bayrağı yoktur; kişisel veri taşıyan metin bu araca
  gönderilmez" diyordu; ağaçta onaylı yol var. **KAPANDI** — kayıt commit'i (vitrin ağacın bugünkü hâlini anlatır;
  avukatın yanıtı §6'da).
- **U-3** (USUL). Teslim makbuzu testi CI ayarında beş commit boyunca kırmızıydı; o commit'lerin iletileri "0 kırmızı"
  diyor; `9b263c4` kayda girmemişti. (a) kayıt ve (b) açık davranış sorusu **KAPANDI** — kayıt commit'i. (c) "commit
  öncesi süit CI ayarıyla da koşulur" kuralı avukat kararı bekliyor.
- **U-4** (USUL). PR açılmadan yapılan push CI'yi tetiklemez; bu commit'ler Ubuntu'da ve Python 3.12/3.13'te hiç
  koşmadı. **AÇIK** — birleştirme ve etiketten önce zorunlu.
- **E-1** (ESAS) = **G-4** (GÜVENLİK). Dış gönderim izni soru anında yazılıyor; avukat pencerede reddetse de satır 600
  saniye geçerli kalıyor. Pencere metnindeki "reddederseniz hiçbir şey gitmez" cümlesi ve CHANGELOG'daki sınır cümlesi
  bununla örtüşmüyor. Düz akışta zarar yok; açık G-3 kaçışlarıyla birleşince işler. **AÇIK** — onarım tasarım
  değişikliğidir, kararı avukatta; `main`'e birleştirmeden önce zorunlu.
- **E-3** (ESAS). `a3b4da4` ile sınırsızlaşan uyarı listesi belge güvenlik bloğunu kancanın bağlam tavanının dışına
  itebiliyordu. **KAPANDI** — `b6264a3` (§5).
- **E-9** (ESAS, doğrulama). Plaka muafiyetinin daralması meşru sorguda iki sınıf yeni yanlış alarm üretiyor (gündelik
  sözcük öncüllü noktasız daire atfı; yılın ya da madde numarasının ardında taşıt sözcüğü gelen trafik sorguları). Ret
  iletisi onaylı geçişi öneriyor, noktalı yeniden yazımı göstermiyor. Yön güvenli; saha sıklığı ölçülmedi. **AÇIK** —
  push'tan sonra olabilir.
- **E-10** (ESAS, doğrulama) = **G-18** (GÜVENLİK, doğrulama). `4623f8f`'ten sonra da gerçek plaka aklanıyordu:
  gündelik eşsesli öncül ("ay", "madde"), küçük harfli öncül, köprü sözcüğünün ardındaki taşıt sözcüğü, atıf biçimi
  taşımayan daire dizisi. **KAPANDI** — `f9fcbd3` (GÜVENLİK ikinci doğrulama; §5); beyan edilen artık sınır §7'de.
- **G-17** (GÜVENLİK, doğrulama). Öncül deseni sözcüğün kuyruğundan eşleşiyordu (şapkalı harften ya da rakamdan sonra
  gelen parça öncül sayılıyordu). **KAPANDI** — `f9fcbd3` (GÜVENLİK ikinci doğrulama).
- **G-25** (GÜVENLİK, ikinci doğrulama). Yutma kaçışı: plaka taraması çakışmasızdı; muaf sayılan madde zinciri ardından
  gelen gerçek plakanın il kodunu madde numarası diye tüketiyor, plaka hiç sınanmıyordu. Farkla gelmedi (`cbc6ed4`'ten
  beri); ana dal yakalıyordu; beyansızdı; önceki iki onarım ve ilk iki tur görmedi. **KAPANDI** — `6013543` (§5).
- **G-26** (GÜVENLİK, ikinci doğrulama; kapı bulgusu). `f9fcbd3` temiz kopyada CI ayarıyla 1 kırmızı veriyordu: süit
  işaretçisi 5004, iki vitrindeki test sayısı 4.919. O commit'in kaydındaki "4991 geçti" çalışma ağacında ölçülmüştü.
  Orkestranın hatasıdır: vitrin dosyaları kısmi sahnelenirken sayaç satırı eksik alındı. **KAPANDI** — `6013543`;
  süit artık commit ağacının temiz kopyasında koşulur (§4).
- **G-2** (GÜVENLİK). Heyet tanımındaki "katı engel" ölçütü harfiyen karşılanmıyor: onaylı yol geldi (`d1e2d7a`). Depo
  bunu avukat kararı diye kaydediyor. Şart: avukatın teyidi (§6); tanım metninin güncellenmesi push'tan sonra olabilir.
- **G-3** (GÜVENLİK). Dış gönderim kilidinin ret listesi dar: `npx` dışındaki başlatıcı biçimleri, izin defteri adını
  dolaylı yazma, dolaylı adla iç işlev çağrısı ve heredoc ile yazılan betik karar almıyor; iki kanca metni dış aracın
  doğrudan çağrısını hâlâ "resmî hat" diye tarif ediyor. `main`'e göre gerileme değil. **AÇIK.**
- **G-5** (GÜVENLİK; miras). `udf_metin.py` UDF'i süzgeçsiz ve izinsiz dış araca veren ikinci okuma yoludur; kanca bu
  betiğin çağrısına karar vermiyor. **AÇIK.**
- **G-21** (GÜVENLİK, doğrulama) = **E-11** (ESAS, NOT düzeyinde). Uyarı listesinin payı Python karakteriyle
  sayılıyor; tavanı uygulayan tarafın birimi ölçülmedi (UTF-16 ise temel düzlem dışı karakter taşıyan uyarılarda belge
  güvenlik bloğu yine dışarıda kalabilir). Gerileme değil. **AÇIK** — push'tan sonra olabilir.

**NOT** (şart değildir; onarım defterine girer)

- USUL: N-1 kurulu eklentide içerik farkını kanca denetimi görmez (eşitleme içerik karşılaştırmasıyla doğrulanır) ·
  N-2 sürüm defteri tablosu yok · N-3 ölçüm aracında sıkıştırma kipi yok · N-4 dört sayı ayrışması (§4) · N-5
  `--baslat` var olan defteri sıfırlar (miras) · N-6 `d1e2d7a`'nın kendi "karşı görüş turu" şartı (§4) · N-7
  `.claude/agents/` yok, üyeler genel ajan olarak çağrıldı · N-8 dal `main`'den ayrışmış (beş commit geride; dört
  dosyada çakışma beklenir).
- ESAS: E-4 dış araç hata dönerse istisna kaydı yazılmıyor, izin tüketilmiyor (= G-7) · E-5 bayat künye kapısı ses,
  görüntü ve e-posta uzantılarında susuyor · E-6 kalan tavanlardan süre nöbetinin sınıf başına beş sınırı
  "dokunulmayanlar" listesinde yok · E-7 on üç yeni ceza süre kuralının teyit izi var; adli tatil rejimi içtihat
  teyitsiz, erken tarihle çözülmüş · E-8 süre defteri yazımında dosya kilidi yok · E-12 (= G-23) paylı uyarı listesi
  her adımda baştan kuruluyor, süre uyarı sayısının karesiyle büyüyor (sahada ölçülen uyarı sayısı 4 ve 5).
- GÜVENLİK: G-6 izin taslağın özetine bağlı, giden dosyanın o taslaktan türediği doğrulanmıyor · G-7 (= E-4) · G-8
  çift kanal tekilleştirmesi dış gönderim kuralından önce · G-9 kök dava klasörü değilse kilit susuyor (belgelenmiş
  sınır) · G-10 iki kanca deseni tek satırlı çok uzun komutta karesel yavaşlıyor · G-11 gönderim öncesi web kapısı plaka
  ve ad-soyad tanımıyor (miras) · G-12 niyet içi daraltmaların yan etkisi (etiketli on haneli dizi, ASCII yazımda
  kurumsal sözcükle eş soyadı) · G-13 düz metinde belgenin bildirdiği kodlama beyaz listesiz çözücüye gidiyor · G-14
  bağlama giren defter açıklaması ve dosya adları görünmez karakterden arındırılmıyor · G-15 test verisinde gerçek bir
  ilin kurum adları (numaralar sentetik) · G-16 ilk canlı testte üç sürümün onaysız dışarı gittiği herkese açık metinde
  anlatılıyor (tanımlayıcı ayrıntı yok; yayımlamak avukatın kararı) · G-19 ardıl bakışı dardı — ayraç ve köprü sözcüğü
  kısmı `f9fcbd3` ile kapandı; araya giren sayı, listede olmayan taşıt adları ve öndeki plaka sözcüğü açık · G-20 on
  taşıt kökü ve noktalama atlaması kilitsizdi — `f9fcbd3` ile kilitlendi · G-22 belge güvenlik bloğu en çok dördüncü
  sırada; önündeki bloklar büyürse dışarıda kalır (miras sıra) · G-24 küçük harfli ve tireli plaka yazımı ana dalda da
  tanınmıyor (miras) · G-27 `f9fcbd3` başlığındaki "takvim ayı, uyuşturucu madde aklayamaz" cümlesi kanun harfli plaka
  için kendi sınır cümlesiyle çelişiyor; tümü büyük harfli metinde "AY" yine öncül; ardıl bakışı köprü listesinde
  olmayan her sözcükte duruyor — kayıt `6013543` ile CHANGELOG'da düzeltildi, davranış beyanlı artıktır · G-28 şapkalı
  yazılmış madde sözcüğü öncül olmuştu — `6013543` ile kapandı · G-29 muafiyetin sınıf sınırlarını gevşeten dört bozma
  denemesi kilitsizdi — `6013543` ile kilitlendi · G-30 `f9fcbd3` kaydının yanlış alarm listesinde iki sınıf eksikti —
  kayıt düzeltildi, alarm sınıfları sürüyor · G-31 çok atıflı uzun metinde süre karesel; `6013543` bunu ağırlaştırdı
  (§5) · G-32 `6013543`'ün yanlış alarm sınıfı beyandan geniş: zincirin iki haneli son numarası + boşluk + bir ila üç
  BÜYÜK harf + iki ila beş haneli sayı (tek harf de tetikler; CHANGELOG "iki ya da üç harfli" diyor); en çok trafik
  tazminatı araştırmasına dokunur ("TBK 49 TBK 55 KTK 109 zamanaşımı" artık bulgu); virgüllü yazım temiz; gizlilik
  zararı yok · G-33 süre: sayısı kısaltmaya bitişik zincir `f9fcbd3`'te doğrusaldı, `6013543`'te karesel (24 bin
  karakterde 4,7 → 831 ms); olağan sorguda fark yok; yüzey kısa, kanca yolunda değil — üye kabul edilebilir buldu ·
  G-34 küçük harfli ve tireli plaka muaf atfın ardında da tanınmaz (miras G-24; yeni sınıf değil).

## 4. Şartlar — zamanlamasına göre

**Push'tan ÖNCE**

1. G-1 onarımı, ters yön testi ve güvenlik doğrulaması — **yerine geldi** (`4623f8f`;
   [04-dogrulama-guvenlik.md](04-dogrulama-guvenlik.md)).
2. Layer 0 artığının beyanla örtüşmesi (G-17, G-18; GÜVENLİK ilk doğrulama şartı 1, (a) yolu) — **yerine geldi**
   (`f9fcbd3`; [05-dogrulama-guvenlik.md](05-dogrulama-guvenlik.md): ŞART KAPANDI).
3. Yutma kaçışı (G-25; GÜVENLİK ikinci doğrulama şartı 1, (a) yolu) — **yerine geldi** (`6013543`;
   [06-dogrulama-guvenlik.md](06-dogrulama-guvenlik.md)).
4. Gönderilecek son HEAD temiz kopyada tam süitte yeşil (G-26) — **yerine geldi**. `6013543` ağacının temiz kopyasında:
   CI ayarı `5007 passed, 12 skipped`; gerçek UDF yazıcısı `5018 passed, 1 skipped`; zamanlama `1 passed`. Kayıt
   commit'inin ağacı (bu belge dahil) aynı yöntemle koşuldu: sonucu o commit'in iletisindedir (bir belge kendi ağacının ölçümünü taşıyamaz).
5. G-2 avukat teyidi — **yerine geldi** (§6; avukatın sözü aynen).
6. Kayıt commit'i (USUL şart 1): U-1, U-3 (a) ve (b), N-4, heyet raporları ve bu belge, CHANGELOG koşum satırı —
   **yerine geldi**, bir çekinceyle: N-4 (a) düzeltildi (CHANGELOG "4778" → "4779"; commit iletisi ve işaretçiyle
   tutarlı); N-4 (b) **belirlenemedi** — CHANGELOG ve `cbc6ed4` iletisi "on yarım yazım artığı", kod açıklaması ve
   test belgesi "üç" (adlarıyla) diyor; iki ayrı ölçüm anı olabilir, kaynağı bu oturumda doğrulanamadı; `STATUS.md`
   açık kalemlerine yazıldı. N-4'ün öbür iki ayrışması (`cbc6ed4` "50 kırmızı" ↔ ölçülen 51; `98a61c8` "üçü de önce
   kırmızı" ↔ ölçülen 2) commit iletilerindedir, değiştirilemez; burada kayda geçti. Aynı türden üç kayıt daha:
   `4623f8f` iletisindeki "gündelik hukuk sözcüğü gerçek plakayı aklayamaz" cümlesi "ay" ve "madde" için ölçümle
   örtüşmüyordu; `f9fcbd3` başlığındaki "takvim ayı, uyuşturucu madde … aklayamaz" cümlesi kanun harfli plaka için
   kendi sınır cümlesiyle çelişir (G-27); `f9fcbd3` iletisindeki "4991 passed" temiz kopya için doğru değildir
   (G-26). Üçünü de sonraki commit ve CHANGELOG yazar.
7. U-2 vitrin ve sözlük lafzı (USUL şart 2) — **yazıldı**, bir çekinceyle: avukat lafzı onaylamak yerine kuralın
   değişmesini istedi; vitrin bu commit'te ağacın bugünkü hâlini anlatır (§6).
8. N-6 (USUL şart 3): `d1e2d7a`'nın kendi sınır cümlesi "karşı görüş turu ve heyet yapılmadı — push'tan önce gerekir"
   diyordu. Heyet bu koşumdur. Karşı görüş için orkestranın değerlendirmesi: GÜVENLİK ve ESAS raporları kilidi karşı
   taraf gözüyle sınadı (G-3: başlatıcı biçimleri 9/9, dolaylı defter adı 2/2; G-4 ve E-1: ret sonrası geçerli izin;
   G-6: başka dosyada geçen işlev kapısı; G-8: tekilleştirme sırası) ve açık buldu. Tur fiilen yapılmıştır; sonucu
   "kilit dolanmaya karşı ana dala göre daha sıkı, ama sızdırmaz değil"dir. Açıkların onarımı üyelerin kendi takvimine
   göre push'tan sonra, birleştirmeden öncedir. Bu bir orkestra değerlendirmesidir; ayrı bir karşı görüş turu isteyip
   istemediği avukatın kararıdır.

**Push'tan sonra — `main`'e birleştirmeden ya da etiketten ÖNCE**

9. E-1 / G-4: reddedilen ya da kullanılmayan iznin kapatılması (sonraki kanca ateşlemesinde `iptal` satırı), kırmızı
   test, pencere ve CHANGELOG sınır cümlesinin düzeltilmesi. Tasarım kararı avukatta.
10. G-3: ret listesinin genişletilmesi ve iki kanca metninin düzeltilmesi. G-5: ikinci dış okuma yolu.
11. Heyet GÜVENLİK tanımındaki "katı engel" ölçütünün avukatın güncel kararına göre güncellenmesi.
12. U-4: PR ile altı bacaklı CI (Ubuntu ve Windows; Python 3.12, 3.13, 3.14).
13. N-2, N-3: sessiz makinede sürüm defteri tablosu; ölçüm aracına sıkıştırma kipi.

**Push'tan sonra olabilir**

14. E-9 (G-30 ve G-32 ile birlikte): yanlış alarm sınıfları ve CHANGELOG'daki beyanın genişletilmesi (tek harfli
    kısaltma; kanun kümesinde olmayan kısaltmalar — örnek KTK); ret iletisi önce noktalı yeniden yazımı göstersin; kurulu kopyaya alındıktan sonraki ilk trafik konulu dosyada
    plaka kaynaklı onaylı geçiş izleri sayılsın.
15. G-21 / E-11: pay UTF-16 birimiyle sayılsın ya da belge güvenlik bloğu listenin önüne alınsın; G-22: blok ilk
    sıraya; G-23 / E-12: birikimli uzunlukla tek geçiş.
16. G-19'un kalanı (araya giren sayı, taşıt adları, öndeki plaka sözcüğü); G-24 (miras).
17. G-31, G-33: plaka muafiyetinde öncül bakışı metnin başından taranıyor; çok atıflı uzun metinde süre karesel. Öncül
    bakışı sondan başa yürütülerek doğrusal yapılabilir (eşdeğerlik testiyle).

**Avukat kararı bekleyenler (zamanı avukatta)**

18. Dış araca gönderimin hafifletilmesi (§6): onayın kanalı ve kapsamı.
19. U-3 (c): "commit öncesi süit CI ayarıyla da koşulur" kuralı.
20. `--udf-yok` ile teslimde taslak dava kökündeyse "KÜNYE BAYAT" reddi istenen davranış mı.
21. N-5: `--baslat` var olan defteri sıfırlar.
22. G-16: canlı test anlatısının herkese açık depoda yayımlanması.

## 5. Onarım turları — ölçümler

**E-3 → `b6264a3`.** Kullanıcı turu kancasında uyarı listesi sırasını korur, metni öbür bloklardan artan paya göre
kurulur; tavana sığan her uyarı adıyla taşınır, sığmayan sayılır ve nereden okunacağı yazılır. Sayı sınırı geri gelmedi.
Üç test önce kırmızı görüldü; yedi bozma denemesinin yedisi yakalandı. Tam süit CI ayarı `4877 passed, 12 skipped`;
gerçek UDF yazıcısı `4888 passed, 1 skipped`; toplanan 4890 = işaretçi; zamanlama, aile, ruff, satır sayacı temiz; sıcak
yolda ağır modül yok. Üyelerin ölçümü: ESAS — 38, 40, 60, 200 ve 1000 uyarılık kurgularda bağlam tavanın içinde, belge
güvenlik bloğu içeride, taşınan ile sığmayan toplamı tam; pay verilmeden eski ve yeni işlev 16 kurguda bayt bayt aynı.
GÜVENLİK — 60 uyarıda bağlam 15.066 → 9.803 karakter, blok tavanın içinde; 3.000 uyarıda 9.807.

**G-1 → `4623f8f`.** Plaka muafiyeti üç koşulu birlikte ister: harf grubu kanun ya da daire kısaltması; hemen önceki
sözcük kısaltma, yüksek merci adı ya da madde sözcüğü; hemen ardından plaka ya da taşıt sözcüğü gelmez. Fark ölçümü
(sentetik, 3.105 kurgu, ardında "plakalı araç"): plaka bulgusu ana dalda 3.105, onarımdan önce 27, onarımdan sonra
3.105. Ardında sözcük olmadan: 3.105 / 27 / 2.030. 22 test önce kırmızı görüldü, yedisi ters yön bekçisi; on üç bozma
denemesinin on üçü yakalandı. Tam süit CI ayarı `4906 passed, 12 skipped`; gerçek UDF yazıcısı `4917 passed, 1
skipped`; toplanan 4919 = işaretçi. Üyelerin ölçümü: GÜVENLİK 3.105 kurguyu ve "22 önce kırmızı"yı yeniden üretti;
60.000 rastgele sorguda onarımın temize çevirdiği bulgu 0. ESAS 2026-12-01'de ölçülen yanlış alarmın geri gelmediğini
doğruladı (71 meşru sorgudan 38'i temiz).

**E-10, G-17, G-18 → `f9fcbd3`.** Muafiyet yalnız iki kurulu biçimde işler: kanun maddesi zinciri (öncül madde sözcüğü
ya da BÜYÜK harfli kanun kısaltması; harf grubu kanun kısaltması; sondaki sayı sıfırla başlamaz, 1535'i aşmaz) ve daire
atfı (öncül yüksek merci adı ya da BÜYÜK harfli merci kısaltması; harf grubu HD, CD, İD; sondaki sayı yıl + esas
kuyruğu, gün + tarih kuyruğu ya da yıl). Öncül tam sözcüktür; taşıt sözcüğü her ayracın ve köprü sözcüklerinin ardında
da aranır; daire kısaltması öncül değildir. Fark ölçümü (sentetik; `de38cdb` / `b6264a3` / `4623f8f` / `f9fcbd3`):
ESAS'ın 13 gerçek plaka biçiminden yakalanan 13 / 5 / 8 / 13; 11 doğal cümlesinden 11 / 1 / 2 / 11; 8.850 kurguluk
ızgarada kuyruksuz dizide 8.850 / 300 / 5.625 / 8.318 (kalan 532'nin tamamı madde zinciri biçiminde); dört köprü
kuyruğunda 8.850 / 300 / 5.625 / 8.850; kuyruktan eşleşen on üç öncüllü 325 kurguda (`de38cdb` / `4623f8f` /
`f9fcbd3`) 325 / 25 / 325. Ters yön: ESAS'ın 71 meşru sorgusundan temiz kalan 7 / 58 / 38 / 37. 32 test ve değişen bir
küme testi önce kırmızı görüldü; 44 bozma denemesinin 44'ü yakalandı. Tam süit CI ayarı `4991 passed, 12 skipped`;
gerçek UDF yazıcısı `5002 passed, 1 skipped`; toplanan 5004 = işaretçi; zamanlama, aile, ruff, satır sayacı temiz; sıcak
yolda ağır modül yok.

**G-25, G-26, G-28, G-29 → `6013543`.** Tarama `_muaf_olmayan_plaka_var_mi` işlevine alındı: muaf eşleşmeden sonra tarama
o eşleşmenin sondaki sayısından yeniden başlar (sayı kısaltmaya bitişik yazılmış olsa da). Öncül deseninden şapkalı
harfler çıktı. İki vitrindeki test sayısı işaretçiyle birlikte commit'lendi. Fark ölçümü (sentetik; ana dal /
`4623f8f` / `f9fcbd3` / `6013543`): yutma ızgarasında (7 öncül × 72 madde numarası × 4 kanun × 5 plaka = 10.080 kurgu;
üç kuyrukta aynı) plaka bulgusu 10.080 / 0 / 4.032 / 10.080; bitişik yazımda (6.048 kurgu) 6.048 / 0 / 0 / 6.048;
şapkalı madde sözcüğünde (192 kurgu) 192 / 192 / 0 / 192. Ters yön: 2.576 saf madde zinciri üç dal sürümünde de temiz;
ESAS'ın 71 meşru sorgusundan temiz kalan 37 → 37; 200.000 rastgele sorguda `f9fcbd3`'ün bulgu verdiği hiçbir sorgu
temize dönmedi, eklenen bulgu 64, ana dalın temiz dediği yerde bulgu 0. 8 test önce kırmızı görüldü; 54 bozma
denemesinin 54'ü yakalandı. Süit commit ağacının temiz kopyasında koşuldu: CI ayarı `5007 passed, 12 skipped`; gerçek
UDF yazıcısı `5018 passed, 1 skipped`; toplanan 5020 = işaretçi; zamanlama, aile, ruff, satır sayacı temiz. Bedeller:
yeni bir yanlış alarm sınıfı (madde zincirinin son numarasının ardından boşlukla iki ya da üç harfli BÜYÜK kısaltma
ve sayı — "TBK 49 TBK 51 HGK 2019/123"; araya virgül konunca temiz); çok atıflı uzun metinde süre artışı (4.000 muaf
atıflı 28.000 karakterlik metinde 618 ms → 1.062 ms; ana dalda 2,3 ms; 204 karakterlik sorguda çağrı başına 53 µs →
55 µs; paylaşımlı makine, tek ölçüm).

**Doğrulama.** ESAS ([04-dogrulama-esas.md](04-dogrulama-esas.md)): E-3 ŞART KAPANDI; push'tan önce esas şartı yok.
GÜVENLİK ([04-dogrulama-guvenlik.md](04-dogrulama-guvenlik.md)): G-1 ŞART KAPANDI; E-3 güvenlik yönü ŞART KAPANDI;
push'tan önce G-17 + G-18 ve G-2 teyidi. GÜVENLİK, ikinci tur ([05-dogrulama-guvenlik.md](05-dogrulama-guvenlik.md)):
G-17 ve G-18 ŞART KAPANDI (225/225, 325/325; on iki doğal cümlenin on ikisi); push'tan önce G-25, G-26 ve bu belgenin
kesinleşmesi. GÜVENLİK, üçüncü tur ([06-dogrulama-guvenlik.md](06-dogrulama-guvenlik.md)): G-25 ŞART KAPANDI (sekiz kurgunun sekizi; 10.080 kurgunun tamamı; bitişik yazım 6.048/6.048; yeniden taramanın açabileceği kaçış arandı, bulunmadı; 1.276.000 kurguda geri adım 0, ana dala göre yeni alarm 0), G-26 ŞART KAPANDI, G-28 ve G-29 kapandı; yeni bulgu yalnız NOT (G-32, G-33, G-34); push'tan önce kalan iki kayıt işi — bu belgenin kesinleşmesi ve kod içermeyen kayıt commit'inin temiz kopyada yeşil olması. ESAS `f9fcbd3`
ve `6013543`'ü ayrıca doğrulamadı (E-10 onun bulgusudur; kapanışını GÜVENLİK ölçtü). USUL fark üzerinde yeniden
doğrulama yapmadı; kapı bulgusu G-26'yı GÜVENLİK USUL'e havale ederek yazdı, orkestra kapattı.

## 6. Avukatın teyidi ve yeni talimatı (2026-12-14)

Orkestra, üyeler onarımları doğrularken avukata üç soru sordu. Yanıtlar avukatın kendi sözleridir:

1. G-2 teyidi sorusuna (dış araca onayla gönderim sizin kararınız mı): **"Artık dış araca gönderimi hafiflet. Onay
   alınması yeterli"**.
2. Vitrin lafzı sorusuna (U-2 için yazılan lafız bu hâliyle girsin mi): **"Bu engeli de kaldıralım"**.
3. Push sorusuna (GÜVENLİK ve ESAS "ŞART KAPANDI" derse dal gönderilsin ve yerel eklenti eşlensin mi): **"Evet, temizse
   gönder"**.

Orkestranın okuması (yorumdur; bağlayıcı olan yukarıdaki sözlerdir):

- **G-2.** Dış araca onayla gönderim avukatın kendi kararıdır; avukat kuralın sahibi olduğunu, daha da
  hafifletilmesini isteyerek ortaya koydu. GÜVENLİK'in bu kayda ilişkin değerlendirmesi: içerik yeterlidir (aranan sahipliği gösterir); bu belge kesinleşip madde 1 aynen kalınca şart kapanır. Teyit yalnız bugünkü ağacı kapsar; yeni talimat uygulanınca ayrı kırmızı test ve ayrı güvenlik doğrulaması ister.
- **Yeni talimat — dış gönderim hafifletilecek.** Avukatın onayı yeterli sayılacak, bayraksız koşudaki katı engel
  kalkacak. Bu bir Layer 0 tasarım değişikliğidir ve bu koşumun commit'lerinde **uygulanmadı**. Onayın kanalı (yalnız
  izin penceresi mi) ve kapsamı (her sürüm için mi, dilekçe başına mı) avukata sorulacak; uygulama önce kırmızı testle
  ve GÜVENLİK doğrulamasıyla ayrı commit olacak. E-1 / G-4 ve G-3 o tasarımla birlikte yeniden ele alınır.
- **U-2.** Avukat lafzı onaylamak yerine kuralın değişmesini istedi. Vitrin ve sözlük bu commit'te ağacın bugünkü
  hâlini anlatır (bayraksız koşuda engel; onaylı yol yalnız izin penceresindeki avukat onayıyla, sürüme bağlı, tek
  kullanımlık); ağaçla çelişen eski cümle ("onay bayrağı yoktur") kalktı. USUL'ün "lafız avukat onayıyla" kaydı bu
  anlamda harfiyen karşılanmadı; kural değişince vitrin onunla birlikte yeniden yazılacak.
- **Push.** Avukatın yanıtı bir şarta bağlıdır: üyelerin doğrulaması. İki üye G-1 ve E-3 için "ŞART KAPANDI" dedi.
  GÜVENLİK ardından iki kez daha push'tan önce şart koştu (G-17 + G-18; sonra G-25 + G-26); ikisi de onarıldı ve
  fark üzerinde ölçüldü (§5). GÜVENLİK ikinci raporunda şunu da yazdı: sonucu koşulsuz temiz değildir (ŞARTLI PUSH),
  "temizse" koşulunun sağlandığına avukat karar verir. Orkestranın okuması: avukata sorulan soru koşulu üyelerin
  "ŞART KAPANDI" demesi olarak tanımlamıştı; push'tan önceki şartların tamamı kapandığında o koşul oluşmuştur.
  Push'tan sonraya bırakılan kalemler (§4) açık kalır ve bu belgeyle avukatın önündedir. GÜVENLİK üçüncü raporunda, iki kayıt işi yerine gelince önerisinin PUSH olduğunu yazdı; ayrıca (şart olarak değil) avukata sunulan özetin açık kalanları adıyla saymasını istedi ve koşulun sağlandığına avukatın karar verdiğini yineledi. O liste §4 ve §7'dedir; orkestranın avukata raporu da onu adıyla sayar.
  USUL'ün kayıt şartlarını orkestra kapattı; USUL fark üzerinde yeniden doğrulama yapmadı.

## 7. Doğrulanamayanlar ve beyan edilen artık sınır

- **Kapının olgunluğu.** Layer 0 plaka muafiyeti bu koşumda üç kez onarıldı (`4623f8f`, `f9fcbd3`, `6013543`);
  doğrulamanın ilk iki turu her seferinde yeni bir kaçış sınıfı buldu. Muafiyet `cbc6ed4` ile geldi (ölçülen yanlış
  alarmı gidermek için) ve ana dalda yoktur: ana dal plaka biçimli her diziyi bulgu sayar. Kalan artığın ve yanlış
  alarm bedelinin birlikte değerlendirilmesi — muafiyetin bu hâliyle kalması, daha da daraltılması ya da tümden
  kaldırılıp yalnız onaylı geçişe bırakılması — avukatın kararıdır.
- **Plaka muafiyetinin artığı (beyanlı).** Kurulu atıf biçimini birebir taşıyan gerçek plaka muaf kalır: madde
  zincirinde il kodu 10–81, sıra numarası 10–1535 ve ardında taşıt sözcüğü yoksa ("madde 34 BK 123 ele geçirildi");
  daire atfında sıra numarası yıl biçimindeyse ("Yargıtay 34 HD 2019"). Ana dal bu dizileri plaka sayar. Bedeli
  ölçülen yanlış alarmdı (2026-12-01: 14 adresin 10'u onaylı geçişle). Kabulü ya da daha da daraltılması avukatın
  kararıdır.
- Linux ve Python 3.12/3.13 (U-4). Canlı oturum davranışı: kanca metinlerinin modele ulaşması, izin penceresi,
  sıkıştırma kancası, yeni kapıların sahada görünmesi; yeni yanlış alarm biçimlerinin saha sıklığı.
- Uçtan uca dış gönderim (dış araç hiç çağrılmadı; halkalar ayrı ayrı ölçüldü). Kancanın bağlam tavanı ve birimi
  platformda ölçülmedi (değer kodun kendi beyanıdır).
- İçtihat künyesi biçimli atıfların gerçekliği ve sabit sürümlü dış paketlerin bütünlüğü (ağ yok).
- Kanca süreleri paylaşımlı makinede alındı; mutlak sayılara hüküm bağlanmadı.
- Uzak deponun durumu yalnız yerel başvurulardan okundu.

## 8. Karar dışı

- Depoya alınıp alınmayacağı avukatın ayrı kararı olan beş izlenmeyen belge commit'lenmedi ve gönderilmez:
  `docs/ISTEM-DENETIMI-2026-12-12.md`, `docs/SAHA-RAPORU-2026-12-07` (iki biçim), `docs/TEK-CAGRI-AILE-PLANI-2026-12-07`
  (iki biçim).
- Yerel eklenti (kurulu kopya) bu koşum sırasında değişmedi; eşitleme push'tan sonra, içerik karşılaştırmasıyla
  doğrulanarak yapılır (N-1).
- `main`'e birleştirme bu kararın konusu değildir.
