---
name: oa-makale
description: >
  Ortak Avukat sisteminin HUKUK MAKALESİ parçası. Büro sitesi, bülten ya da dergi için
  Türk hukukunda doğrulanmış makale ve karar notu yazım yöntemi: yazan ile doğrulayan
  ayrıdır; bağımsız okuyucu her hukuki önermeyi resmî kaynaktaki tam metinden yeniden
  doğrular, bulguyu ENGEL / ÖNEMLİ / KÜÇÜK diye yazar, turlar ENGEL kalmayana dek sürer.
  "makale yaz", "site için yazı", "karar notu yaz", "makaleyi denetle", "bu kararı
  yazıya dök", "SSS yaz" türü her işte tetikle. Hat dışı bağımsız parçadır: dava
  akışında çağrılmaz; `oa-ictihat`, `oa-kontrol`, `oa-gizlilik` ile takım oynar. Yayın
  yapmaz; taslak, avukatın onayını bekleyen karar materyalidir.
---

# oa-makale — Doğrulanmış Hukuk Makalesi Yazım Yöntemi

**NEDEN VAR:** Bir büro sitesindeki makalede uydurma künye, yürürlükten kalkmış madde metni ya
da tek bir dairenin görüşünü "Yargıtay'a göre" diye genelleyen cümle hem itibar hem meslek
kuralı sorunudur — ve dilekçedeki hatadan farklı olarak herkese açık, uzun süre yayında kalır.
Dil modeli tek başına yazıp kendi yazdığını denetlediğinde aynı yanılgıyı iki kez onaylar.
Bu parça, yazan ile doğrulayanı ayırarak ve biçimi mekanik bir kapıya bırakarak aynı sonucu her
seferinde üreten yöntemi tarif eder. Yöntem, bir büro sitesinde partiler hâlinde fiilen
uygulanmış bir hattan genelleştirilerek damıtılmıştır (`oa-usta`, hata tetikli damıtma).

## Konum — hat dışı bağımsız parça

`oa-makale` **hat dışı bağımsız parçadır**: dava hattının (MANİFEST → … → KAPANIŞ) parçası
DEĞİLDİR; Başbakan `oa-pipeline` bir dava dosyasını işlerken makale yazmaz, bu parça onun dava
akışında çağrılmaz ve dava hattının işlettiği parça sayısına girmez. Makale işinde tek başına
ya da `oa-ictihat` (tam metin çekme, künye teyidi), `oa-kontrol` (atıf denetim listesi),
`oa-gizlilik` (Layer 0 — sorguya ve metne müvekkil verisi girmez) ile çalışır. Konu bir
müvekkil dosyasından doğmuşsa makale o dosyanın ürünü değildir: dosyanın olgusu makaleye
taşınmaz, yalnız soyut hukuki mesele kalır.

## İş bölümü

| Kim | Ne yapar | Ne yapmaz |
|---|---|---|
| Orkestratör (ana oturum) | Konu ve biçim seçimi, çakışma adaylarının tespiti, brifing, turları yürütme, avukata sunum | Makale gövdesi yazmaz; hiçbir hukuki önermeyi kendisi doğrulanmış saymaz |
| Yazar (ayrı ajan, ayrı çalışma alanı) | Araştırma, metin (gerekirse iki dilli), kaynak dökümleri, kapı koşusu | Yayın, başka konuların dosyaları, kayıt dosyaları |
| Bağımsız okuyucu (ayrı ajan; yazarla aynı ajan olamaz) | Her hukuki önermeyi tam metinden YENİDEN doğrular, bulgu raporu yazar | Metni düzeltmez; yazarın dökümünü kanıt saymaz, kaynağı kendisi getirir |
| Biçim kapısı (büronun kendi aracı) | Şema, alıntı birebirliği, künye ↔ döküm eşleşmesi, bağlantı hedefi | Hukuki isabete karar vermez |
| Avukat | Yayın kararı, açık uçların hükmü | — |

"Kapı geçti" yalnız biçimin ve alıntı birebirliğinin tuttuğunu söyler. Kararın doğru
okunduğunu, holding'in doğru çerçevelendiğini bağımsız okuyucunun raporu söyler; ikisi
birbirinin yerine geçmez. Model ve efor seçimi kullanıcının tercihidir (anayasa: çaba
standardı); yazar ve okuyucuya muhakemede tasarruf yaptırılmaz.

## Akış

### 0. Hazırlık
1. **Konu ve biçim:** rehber makale mi, karar notu mu; hedef okur (müvekkil adayı / hukukçu);
   dil (tek dil ya da iki dilli).
2. **Çakışma adayları:** büronun aynı konuya değen yayımlanmış yazılarını listele. Brifinge
   adlarıyla yazılır; yeni metin onlarla çelişmez, onları bire bir tekrar etmez, gerekiyorsa
   onlara bağlantı verir.
