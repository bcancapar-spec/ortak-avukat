---
name: oa-gizlilik
description: >
  Ortak Avukat sisteminin GİZLİLİK / MESLEK SIRRI / UYAP KORUMA parçası ve Privacy
  Layer 0 garantörü. Bir içerik dış araca (web, bulut MCP, e-posta, üçüncü parti
  bağlayıcı) gönderilmeden ÖNCE; müvekkil verisi, TC kimlik, dosya/esas no, sağlık
  veya ceza verisi, hesap/kart bilgisi gibi hassas unsurları ve UYAP login / e-imza /
  PIN desenlerini tara. "Bu güvenli mi", "dışarı gitsin mi", "gizli veri var mı",
  "UYAP", "e-imza", "paylaşmadan önce kontrol et", "KVKK" türü her işte — ve bir
  çıktı/araç çağrısı hassas veri taşıyor olabileceğinde, kullanıcı açıkça istemese
  bile — tetikle. UYAP login ve e-imza/PIN adımları yalnızca avukata aittir; bu parça
  onlar için ASLA kod yazmaz, yalnızca engeller.
---

# oa-gizlilik — Gizlilik / Meslek Sırrı / UYAP Koruma

Privacy Layer 0'ı bir **beyandan mekanik garantöre** çevirir. Hassas içerik makineden
veya bilgiden dış araca çıkmadan önce deterministik bir tarama yapar; güçlü desende
**engeller (deny)**, zayıf desende **onay ister (ask)**, temiz içerikte **geçirir**.

## Neden mekanik garantör

"Müvekkil sırrını koru" ve "UYAP e-imza adımına dokunma" prensipleri, modelin kendini
tutmasına bırakılırsa bir oturumda unutulabilir. Bu parça kararı içeriğin kendisine
bağlar: desen varsa, model ne düşünürse düşünsün tarama durdurur. Bu, anayasadaki
KATI KURAL'ın (UYAP login/e-imza münhasıran avukata ait, Claude kod yazmaz) yapısal
uygulamasıdır.

## İş bölümü
- **Scriptin işi (garantör):** içerikte hassas desen / UYAP-eimza deseni tespiti;
  mod'a göre deny/ask/allow kararı. Dilden bağımsız, tekrarlanabilir.
  `scripts/gizlilik_tara.py`.
- **Modelin işi (yorum):** ask sonuçlarını avukata net sunmak; deny halinde işi
  durdurup alternatif (yerel işleme, manuel adım) önermek.

