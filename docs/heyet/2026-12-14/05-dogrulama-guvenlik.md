# İkinci doğrulama — GÜVENLİK ve GİZLİLİK üyesi — 2026-12-14 (fark `4623f8f..f9fcbd3`)

**Dal:** `guncelleme/0.6.0-promptlar` · **Doğrulanan HEAD:** `f9fcbd3` (tek commit; 7 dosya, +239/−26) ·
**Kapsam:** yalnız bu fark; bütün yeniden denetlenmedi · **Push:** yapılmadı. Önceki raporlarım:
[03-guvenlik.md](03-guvenlik.md), [04-dogrulama-guvenlik.md](04-dogrulama-guvenlik.md). Bu belge karar değildir;
karar materyalidir. Commit'in ve orkestranın beyanları beyan sayıldı, ağaçta ölçüldü.

## Özet

- **Şart 1 (G-17, G-18): ŞART KAPANDI.** Kuyruktan eşleşen öncül kapandı (225/225, 325/325). Gündelik eşsesli
  öncül, küçük harfli kısaltma ve bitişik olmayan taşıt sözcüğü kapandı (12/12). Kalan artık beyanlıdır (§3).
- **Şart 2 (G-2 teyidi): bugün KAPANMADI; içerik yeterli, kayıt taslak.** Ayrıntı §7.
- **Yeni bulgular:** UYARI G-25 (yutma kaçışı; farkla gelmedi, dalda baştan beri var, beyansız), UYARI G-26
  (kapı: temiz kopyada tam süit bir kırmızı); NOT G-27, G-28, G-29, G-30, G-31.
- **Öneri: ŞARTLI PUSH.** Push'tan ÖNCE üç şart: G-25, G-26, KARAR.md'nin kesinleşmesi (§8).
- Fark kanca, ilan, CI ve gizlilik dosyalarına dokunmuyor; yeni içe aktarma yok; eklenen satırlarda sır deseni 0.

## 1. Düzenek

Geçici çalışma kopyası depo dışında, `f9fcbd3`'te (ayrık HEAD); iş bitince kaldırıldı. Tarayıcının dört sürümü
yan yana yüklendi: ana dal, `b6264a3`, `4623f8f`, `f9fcbd3`. Python 3.14.8, Windows; süit CI ayarıyla
(`OA_TEST_UDF_YAZICI=0`). Ağ yok; dış araç çağrısı yok; yalnız sentetik veri. Ölçülen işlev kayıt kapısıdır
(`_layer0_sorgu_tara`, `oa_hafiza.py:1055`); plaka kuralı `:1070`, muafiyet `:944-981`. Satır numaraları
`f9fcbd3`'e göredir. Aşağıdaki üçlü sayılar hep şu sıradadır: ana dal · `4623f8f` · `f9fcbd3`.

## 2. Şart 1 — G-17 ve G-18

### 2.1 G-17 (öncül sözcüğün kuyruğundan eşleşiyordu) — KAPANDI

- Kendi kurgum (dokuz sözcük × 25 harf grubu = 225): plaka bulgusu 225 · 0 · 225.
- Geniş kurgu (on üç sözcük × 25 = 325): 325 · 0 · 325. Orkestranın "25 → 325" beyanı yönüyle örtüşüyor;
  benim sözcük kümemde önceki değer 0'dır.
- Kilit: sol sınırı kaldıran bozma denemem yakalandı (`3 failed, 160 passed`). Yer: `oa_hafiza.py:906`.

### 2.2 G-18 (gündelik eşsesli öncül, küçük harf, bitişik olmayan taşıt sözcüğü) — KAPANDI

- 12 doğal cümlem (daire harfli, dört haneli sıra numaralı plaka): 12 · 0 · 12.
- Olağan yazım (plaka ya da taşıt sözcüğü bitişik), 12 cümle: 12 · 12 · 12.
- Izgaram (43 eski öncül × 27 harf grubu × 14 kuyruk = 16.254): 16.254 · 8.729 · küçük harfli öncülle 15.918,
  BÜYÜK harfli öncülle 14.798. Sıra numarası yıl biçimindeyken: 16.218 ve 16.086.