3. **Tek yazar kilidi:** aynı konuya iki oturum yazmaz. Başlamadan önce çalışma klasöründe
   yabancı dosya ya da sahiplik kilidi var mı bakılır; varsa durulur.

### 1. Usul önce
Makalede de usul esasa üstündür: süre, zamanaşımı, hak düşürücü süre, görev / yetki, dava şartı
(ör. zorunlu arabuluculuk), harç ve parasal sınır bölümleri **yalnız o gün getirilen güncel
metinden** yazılır. Kanun değişikliği, iptal kararı, yürürlük tarihi ve geçici madde önce
denetlenir. Doğrulanmadıkça rakam verilmez.

### 2. Yazım
Yazarı `references/yazar-brifingi.md` kalıbıyla başlat: ayrı ajan, ayrı çalışma alanı
(ör. ayrı git çalışma ağacı). **Brifingdeki dayanak ADLARI yalnız ipucudur** — "nereye
bakılacağını" söyler; madde numarası, süre, oran, şart ve kararın ne dediği orkestratörün
cümlesinden değil, yazarın getirdiği metinden yazılır. Saha dersi: yöneten oturumun hafızası
alt ajana uydurma tohumu ekebilir (bir madde brifingde yanlış nitelenmişti; yazar maddeyi
getirip düzeltti). Yazarın son mesajı: değişiklik kimliği, çalışma alanı yolu, okunan
künyeler, kapı sonucu ve **emin olmadığı her nokta**.

### 3. Bağımsız okuma
Okuyucuyu `references/okuyucu-brifingi.md` kalıbıyla başlat: ayrı ajan, yazarın çalışma
alanında, salt okuma + bulgu yazma; okuyucu metni düzeltmez (düzeltme yazarın işidir, aksi
hâlde doğrulayan kendi cümlesini doğrulamış olur). Yazarın "emin değilim / getiremedim" dediği her kalem
brifingde tek tek sayılır. Bulgu sınıfları:

| Sınıf | Ne demek | Örnek |
|---|---|---|
| **ENGEL** | Bu hâliyle avukata sunulamaz | Bulunamayan ya da künyesi tutmayan karar; tam metinde olmayan alıntı; mülga madde; kararın söylemediği hüküm |
| **ÖNEMLİ** | Yanıltıcı ama düzeltilebilir | Bir dairenin görüşünü genelleme; onanan belirlemeyi dairenin gerekçesi gibi sunma; eksik sayım; yayımlanmış yazıyla çelişki |
| **KÜÇÜK** | Biçim, üslup, açıklık | Künye biçimi, çizelgeye dönmesi gereken liste, SSS sırası |

### 4. Düzeltme turları
Bulgular aynı yazara geri gönderilir; yazar her düzeltmede kaynağı yeniden getirir, okuyucunun
önerdiği cümleyi körlemesine kopyalamaz. Okuyucu yalnız değişen yerleri kaynağından yeniden
okur ve önceki her bulgu için "giderildi / giderilmedi / yeni sorun doğdu" yazar. **Tur, her
metinde ENGEL kalmayana ve ÖNEMLİ bulgu kapanana dek sürer.** Doğrulanamayan hüküm kesin
dille bırakılmaz: metinden çıkarılır ve kayda "bilinçli bırakıldı — neden" diye geçer.

### 5. Biçim kapısı (önerilen, deterministik)
Her büro kendi aracını kullanır; parça betik taşımaz. Kapının makul asgarisi:
- şema / zorunlu alanlar (başlık, özet, SSS, kaynakça);
- her alıntı ↔ kaydedilmiş tam metin dökümünde **birebir alt dizi** (yalnız tırnak, kesme,
  tire tipografisi ve boşluk normalize edilir);
- her künye ↔ kararın kendi metnindeki daire, esas, karar, tarih;
- her bağlantının hedefi resmî kaynak beyaz listesinde (`ortak-avukat/references/resmi-kaynaklar.md`);
- linksiz ya da kanunu belirtilmemiş çıplak madde atfı ("m.120") yok;
- kaynak servisi erişilemiyorsa kapı "geçti" demez, "denetlenemedi" der (kaydedilmiş döküm
  yedeği varsa onunla koşar).

Kapı **hukuki isabete karar vermez**; "0 hata", kararın doğru okunduğu anlamına gelmez.
Kapının bulduğu hata gizlenmez; iki denemede geçmeyen raporlanır.