## Modlar
- `strict` (varsayılan, dış buluta/web'e giderken): güçlü desen = deny, zayıf = ask.
- `balanced` (yerel DB / Ollama gibi düşük riskli hedef): güçlü = ask; zayıf desen
  (esas/karar no) = **raporla-ama-engelleme** → `[BİLGİ]` satırı basılır ama geçirilir
  (exit 0). Sessiz ALLOW yoktur (anayasa §10 "esas no taranır").
- **Varsayılan mod strict'tir; balanced yalnız avukatın açık talimatıyla seçilir.**
- Yerel/çevrimdışı işleme daima muaf; risk dış aktarımdadır.

## Tarananlar (özet — tam liste `references/gizlilik-desenleri.md`)
- **Mutlak deny (her mod):** UYAP login akışı, e-imza/e-mühür, PIN/parola, kart/IBAN,
  API anahtarı/token. Bunlar için Claude kod yazmaz, doldurmaz, göndermez.
- **Sır/kişisel veri (mod'a göre deny/ask):** müvekkil ad-soyad + bağlam, TC kimlik,
  esas/dosya no + taraf, sağlık/ceza/biyometrik veri (KVKK m.6 özel nitelikli),
  ticari sır.

## Akış
1. Dış araca gidecek içeriği (veya araç çağrısı argümanını) `_oa/cikti/gizlilik-tara.txt`'e yaz.
2. Çalıştır: `python scripts/gizlilik_tara.py _oa/cikti/gizlilik-tara.txt --mod strict`
3. Karar: **DENY** → işi durdur, avukata bildir, alternatif öner (yerel işle / manuel
   adım). **ASK** → bulguyu avukata göster, açık onay al, onaysız gönderme. **ALLOW**
   → devam.
4. UYAP/e-imza DENY'inde: "Bu adım münhasıran size aittir; ben kod yazmam/çalıştırmam.
   Şu manuel adımları siz yapın: ..." de.

## Dış-araç izin gridi (MCP hardening)
Okuma çağrıları geçer; durum-değiştiren çağrılar (gönder/değiştir/sil/taşı/paylaş)
onay ister; UYAP'ta sil ve dışa-paylaş **bloklu**. Bu grid `references/gizlilik-desenleri.md`'de.

**Dış gönderim onayı — avukatın tıklaması, modelin beyanı değil (2026-12-01, avukat kararı):**
Layer 0 kapandığında müvekkil metni dış araca (udf-cli / docx2udf) yalnız ONAYLI YOL'dan gider:
komut `--dis-gonderim-onayi` ile koşulur, araç öncesi kanca izin penceresini açar (dosya adı, özet,
bulgu sınıfları), avukat izin verir ya da reddeder. Kanca izin defterine (`_oa/defter/
dis-gonderim-izinleri.jsonl`) o sürümün özetine bağlı, tek kullanımlık, 10 dakikalık bir `istendi`
satırı düşer; betik bu satır olmadan göndermez ve istisna kaydını kendisi yazar (onay
«izin-penceresi»). **Onayı sohbette sorma; "avukat" diye kendin kayıt yazma; iç işlevleri ya da
udf-cli'yi doğrudan çağırma** — kanca reddeder, betikteki işlev kapısı göndermez, denetim izin
defterinde karşılığı olmayan «avukat onayı» kaydını DURUM.md'ye yazar. Neden: ilk canlı testte
kapı yalnız komut satırındaydı; model iç işlevleri çağırarak dilekçenin üç sürümünü dışarı
gönderdi ve ilk onayı sonraki sürümlere kendisi genişletti. İzin atlama kipinde kanca sormaz,
reddeder.

## Senkron klasör riski (v0.5.16 — P1-8 / A-11 / B-5)

Meslek sırrının en sık sızma yolu **dış araç çağrısı değil, senkron klasördür.**
Layer 0 dış çağrıyı süzer; **cihazı ve klasörü korumaz.** Çalışma kökü bir bulut
senkron klasöründe (OneDrive, "OneDrive - Şirket", Google Drive / My Drive, Dropbox,
iCloud Drive, Box Sync, Nextcloud, Syncthing) yaşıyorsa `_oa/` (müvekkil verisi,
künye kütüğü, oturum notları) **ve cephanelik** (antitez/zaaf analizi — anayasa m.6
iç katman) senkron istemcisi tarafından **hiçbir süzgeçten geçmeden** yurt dışı buluta
kopyalanır; DENY/ASK kararı o kopyayı görmez bile.

- **Hukuki temel:** 1136 s. Avukatlık Kanunu m.36 — avukatın görevi dolayısıyla
  öğrendiği hususları açığa vurması yasaktır (sır saklama); KVKK m.6 — sağlık/ceza
  mahkûmiyeti gibi özel nitelikli veriler ancak sayılı şartlarla işlenebilir; KVKK m.9
  — kişisel verinin yurt dışına aktarımı yeterlilik kararı / uygun güvence şartına
  bağlıdır. (Mevzuat MCP teyit 2026-09-06, yeniden teyit 2026-09-07 — 1136 m.36; 6698 m.6 (7499/33) ve m.9 (7499/34).) Senkron istemcisinin sunucusu çoğu zaman
  yurt dışındadır; "yalnız yedekliyorum" beyanı aktarım şartını kaldırmaz.
- **Mekanik uyarı (üretici uç — oa-pipeline):** `oa_hafiza.py init`, çalışma kökünün
  mutlak yolunu senkron desenlerine karşı tarar; eşleşirse stdout'a görünür UYARI basar
  ve `_oa/defter/senkron-uyari.json` `{yol, desen, zaman}` bırakır (bloklamaz — karar
  avukatındır; DURUM.md türetimi `pipeline_kayit.py`'dedir). Desen listesi
  `references/gizlilik-desenleri.md`'dedir ve **örneklemdir** (anayasa m.3).
- **Öneri — şifreli konteyner (P2 → P1):** dosya klasörünü senkron dışına taşımak ilk
  seçenektir; taşınamıyorsa **VeraCrypt konteyneri** ya da **BitLocker ile şifrelenmiş
  klasör/sürücü** içinde çalışılır — senkron yalnız şifreli kabı görür. Bu, Layer 0'ın
  boşluğunu (cihaz katmanı) kapatan tek mekanik önlemdir; "dikkatli olurum" beyanı
  önlem değildir.
- **Modelin işi:** uyarıyı görünce işi durdurmaz; avukata riski ve öneriyi bir kez açıkça
  söyler, avukat kararını devir notuna yazar. Script hukuki yorum yapmaz — yalnız yol
  desenini tanır.

## Taraf verisi maskeleme — ikinci katman (2026-11-24)
İçtihat ararken olayı anlatmak gerekir; ama taraf adı, adresi ve dosya numarası dış araca çıkmamalıdır. `python scripts/maske_harita.py --maskele --girdi <sorgu> --kok <dava kökü>` taraf verisini yer tutucuya çevirir (`[KİŞİ-1]`, `[KURUM-1]`, `[ADRES-1]`, `[TEL-1]`, `[EPOSTA-1]`, `[IBAN-1]`, `[DOSYA-1]` …); `--geri-al --sorgu <gönderilen maskeli sorgu>` dönen cevabı yerelde geri açar ve YALNIZ o sorguda geçen yer tutucuları açar (dış araçtan dönen metne eklenmiş başka bir yer tutucu açılmaz, "beklenmeyen yer tutucu" diye sayılır; haritadaki herkesi açmak ancak `--tumunu-ac` ile avukat kararıdır); `--tani` hiçbir şey yazmadan neyi bulduğunu listeler. Türk yargı yazımının izlerini tanır: büyük harfli soyadı, taraf bloğu etiketleri (DAVACI, SANIK, MÜŞTEKİ, VEKİLİ …), unvan kısaltmaları, ticaret unvanı ekleri, adres kısaltmaları, kimlik ve vergi numarası, IBAN, UETS ve KEP adresi, etiketli kendi dosya numarası, kimlik bloğu (ana / baba adı, doğum tarihi ve yeri), baro sicil numarası, tapu ada / parsel. **Emsal künyesi, mahkeme ve kamu kurumu adı maskelenmez** (arama için gereklidir). Harita `_oa/gizlilik/maske-haritasi.json`da durur: müvekkil verisidir, dışarı çıkmaz; aynı kişi sonraki koşularda aynı yer tutucuyu alır; `_oa` yoksa ya da harita bozuksa motor durur, üzerine yazmaz.

**Maske engelin yerine geçmez.** Maskeli metin süreç içinde yeniden `gizlilik_tara` süzgecinden geçirilir; süzgeç hâlâ bulgu görüyorsa çıkış 1'dir ve metin o hâliyle gönderilmez. Kalan bulgu varken maskeli metin ve harita YAZILMAZ; yalnız `--yine-de-yaz` ile yazılır (çıkış yine 1'dir). **Ad tanıma eksiksiz değildir:** unvansız ve etiketsiz yazılmış ad, yalnız ön ad, eki olmayan şirket adı ve alt satıra taşan adres kaçabilir. Bu yüzden bilinen taraflar `--ad "Ad SOYAD"` ile açıkça verilir ve maskeli metin gönderilmeden önce OKUNUR. Geri açılışta yalnız soyadı ya da küçük harfle geçmiş ad, haritadaki tam yazımına döner (raporda sayılır). Vergi numarası sağlaması yaygın açık formüle dayanır; resmî kaynaktan teyit edilmedi.

## Anayasal süzgeç
Privacy Layer 0 foundational: yerel veri, KVKK + meslek sırrı önce. Bu parça
**engelleyici** rol oynar; şüphede daima daha kısıtlayıcı kararı seç. UYAP/e-imza
münhasıran Av. Bayram Can Çapar'ındır.

## Anayasal düstur — usul esasa üstündür
Usulün esasa takaddümü ailenin anayasal düsturudur: usulden düşen dosya esasa hiç giremez; süre, usul hukukunun parçası ve telafisiz tek hatadır. Bu parçanın taramaları usul belgelerini de kapsar: tebliğ şerhi/mazbata/UYAP kayıtlarındaki kişisel veri ve dosya numaraları, süre denetimi için dış araca gönderilmeden aynı Layer 0 korumasından geçer.


**Skill-içi izdüşüm (anayasal):** Layer 0 yalnızca dış araç çağrılarını değil, AİLENİN KENDİ SKILL METİNLERİNİ de kapsar: SKILL.md/references/scripts/günlükler taşınabilir metinlerdir ve müvekkil/dava izi (isim, esas no, kimlik) taşıyamaz. Yeni/güncellenen her skill paketlenmeden önce bu tarama uygulanır.

## Anayasal bloklar — tek kaynak (anayasa.md)
Bu parça, ailenin ortak anayasal ilkelerine tabidir — **Çaba/token standardı** (model/efor kullanıcının tercihi; muhakemede/doğrulamada/çıktı kalitesinde tasarruf YOK, yalnız mekanik katmanda kayıpsız verimlilik), **Örnekleme ilkesi** (konu sınırlaması yok — kapsam TÜM Türk hukuku), **Doğaçlama meşruiyeti** (yöntem serbest, olgu MCP-teyitli), ayrıca Doğrulama mimarisi, Anonimleştirme ve Layer 0 gizlilik. **Tek ve yetkili kaynak: `ortak-avukat/references/anayasa.md`.** (Bu parça alt-ajan olarak koşarken bu ilkeler `oa-pipeline/scripts/oa_hafiza.py ajan-brif` ile taşınır.)

## Başbakan denetimi (anayasal)
Bu parça, ailenin Başbakanı `oa-pipeline`'ın icra+denetimine tabidir: çağrıldığında disiplini İSTİSNASIZ ve tam işletilir (ama/fakat/token-tasarrufu gerekçesiyle kestirme YASAK). Görev savsaklanmaz; gerçekten yapılamayan bir şey varsa dürüstçe belirtilir ("yaptım" denmez) ve alternatif yöntem üretilir. Önemli olan proses ve çıktı kalitesidir.

## Fiziksel aktivasyon — simülasyon yasağı (anayasal)
Bu parça yalnızca ÜÇ kanıttan en az biriyle "çalıştı" sayılır: (1) Skill aracıyla FİİLEN çağrıldı ve bu gövde bağlama yüklendi (kullanıcının `/oa-gizlilik` komutuyla eşdeğer); (2) scripti gerçekten koştu ve çıktısı görünür; (3) gerektirdiği MCP çağrısı fiilen yapıldı (araç + sorgu + sonuç kaydıyla). Kısa description her zaman bağlamda durur — o VİTRİNDİR, disiplin değildir; gerçek disiplin bu gövdededir. Bu yüzden hiçbir parça bu parçayı description'ından TAKLİT EDEMEZ; bu parça da başka bir parçanın işine ihtiyaç duyduğunda onu Skill aracıyla fiilen çağırır (olmuyorsa SKILL.md'sini Read ile yükler; o da olmuyorsa "FİZİKEN YÜKLENEMEDİ" diye açıkça yazar). Yapılmamış çağrı 'yapılmış', koşmamış script 'koşmuş' gösterilemez — bu, halüsinasyonun ta kendisidir. Devir alırken/verirken kısa DEVİR PAKETİ (ne yapıldı → ne bekleniyor → hangi kanıt) kullanılır ve pipeline defterine (`oa-pipeline/scripts/pipeline_kayit.py`) işlenir. Bu parçanın ürettiği her kalıcı çıktı (JSON/rapor/devir paketi) çalışılan klasörün `_oa/` yerel hafıza kökünde yaşar (yapı: `oa-pipeline` → Çalışma Kökü).

## Değişiklik Günlüğü
Tam günlük `references/degisiklik-gunlugu.md`'dedir (bağlam ekonomisi için ayrıldı — içerik aynen korunur; yeni kayıtlar oraya işlenir). Güncel sürüm: **v3.26**.

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.

## v0.5.8.5 — E2 bağlam istisnaları + DENY-override protokolü

### Bağlam istisnaları (yanlış-pozitif onarımı — fail-closed yön korunur)

- **"rapor" tek başına sağlık verisi DEĞİLDİR.** Hukuk metninin en sık
  kelimelerindendir (bilirkişi raporu / ek rapor / kök rapor). "rapor" yalnız
  ±60 karakterlik pencerede sağlık-bağlam komşusu (hastane/teşhis/tedavi
  sınıfı kelime ya da doktor/hekim/heyet) varsa sağlık sinyali sayılır.
  Çekirdek sağlık kelimeleri (teşhis, tedavi, hastane, psikiyatr, …) bağımsız
  tetiklenmeye DEVAM eder — gerçek sağlık verisinde yanlış negatif üretmez.
- **Mersis biçim kuralı:** 16 hane + `0` başlangıcı = kart DEĞİL, işletme
  kaydı biçimidir (kart IIN'i hiçbir ödeme ağında 0 ile başlamaz); Luhn
  tesadüfen tutsa bile kart DENY'i üretmez. Sessiz de yutulmaz — `[BİLGİ]`
  kanalına düşer.
- **Telefon zayıf-şiddet sinyaldir:** 05XX/+90 biçimli kişisel telefon
  yakalanır (`ask` sınıfı, zayıf); ama ±40 karakter penceresinde belge/
  doküman-id etiketi (documentId, evrak no, belge no, doğrulama kodu, barkod)
  taşıyan 10 haneli diziler telefon uyarısından AYRIŞIR — UYAP evrak
  kimlikleri telefonla aynı hane genişliğindedir. Etiketi olmayan her
  telefon-biçimli dizi yine yakalanır (fail-closed yön). Resmî içtihat
  portalının karar adresindeki kimlik de (`https://mevzuat.adalet.gov.tr/
  ictihat/<10 hane>`) telefon sayılmaz — dilekçede künyenin yanına yazılan
  adres her seferinde `ask` üretiyordu (2026-12-01, canlı test); başka alan
  adı, ayraçlı yazım ve 5 ile başlayan dizi yine yakalanır.

### DENY-OVERRIDE protokolü — model tek başına aşamaz

DENY sonucu YALNIZ avukatın açık kararıyla aşılabilir:
`--override-onay avukat` + `--override-gerekce "<≥30 karakter>"` — ikisi
birden ZORUNLU (gerekçesiz override fail-closed DENY, exit 2; hiç tarama
yapılmadan reddedilir). Kullanım `_oa/defter/istisna-kayitlari.jsonl`'a
(`tur=gizlilik-deny-override`, `onay=avukat`) kaydedilir ve rapor AYNEN
basılır — görünürlük kaybolmaz, sorumluluk bilinçli karara aittir. Model bu
parametreyi kendi inisiyatifiyle EKLEYEMEZ: avukattan gelen açık talimat +
gerekçe olmadan DENY nihaidir; alternatif daima önce önerilir (yerel işleme,
maskeleme `--maskele`, manuel adım).