- Orkestranın ızgarası (3.105): "plakalı araç" kuyruğuyla 3.105 · 3.105 · 3.105; kuyruksuz 3.105 · 2.030 · 3.021
  (muaf 84 = altı madde sözcüğü × 14 kanun harf grubu); BÜYÜK harfli öncülle kuyruksuz 2.741.
- İlk rapordaki altı biçim: 6 · 6 · 6. 25 kısaltma × gündelik öncül × dört kuyruk (300): 300 · 300 · 300.
- G-19'un ayraçları (uzun tire, tırnak türleri, köşeli ayraç, alt çizgi, sıfır genişlikli boşluk, yön işareti)
  artık atlanıyor: 75 kuyruk × dört kurulu dizi; yeni kaçış 0, kapanan 37'şer.

Kalan muafiyet yalnız iki kurulu biçimdedir ve beyan edilmiştir (§3).

### 2.3 Tekdüzelik (`4623f8f`'te bulgu, `f9fcbd3`'te temiz)

- Yapılı, daire biçimi (42.240 kurgu): ihlal 0; kapanan 28.322.
- Yapılı, madde biçimi (44.528 kurgu): ihlal 192; kapanan 21.870. İhlallerin tamamı tek öncüldendir (G-28).
- Rastgele (200.000 kurgu, sabit tohum): ihlal 121, tamamı aynı öncülden. Ters yönde 73.569 kurgu temizden
  bulguya döndü. Ana dalda temiz olup `f9fcbd3`'te bulgu veren: 0 (ana dala göre yeni alarm yok).
- Ana dalda bulgu olup temiz kalan: `4623f8f`'te 79.407, `f9fcbd3`'te 5.959. Bu oranlar kurgu üretecimin
  ağırlığını yansıtır; saha sıklığı değildir.

### 2.4 Yeni kodun kendi kaçışları — aranan ve bulunmayan

- Büyük harf şartı: küçük ve baş harfi büyük yazılmış kısaltma öncülü muaf etmiyor. İyelik ekli, noktalı
  yazılmış, rakama ya da tireye bitişik kısaltma muaf etmiyor.
- 1535 sınırı: 1535 muaf, 1536 bulgu; sıfırla başlayan sayı bulgu. İl kodu 01–09 bulgu.
- Yıl biçimi: 1900–2099 dışı (1899, 2100), beş hane, 32 ve üstü gün muaf değil.
- Köprü zinciri: altı köprü sözcüğünün ardındaki taşıt sözcüğü muafiyeti kaldırıyor; zincir çok adımlı.
- Ana dala göre yeni kaçış sınıfı bu farkla AÇILMADI. Farkın dışında, dalda baştan beri duran bir sınıf
  buldum: G-25.

## 3. Beyan edilen artık sınır ↔ ölçüm (`CHANGELOG.md:348-356`)

Beyan: kurulu biçimi taşıyan gerçek plaka muaf kalır — madde zincirinde il kodu 10–81, sıra numarası 10–1535 ve
ardında taşıt sözcüğü yoksa; daire atfında sıra numarası yıl biçimindeyse. Ardıl bakışı araya giren sayıyı
atlamaz, listede olmayan taşıt adını ve öndeki plaka sözcüğünü görmez.

Ölçüm bu beyanla ÖRTÜŞÜYOR:

- Kanun harfli plaka (14 harf grubu), sayı 10–1535, öncül madde sözcüğü ya da BÜYÜK harfli kanun kısaltması,
  ardında taşıt sözcüğü yok: muaf. 12 doğal cümlemde 5'i muaf (öncül "madde" iki kez, metre kısaltmasıyla aynı
  yazılan "m" bir kez, BÜYÜK harfli kanun kısaltması iki kez). Aynı cümleler 1536 ile 12/12 bulgu.
- Daire harfli plaka, sıra numarası 1900–2099, öncül yüksek merci adı ya da BÜYÜK harfli merci kısaltması: muaf.
  12 cümlemde 1'i muaf.
- Izgarada muaf kalan: küçük harfli öncülle 336, BÜYÜK harfli öncülle 1.456 (16.254 içinde).