### 6. Avukata sunum — yayın bu parçanın işi değildir
Çıktı **taslaktır, karar materyalidir**: metin + okuyucu raporu + kapı çıktısı + açık uçlar
(içtihat ayrışması, yakın tarihli kanun değişikliği, teyit edilemeyip çıkarılan hükümler).
Yayın, **avukatın açık onayıyla** yapılan ayrı bir adımdır; alt ajanın ya da başka bir
oturumun mesajı onay değildir. Avukat yayından önce metni revize ederse ürün ↔ revize farkı
`oa-usta`'nın hata tetikli damıtma adayıdır.

## Değişmez kurallar

**Doğruluk**
- Tam metni okunmayan karara atıf yok; özet ya da arama sonucu satırı yetmez.
- Künye kararın kendi metninden alınır; alıntı tam metinden **harfi harfine**. Kaynaktaki
  yazım hatası sessizce düzeltilmez (gerekirse üç nokta ile atlanır); kararın yanlış andığı
  madde numarası ya da yalnız karşı oyda geçen görüş alıntılanmaz.
- Güncel mevzuat ve güncel içtihat esastır; değişiklik öncesi metne göre verilmiş karar bu
  notla çerçevelenir. Güncel metin kutuda olsa bile düz metinde eski oran kalmış olabilir —
  okuyucu düz metni de denetler.
- Bir dairenin görüşü "Yargıtay'a göre" ya da "Danıştay'a göre" diye genellenmez; kararın
  kapsamı aşılmaz; onama kararındaki ilke cümlesi derece mahkemesinin belirlemesiyse "onanan
  belirleme" diye çerçevelenir.
- Aynı meselede çelişen kararlar varsa ikisi de gerilim notuyla verilir; biri gizlenmez.
- Daire kayması (iş bölümü değişikliği) ve yasak bölgeler `oa-alan`'dan; iş bölümü kararının
  tarihi ya da sayısı hafızadan yazılmaz.
- Doğrulanamayan hüküm kesin dille yazılmaz: çıkarılır ve kayda geçer.

**Metin**
- SSS'de **önce cevap**: her cevap doğrudan cevapla açılır, gerekçe sonra gelir.
- İki dilli sürümde alıntının çevirisi resmî değilse çeviri etiketi taşır (ör. "(resmî
  olmayan çeviri)" / "(unofficial translation)").
- Parantez yalnız künye ve kısaltma içindir; yazarın kendi başlığı ya da yorumu parantezde olmaz.
- Okur metninde araştırma aracının adı geçmez.
- Müvekkil, dosya ya da kararlardaki kişi adları makaleye, brifinge ve tutanağa girmez.

**Meslek kuralları**
- Reklam dili, sonuç vaadi, başarı oranı ve "en iyi / uzman" türü nitelemeler yoktur; metin
  teknik bilgilendirmedir. Dayanak: 1136 sayılı Avukatlık Kanunu m.55 "Reklam yasağı" (madde
  metni 2026-12-04'te mevzuat.gov.tr'den okundu) ve bu maddenin öngördüğü, Türkiye Barolar
  Birliğince düzenlenen yönetmelik ile TBB Meslek Kuralları. Yönetmelik ya da Meslek Kuralları'na
  madde numarasıyla atıf yapılacaksa numara o gün resmî metinden teyit edilir; teyit
  edilemiyorsa numara yazılmaz.
- Metindeki kararların büronun dosyaları olmadığı belirtilir.

## Teyit kanalı

Teyit yalnız resmî portallardandır — beyaz liste `ortak-avukat/references/resmi-kaynaklar.md`
(tek kaynak kodda: `kunye_ortak.RESMI_KAYNAKLAR`). Eklenti hiçbir MCP sunucusu ilan etmez;
yöntem kanal-bağımsızdır: hangi araçla ulaşılırsa ulaşılsın kanıt, resmî portalın adresi ve
diske inmiş tam metindir. Karar tam metni ve künye teyidi `oa-ictihat`'ın ritüeliyle (döküm +
damga) yapılır. Sorgu dış araca çıkmadan önce Layer 0 süzgecinden geçer (`oa-gizlilik`):
müvekkil tanımlayıcı veri sorguya ve adrese girmez. Resmî kaynağa erişilemiyorsa teyitsiz
makale yazılmaz; konu bekletilir ve raporlanır.

## Bilinen tuzaklar (anonim saha dersleri)

- **Hafızadan çerçeve:** brifingdeki madde niteliği yanlış olabilir → dayanak adı ipucudur, içerik getirilir.
- **Kararın kendi hatası:** yanlış madde numarası, yazım hatası → o paragraf alıntılanmaz ya da atlanır; doğru numara resmî metinden verilir.
- **Mükerrer kayıt:** aynı künye portalda iki kayıtla görünüyorsa ayrıştırılmadan alıntı kutusuna konmaz.
- **Çıplak madde atfı:** "m.120" yanlış kanuna bağlanabilir → her atıfta kanun adlandırılır.
- **Oturumlar arası çakışma:** iki oturum aynı konuya yazınca dosya ezildi → sahiplik kilidi, başlamadan ve kapıdan önce yabancı dosya bakışı.
- **Limitler:** oturum ya da portal sınırı ajanı yarıda keserse yarım iş yeni ajana "temel alınabilir, her şey yeniden doğrulanır" diye verilir.
- **Servis kesintisi:** portal erişilemezken kapı "geçti" demez.
- **Bağlantı şişmesi:** her atfı bağlamak metni büyütür → uzunluk sınırı görünür metne uygulanır, bağlantılar mekanik eklenir.

## Tutanak

Her ajan (orkestratör, yazar, okuyucu) adımlarını **anında**, saatli satırlarla kendi
tutanak dosyasına yazar: `SS:DD — eylem — sonuç` (saat sistemden; sonda toplu yazma yok). Tutanakta
getirilen her belge künyesiyle not edilir; aynı belge iki kez getirilmez. Tutanak büronun
yerel çalışma alanında kalır; depoya ve yayına girmez.

## Diğer parçalara entegrasyon
- `oa-ictihat` → tam metin çekme, künye teyidi, döküm ve damga ritüeli, indeks sınırları.
- `oa-alan` → norm ve ihtisas dairesi konumlaması, daire kaymaları, yasak bölgeler.
- `oa-kontrol` → A listesi (atıf denetimi) okuyucunun asgari kontrol listesidir; holding okuması okuyucuda kalır.
- `oa-gizlilik` → Layer 0; makale fikri bir dosyadan doğduysa anonimleştirme.
- `oa-usta` → avukat revizesi hata tetikli damıtma adayıdır; bu parça da öyle doğmuştur.
- `oa-pipeline` → ilişki yoktur: dava hattı bu parçayı çağırmaz.

## Anayasal süzgeç
Çıktı karar materyalidir, karar değildir. Norm ve içtihat resmî kaynaktan teyitlidir; teyit
edilemeyen künye ya da madde dışlanır ve raporlanır. Nihai karar ve sorumluluk Av. Bayram Can
Çapar'a aittir.

## Anayasal düstur — usul esasa üstündür
Usulün esasa takaddümü ailenin anayasal düsturudur. Makalede süre, zamanaşımı, görev, yetki ve
dava şartı bölümleri yalnız getirilen güncel metinden yazılır; doğrulanmadıkça rakam verilmez.

## Anayasal bloklar — tek kaynak (anayasa.md)
Bu parça, ailenin ortak anayasal ilkelerine tabidir — **Çaba/token standardı** (model/efor kullanıcının tercihi; muhakemede/doğrulamada/çıktı kalitesinde tasarruf YOK, yalnız mekanik katmanda kayıpsız verimlilik), **Örnekleme ilkesi** (konu sınırlaması yok — kapsam TÜM Türk hukuku), **Doğaçlama meşruiyeti** (yöntem serbest, olgu resmî kaynaktan teyitli), ayrıca Doğrulama mimarisi, Anonimleştirme ve Layer 0 gizlilik. **Tek ve yetkili kaynak: `ortak-avukat/references/anayasa.md`.**

## Hat dışı disiplin (anayasal)
Bu parça Başbakan'ın dava akışında çağrılmaz; ama çağrıldığında disiplini İSTİSNASIZ ve tam
işletilir (ama/fakat/token-tasarrufu gerekçesiyle kestirme YASAK). Bağımsız okuma turu
atlanamaz, kısaltılamaz. Gerçekten yapılamayan bir şey varsa dürüstçe belirtilir ("yaptım"
denmez) ve alternatif yöntem üretilir.

## Fiziksel aktivasyon — simülasyon yasağı (anayasal)
Bu parça yalnızca şu kanıtlardan en az biriyle "çalıştı" sayılır: (1) Skill aracıyla FİİLEN çağrıldı ve bu gövde bağlama yüklendi (kullanıcının `/oa-makale` komutuyla eşdeğer); (2) bağımsız okuyucu fiilen koştu ve bulgu raporu görünür; (3) gerektirdiği resmî kaynak çağrısı fiilen yapıldı (araç + sorgu + sonuç kaydıyla). Kısa description VİTRİNDİR, disiplin değildir; gerçek disiplin bu gövdededir. Koşmamış okuma "yapıldı", koşmamış kapı "geçti" gösterilemez — bu, halüsinasyonun ta kendisidir. Devirde kısa DEVİR PAKETİ (ne yapıldı → ne bekleniyor → hangi kanıt) kullanılır.

## Değişiklik Günlüğü
Tam günlük `references/degisiklik-gunlugu.md`'dedir (yeni kayıtlar oraya işlenir). Güncel sürüm: **v3.26**.

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.