Düzey: **NOT** (G-27). Gerekçe: beyanlı, testli, kasıtlı; ilk rapordaki G-12 ölçütüyle aynı. Zaman: push'tan
sonra olabilir. Beyanın 8.850 kurguluk ızgarası yeniden üretilmedi (kurgu kümesi commit'te yok); kendi
ızgaralarım aynı yönü gösteriyor.

Beyanla ÖRTÜŞMEYEN tek sınıf G-25'tir: plaka kurulu biçimi taşımıyor, ardında taşıt sözcüğü var, yine geçiyor.

## 4. Yeni bulgular

**G-25 · UYARI · `oa_hafiza.py:1070` (çakışmasız tarama), `:966-970` (madde zinciri kolu), `:735` — muaf madde
zinciri, ardından gelen gerçek plakanın il kodunu "madde numarası" diye tüketiyor; plaka hiç sınanmıyor.**
Biçim: madde sözcüğü ya da BÜYÜK harfli kanun kısaltması + iki haneli sayı + kanun kısaltması + plaka. Örnek
(sentetik): "değer kaybı m. 49 TBK 34 ABC 123 plakalı araç". Tarayıcı "49 TBK 34"ü muaf atıf sayar; tarama
"34"ün ardından sürer; "34 ABC 123" bir daha eşleşmez. Harf grubu çakışması GEREKMEZ; "plakalı araç" kuyruğu
yardım etmez (ardıl bakışı plaka harflerini görür).
Ölçüm: sekiz kurgu, plaka bulgusu ana dal 8 · `b6264a3` 0 · `4623f8f` 0 · `f9fcbd3` 0. Izgara (altı öncül × beş
madde numarası × 14 kanun kısaltması × altı plaka × dört kuyruk = 10.080): 10.080 · 0 · 0 · 1.680. Madde numarası
10–81 arası her değerde işliyor (72 değer); plakanın il kodu 10–81 ise geçiyor, 01–09 ise yakalanıyor (bu farkın
katkısı: 1.680). Araya virgül, tire ya da sözcük girerse yakalanıyor; olağan sıra ("TBK 49" + plaka) yakalanıyor.
Daire kolunda yutma yok.
Kaynağı: bu fark değil. Muafiyetin geldiği commit'ten (`cbc6ed4`) beri var: tarayıcı o commit'ten `b6264a3`'e
dek değişmedi ve orada ölçüldü. İlk iki raporumda görmedim; kayda geçsin.
Beyan edilmemiş (`CHANGELOG.md:348-356`'da yok). Türü G-1, G-17 ve G-18 ile aynı: ana dala göre beyansız gevşeme.
Sıklık: dar (kanun kısaltmasının madde numarasından SONRA yazıldığı atıf sırası plakaya bitişik olmalı); saha
sıklığı ölçülmedi.
Deneme onarımı (depo dışı kopya; tek döngü): muaf eşleşmeden sonra tarama, eşleşmenin sondaki sayısından
yeniden başlar. Sonuç: 8/8 ve 10.080/10.080 bulgu; test dosyası `163 passed`; 82 meşru kurgumda değişiklik yok
(59 → 59); 200.000 rastgele kurguda 3.871'i temizden bulguya döndü, ters yönde 0.
Zaman: **push'tan ÖNCE**, iki yoldan biri (§8 şart 1).

**G-26 · UYARI · kapı (güvenlik bulgusu değil; USUL'e havale) · `tests/test_v0518_satir_sayaci.py:128` —
`f9fcbd3` temiz kopyada tam süit bir kırmızı veriyor; beyan edilen süit satırı commit'te yeniden üretilmiyor.**
Ölçüm (iki koşu): `1 failed, 4990 passed, 12 skipped in 182.02s` ve `1 failed, 4990 passed, 12 skipped in
184.48s`. Kırmızı: `test_readme_sayilari_gercegi_asmaz_ve_bayat_degil`. Neden: commit işaretçiyi 5004'e çıkardı
(`tests/README.md`), iki vitrindeki test sayısı 4.919'da kaldı (`README.md`, `plugins/ortak-avukat/README.md`).
Çalışma ağacındaki commit'lenmemiş iki vitrin 5.004 taşıyor (okundu, koşturulmadı); beyan edilen `4991 passed`
o ağaçta ölçülmüş olmalı (tahmin). `4623f8f`'te bu test yeşildi. Zaman: **push'tan ÖNCE** (§8 şart 2).

**G-27 · NOT · `oa_hafiza.py:966-980`; commit başlığı ↔ `CHANGELOG.md:348-356` — beyanlı artığın ayrıntıları.**
(a) Commit başlığı "takvim ayı, uyuşturucu madde … gerçek plakayı aklayamaz" diyor. Daire harfli plaka için
doğru; kanun harfli plaka için sınır cümlesi tersini beyan ediyor ve ölçüm sınır cümlesiyle örtüşüyor. Tümü
büyük harfle yazılmış metinde takvim ayı eşseslisi yeniden öncül olur; kurum ve vergi adı olan kısaltmalar
olağan yazımda da BÜYÜK harflidir (dört kurgunun dördü muaf).
(b) Ardıl bakışı köprü listesinde olmayan sözcükte durur: kesme ekli "no", "kayıtlı", "ruhsatlı", "marka",
"model", sıfat + "plakalı" (36/75 kuyruk muaf; hepsi kurulu biçimli plakada). Beyan yalnız araya giren SAYIYI
anıyor. (c) Daire kolunda eğik çizgi ve tarih kuyruğu taşıt sözcüğü denetimini atlar; ay doğrulanmaz. (d) Öncül
ile plaka arasında satır sonu ve sekme kabul edilir. Önerilen: sınır cümlesine (a) ve (b) eklensin. Zaman:
push'tan sonra olabilir.

**G-28 · NOT · `oa_hafiza.py:906` — tek tekdüzelik ihlali: şapkalı yazılmış madde sözcüğü.** Öncül deseni
artık şapkalı harfi sözcüğün parçası sayıyor; sözcük düzleştirilince madde sözcüğüne eşitleniyor. `4623f8f`'te
bu yazım öncül değildi. Yapılı 192, rastgele 121/200.000; yapay bir yazımdır. Ölçtüm: şapkalı harfleri desenden
çıkaran bozma denemesi G-17'yi açmıyor (sol sınır tek başına yetiyor; `163 passed`) ve bu ihlali kapatıyor.
Zaman: push'tan sonra olabilir.

**G-29 · NOT · `tests/test_layer0_hukuki_metin.py:201`, `:265` (3c, 3d) — kilit eksiği.** 25 bozma denemem:
19'u yakalandı, 6'sı yaşadı. Gevşeten 23 denemenin 4'ü yaşadı (`163 passed`): daire kısaltmasının daire kolunda
yeniden öncül sayılması; madde kolunda merci harf grubu; madde kolunda yüksek merci öncülü; madde sözcüğü
kümesine köprü sözcüğü eklenmesi. Yaşayan öbür ikisi sıkılaştıran yöndedir. Orkestranın "44'ün 44'ü" beyanı
çürümedi (denemeler farklı). "Önce kırmızı": eski modül + yeni testler `51 failed, 112 passed` (50 yeni test +
değişen küme testi); "32'si ve bir küme testi" beyanıyla çelişmez. Zaman: push'tan sonra olabilir.

**G-30 · NOT · ters yön — beyan edilen yanlış alarm listesi eksik.** Ayrıntı §5. Zaman: push'tan sonra olabilir.

**G-31 · NOT · `oa_hafiza.py:959` (öncül araması eşleşme başına bütün öneki tarar) — çok atıflı uzun metinde
süre kareseldir.** 2.000 muaf madde atfı (34 bin karakter): 2,6 ms · 871 ms · 655 ms. 2.000 muaf daire atfı
(58 bin karakter): 4,4 ms · 2.457 ms · 1.433 ms. Farkla gelmedi; fark iyileştirdi. Sorgu yüzeyi kısadır.
Önerilen: öncül sabit uzunlukta bir pencerede aransın. Zaman: push'tan sonra olabilir.

## 5. Ters yön — meşru atıfta yanlış alarm

Kendi kümem: 82 meşru atıf kurgusu, sekiz sınıf. Temiz kalan: ana dal 1 · `4623f8f` 71 · `f9fcbd3` 59.

- Madde zinciri, BÜYÜK harfli öncül (20): 1 · 20 · 20. Madde sözcüklü (10): 0 · 10 · 10.
- Daire atfı, yıl ve sıra kuyruğu (15): 0 · 15 · 15. Tarih kuyruğu ya da yalnız yıl (8): 0 · 7 · 7.
- Merci kısaltmalı daire atfı (8): 0 · 8 · 6. Kaybedilen: kısaltmanın küçük ve baş harfi büyük yazımı.
- Madde zinciri, küçük ya da karışık harfli kısaltma öncülü (5): 0 · 5 · 0.
- Biçimsiz daire atfı (10): 0 · 5 · 0. Kaybedilen: sıra numarası + "esas" sözcüğü, tireli tarih, iki haneli
  yıl, ardışık iki daire atfı.
- Madde zinciri + trafik sözcüğü (6): 0 · 1 · 1 (beyanlı sınıf; değişmedi).

Kaybedilen 12 kurgunun hepsi "araç plakası deseni" bulgusu veriyor. Ana dala göre hepsi yine iyileşmedir.
ESAS'ın "38 → 37" beyanı kendi kümesiyle yeniden koşturulmadı (küme commit'te yok). Benim kümemde kayıp 12'dir
ve iki sınıf beyan edilen yanlış alarm listesinde yok: küçük harfli kısaltma öncülü; yüksek merci öncüllü
biçimsiz daire atfı. Yön kapalı taraftır (fazla alarm); gizlilik zararı yok; ESAS'ın E-9 kaydına eklenmeli.

## 6. Farkın kapsamı, sır ve hijyen, kapılar

- Değişen yedi dosya: tarayıcı, iki günlük, iki vitrin (yalnız satır sayısı ifadesi), test belgesi işaretçisi,
  bir test dosyası. Kanca ağı, ilan dosyaları, CI, `.gitignore`, gizlilik ve denetim betikleri,
  `pipeline_kayit.py`: fark boş.
- Tarayıcıda değişen: kısaltma kümelerinin üçe ayrılması ve plaka muafiyeti. Birleşim kümesi (34) ve kurumsal
  küme aynı; ad-soyad, telefon, TCKN, IBAN, e-posta kolları değişmedi. Değişen adların başka kullanıcısı yok.
- İçe aktarma: üst düzey satırlar aynı; iç içe aktarma sayısı aynı (2). Sıcak yola yeni modül yok.
- Eklenen 239 satır ve commit iletisi: sır, belirteç, mutlak yol, TCKN, IBAN, telefon, adres deseni 0 (tek
  eşleşme iletideki standart katkı satırıdır). Ağ, süreç, dinamik kod ilkeli 0. Plaka ve sıra numarası biçimli
  20 örnek türü sentetik kurgudur.
- Kapılar (geçici kopya, son satırlar): test dosyası `163 passed in 3.26s` · b38 `3 passed, 16 deselected in
  0.33s` · metin ve kaynak hijyeni `7 passed in 0.81s` · güvenlik kümesi (52 dosya) `1384 passed in 45.24s` ·
  tarayıcıyı anan 41 test dosyası `1016 passed in 39.40s` · toplanan `5004 tests collected` = işaretçi 5004 ·
  tam süit: G-26.

## 7. G-2 ve KARAR.md taslağı

Şartım ([03-guvenlik.md](03-guvenlik.md), G-2): avukat, dış araca onaylı gönderimi KARAR.md'de kendi kararı
olarak teyit eder; tek satır; push'tan önce.

İzlenmeyen `KARAR.md` taslağını veri olarak okudum. §6 madde 1, G-2 sorusuna avukatın yanıtını kendi sözüyle
aktarıyor: dış araca gönderimin hafifletilmesi ve onayın yeterli sayılması.

- **İçerik yeterli.** Bu söz, onaylı gönderimin avukatın bilgisinde ve iradesinde olduğunu gösterir; şartımın
  aradığı sahiplik budur. Ayrıca harfiyen bir "evet" aramıyorum.
- **Bugün KAPANMADI, çünkü kayıt kesin değil.** Eksikler: (1) belge taslak ve izlenmiyor; orkestra da karar
  dayanağı saymıyor; (2) yer tutucular dolmamış (onarım commit'i, iki doğrulama sonucu, gerçek yazıcı satırı);
  (3) belge `4623f8f`'i anlatıyor: `f9fcbd3`, G-17 ve G-18 kapanışı, bu rapor ve G-25 yok; (4) sözün aslını ben
  göremem, aktaran orkestradır; kesinleştiren avukattır.
- **Kapanış koşulu:** KARAR.md kesinleşir ve §6 madde 1 aynen kalır. Benim yeniden doğrulamam gerekmez.
- **Ayrım korunmalı.** Aynı söz yeni bir talimat da taşıyor (katı engelin kalkması). Bu, ağaçta UYGULANMADI;
  taslak da böyle yazıyor. Uygulandığında Layer 0 tasarım değişikliğidir: önce kırmızı test ve ayrı güvenlik
  doğrulaması ister. G-2 teyidi yalnız bugünkü ağacı (bayraksız engel + pencere onaylı yol) kapsar.
- Taslak §6 madde 3'teki gönderim yanıtı "temizse" koşuluna bağlı. Benim sonucum koşulsuz temiz değildir (§8).
  Koşulun sağlanıp sağlanmadığına avukat karar verir.

## 8. Güncel öneri — ŞARTLI PUSH

**Push'tan ÖNCE:**

1. **G-25 (yutma kaçışı).** İki yoldan biri:
   (a) tercihim — tarama onarımı commit'lenir (önce kırmızı test, ters yön bekçisiyle); bu üye yalnız o farkı
   doğrular;
   (b) asgari — sınır cümlesine (`CHANGELOG.md:348-356`) bu sınıf adıyla yazılır ve avukat KARAR.md'de bu artığı
   kendi kararı olarak kabul eder (tek satır).
   Gerekçe 04 raporundakiyle aynı: Layer 0'da ana dala göre gevşeme sessiz yayımlanmaz.
2. **G-26 (kapı).** Gönderilecek son HEAD temiz kopyada tam süitte yeşil olmalı: iki vitrindeki test sayısı
   commit'lenir, süit CI ayarıyla temiz kopyada yeniden koşturulur.
3. **G-2.** KARAR.md kesinleşir; §6 madde 1 aynen kalır (§7).

**Kapanan:** şart 1 (G-17, G-18).

**Push'tan sonra olabilir:** G-27, G-28, G-29, G-30, G-31; önceki raporlardan G-19 artığı, G-21, G-22, G-23,
G-3, G-4, G-5 ve heyet tanımındaki ölçüt metni. G-24 ve ilk rapordaki NOT'lar onarım defterinde kalır.

**Kurulu kopyaya alma:** bu fark kurulu kopyadaki geniş muafiyete göre iyileşmedir; G-25 orada da vardır
(tahmin: kurulu kopya okunmadı). Karar avukatındır.

## 9. Ölçülmeyenler

- Gerçek UDF yazıcısıyla tam süit ve zamanlama testleri (beyan: `5002 passed, 1 skipped`): koşturulmadı.
- Linux ve Python 3.12/3.13. Canlı oturum davranışı. Saha sıklığı (plaka biçimleri, atıf yazım sıraları).
- ESAS'ın 13 plaka biçimi, 11 cümlesi ve 71 sorgusu; beyanın 8.850'lik ızgarası: kümeler elimde yok.
- Gönderim öncesi web kapısı (plakayı iki dalda da tanımıyor; miras, G-11): bu farkın dışında.
- KARAR.md taslağının §6 dışındaki içeriği ve avukat sözlerinin aslı.

## 10. Commit'lenmemiş işler (karar dışı, bekliyor)

Çalışma ağacında başka oturumlara ait değişiklik var: `README.md`, `SOZLUK.md`, `plugins/ortak-avukat/README.md`
(değişmiş); `docs/` altında beş izlenmeyen belge ve heyet klasörü (taslak `KARAR.md` dahil). Bunlardan yalnız
iki vitrindeki test sayısı satırını (G-26 için) ve `KARAR.md`'yi (§7 için) okudum; hiçbirini değiştirmedim,
denetlemedim. Depoda yazdığım tek dosya bu rapordur.
