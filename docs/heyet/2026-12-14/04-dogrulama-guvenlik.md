# Şart kapanışı doğrulaması — GÜVENLİK ve GİZLİLİK üyesi — 2026-12-14 (fark `a3b4da4..4623f8f`)

**Dal** `guncelleme/0.6.0-promptlar` · **HEAD** `4623f8f` · **Fark** iki commit: `b6264a3` (E-3 onarımı: uyarı
listesi kancanın bağlam tavanına göre kurulur) ve `4623f8f` (G-1 onarımı: Layer 0 plaka muafiyeti daraldı).
İlk raporum: [03-guvenlik.md](03-guvenlik.md) (HEAD `a3b4da4`). Bu belge bütünün yeniden denetimi değildir;
yalnız iki farkın güvenlik doğrulamasıdır. Orkestranın "kapandı" beyanı beyan sayıldı; ölçüldü ve çürütülmeye
çalışıldı.

## Özet

- **G-1: ŞART KAPANDI** (ilk raporda yazdığım hâliyle; ölçüldü). Onarım yeni kaçış açmadı.
- **E-3 (güvenlik yönü): ŞART KAPANDI.** Layer 0'da ve gizli talimat savunmasında gevşeme yok.
- Çürütme denemesinden yeni bulgu: **UYARI 3** (G-17, G-18, G-21) · **NOT 5** (G-19, G-20, G-22, G-23, G-24).
  BLOKLAYICI yok.
- **Güncel öneri: ŞARTLI PUSH.** Push'tan ÖNCE iki şart var (§6): Layer 0 artığının beyanla örtüşmesi
  (G-17, G-18) ve ilk rapordan devreden G-2 teyidi.

## 1. Düzenek

- Geçici ayrık çalışma kopyası (depo kökü dışında, `git worktree add --detach … 4623f8f`); kapılar orada koştu;
  iş bitince `git worktree remove --force` ile kaldırıldı. Yorumlayıcı `py -3.14`; `PYTHONUTF8=1
  OA_TEST_UDF_YAZICI=0`; pytest `-p no:cacheprovider`.
- Fark ölçümü: `oa_hafiza.py` üç sürümü yan yana yüklendi — ana dal kopyası, onarımdan önce (`b6264a3`),
  onarımdan sonra (`4623f8f`). Kanca ölçümü gerçek yoldan (`--hook-prompt`, alt süreç) sentetik dava kökünde;
  "önce" tarafı `a3b4da4` sürümü. Bozma denemeleri depo dışındaki bir kopyada yapıldı.
- Ağ yok. Dış araç çağrılmadı. Yalnız sentetik veri. Kurulu kopyaya ve dava klasörlerine dokunulmadı.
  Depoda yalnız bu dosya yazıldı; commit, push, stash yapılmadı.
- Satır numaraları `4623f8f` ağacındandır.

## 2. G-1 — ŞART KAPANDI

Yer: `plugins/ortak-avukat/skills/oa-pipeline/scripts/oa_hafiza.py:780-785` (kısaltma kümesi), `:885-887` (üç
sınıflı öncül), `:888`, `:891`, `:895-897` (üç desen), `:900-914` (`_plaka_hukuki_baglamda_mi`);
`tests/test_layer0_hukuki_metin.py:137-195` (§3b).

### 2.1 Kapanış kanıtı

- **(a) İlk rapordaki altı sorgu:** plaka bulgusu ana dalda 6/6, onarımdan önce 0/6, onarımdan sonra 6/6.
  Kontrol sorgusu üç sürümde de bulgu.
- **(a) Her kısaltma için örnek:** üç harfe kadar 25 kısaltma (7 iki harfli, 18 üç harfli), gündelik öncül,
  dört kuyruk, büyük harf çeşitleri. İki harfli 108/108, üç harfli 252/252 bulgu. Kaçış 0.
- **Orkestranın kurgusu yeniden üretildi** (115 öncül × 27 harf grubu = 3.105). Ardında "plakalı araç": ana dal
  3.105, önce 27, sonra 3.105. Ardında sözcük yok: 3.105 / 27 / 2.030; muaf kalan 1.075'in üç sınıf dışında
  kalanı 0. Küme boyları: kısaltma 34, öncül 43. Beyan edilen sayılar doğrulandı.
- **"22 test önce kırmızı":** onarımdan önceki modül + yeni test dosyası (depo dışı kopya) →
  `22 failed, 56 passed in 0.26s`. Onarılmış modül → `78 passed in 0.16s`. Doğrulandı.
- **Tekdüzelik (onarım yalnız sıkılaştırdı mı):** 60.000 rastgele sentetik sorgu. Onarımdan sonraki sonucu hem
  onarımdan öncekinden hem "plaka bulgusu"ndan farklı olan sorgu: 0. Önce temiz → sonra bulgu: 17.168. Ana
  dalda temiz olup onarımdan sonra bulgu veren: 0 (ana dala göre yeni yanlış alarm yok). Kurumsal sözcük kümesi
  (ad-soyad sezgisi) iki sürümde aynı.
- **Ters yön:** dört meşru atıf kurgusu (yan yana iki kanun maddesi, daire + esas yılı, madde sözcüğü + kanun,
  iki kanun zinciri) ana dalda bulgu, önce temiz, sonra temiz. Yanlış alarm geri gelmedi.
- **Olağan yazım (12 doğal cümle; plaka ya da taşıt sözcüğü plakaya bitişik):** bulgu 12 / 3 / 12.

### 2.2 (b) Onarım yeni kaçış açtı mı — hayır; kalan kaçışların dökümü

"Kaçış" = ana dalda bulgu, onarımdan sonra temiz.

- Gündelik öncül + 29 ayraç ve yazım çeşidi + "plakalı araç": 0/29. 32 öncül çeşidi + "plakalı araç": 0/32.
  Türkçe karaktersiz yazım ve büyük harf: kaçış yok.
- Kaçışların tamamı tek koşula bağlı: plakadan HEMEN önce üç sınıflı bir sözcük (ya da G-17'deki sözcükler)
  durmalı. O koşulda ölçülen: plaka ile "plakalı araç" arasına ayraç ya da sözcük 16/29 (boşluk, virgül, nokta,
  iki nokta, noktalı virgül, parantez, kesme, çift tırnak, kısa tire, satır sonu, sekme yakalanıyor); taşıt
  eşanlamlısı ve bağlam sözcüğü 18/40; plaka sözcüğünü öne alma 4/6. 32 öncül çeşidinde ardında sözcük yokken
  23'ü muaf (beyanlı üç sınıf biçimleri ve G-17 sözcükleri); üç sınıf dışı 9 çeşidin 9'u bulgu. Ayrıntı G-17,
  G-18 ve G-19'da.
- Bu kaçışların hepsi onarımdan önce de temizdi (tekdüzelik: 0 ihlal). Onarım hiçbir bulguyu temize çevirmedi.
- Küçük harfli, tireli ve noktalı plaka yazımı üç sürümde de temiz: mirastır, farkın dışındadır (G-24).

### 2.3 (c) Beyan edilen artık sınır — düzey: NOT (beyan edildiği biçimiyle); geniş kısmı UYARI (G-18)

Beyan: ardında sözcük olmayan, üç sınıflı öncüllü dizi ("Yargıtay 34 HD 1234") muaf kalır.

BLOKLAYICI saymıyorum. Gerekçe:

1. İlk raporda eşiği aşan şey iki şeydi: kodun beyandan geniş olması ve en olağan yazımın ("… plakalı araç")
   geçmesi. İkisi de kapandı (3.105/3.105; olağan yazım 12/12).
2. Artık, üç koşulun birlikte gerçekleşmesini ister: harf grubu 25 kısaltmadan biri olacak (hesap: 23 harfli
   plaka abecesinde harf uzayının %0,20'si; plaka harflerinin eşit dağıldığı varsayımıyla tahmin), hemen önceki
   sözcük 43 sözcükten biri olacak, hemen ardında plaka ya da taşıt sözcüğü olmayacak.
3. Yüzey sonradan yakalayan kayıt kapısıdır. Gönderim öncesi web kapısı plakayı iki dalda da tanımıyor (miras,
   G-11). Ana dala göre dışarı fazladan veri gitmiyor; kayıp, kayıt anındaki görünürlük kaybıdır.
4. Kural beyanlı ve testli (`tests/test_layer0_hukuki_metin.py:192-195`); onarımdan öncesine ve kurulu kopyanın
   taşıdığı geniş muafiyete göre iyileşmedir.

NOT'tan fazlası sayıyorum, çünkü ölçülen artık beyan cümlesinden GENİŞ: ardında taşıt OLMAYAN sözcük de, köprü
sözcüğünden sonra gelen taşıt sözcüğü de muafiyeti koruyor; öncül sınıflarında gündelik eşsesliler var. Bu kısım
G-18'dir ve zamanı push'tan ÖNCE'dir (onarım ya da beyan + avukat kabulü).

ESAS üyesinin bana bıraktığı soru (E-10): benim ölçütümle BLOKLAYICI değil, UYARI'dır; zamanı push'tan ÖNCE.

### 2.4 Yeni bulgular (G-1 farkı)

**G-17 · UYARI · `oa_hafiza.py:888` (`_ONCEKI_KELIME_RE`) — öncül, sözcüğün KUYRUĞUNDAN eşleşiyor; beyan edilen
üç sınıfın dışındaki sözcükler de muafiyet veriyor.** Desenin harf sınıfında şapkalı harf (â, î, û) ve sol sınır
yok. Şapkalı harften ya da rakamdan sonra gelen parça ayrı sözcük sayılıyor ve "m", "ik", "id", "cd" olarak
öncül kümesine düşüyor. Ölçüm: bu türden dokuz sözcük (şapkalı harfli hukuk sözcükleri ve rakama bitişik
kısaltma) × 25 harf grubu = 225 kurgu; plaka bulgusu ana dalda 225, onarımdan önce 0, sonra 0. Beyan
edilmemiş. Risk küçüktür (bu sözcüklerin plakadan hemen önce durması doğal değil); ama türü G-1 ile aynıdır:
kod beyandan geniş.
Deneme onarımı (depo dışı kopya): desene sol sınır ve şapkalı harfler eklendi → 0/225 muaf, beş meşru atıf
temiz, test dosyası `78 passed`. Önerilen: bu tek satır + bir ters yön testi (önce kırmızı). Zaman: §6 şart 1.

**G-18 · UYARI · `oa_hafiza.py:780-785`, `:886-887`, `:900-914`; `CHANGELOG.md:317-319` — gündelik eşsesli
öncül ve bitişik olmayan taşıt sözcüğüyle gerçek plaka biçimi hâlâ muaf; sınır cümlesi davranıştan dar.**
Üç sınıfın içinde gündelik dilde başka anlam taşıyan sözcükler var (takvim ayı ile aynı yazılan Anayasa
kısaltması; "madde"; metre kısaltmasıyla aynı yazılan "m"; kurum ve vergi adı olan kısaltmalar). Öncül küçük
harfle de sayılıyor. Taşıt kuralı yalnız hemen sonraki sözcüğe bakıyor. Ölçüm (12 doğal cümle; plakadan hemen
önce bu sözcüklerden biri, ardında "sayılı / numaralı / nolu araç" ya da taşıt sözcüğü yok): bulgu ana dalda
12, onarımdan önce 0, onarımdan sonra 0. Aynı 12 cümle sıradan harf gruplu plakayla üç sürümde de 12 bulgu
(kaçış harf grubunun kısaltmayla çakışmasını ister). Izgara ölçümü: üç sınıflı 43 öncül × 27 harf grubu; yedi
kuyruk türünün her birinde 1.075/1.161 muaf ("ardında sözcük yok", "ile çarpışma", "sayılı araç", "nolu araç",
"araba", kesme ekli sözcük, uzun tire + "plakalı"). Commit başlığındaki "gündelik hukuk sözcüğü gerçek plakayı
aklayamaz" cümlesi bu eşsesliler için ölçümle örtüşmüyor. Not: ilk rapordaki onarım tarifim ("üç sınıf",
"hemen ardında") bu sınırı taşıyordu; tarif uygulandı, sınır tarifimin sınırıdır. Önerilen: kısaltma öncülü
yalnız büyük harfle yazılmışsa sayılsın; taşıt sözcüğü köprü sözcüklerinin ardında da aransın; muafiyet kurulu
atıf biçimine bağlansın (daire atfında yıl ve esas kuyruğu; madde zincirinde madde numarası). Çalışma ağacında
bu yönde commit'lenmemiş bir çalışma gördüm (§8); `4623f8f`'te yoktur, karar dayanağı yapılmadı. Zaman: §6 şart 1.

**G-19 · NOT · `oa_hafiza.py:891` (`_SONRAKI_KELIME_RE`), `:895-897` (`_ARAC_SOZCUGU_DUZ_RE`) — ardıl denetimi
dar.** Yalnız üç sınıflı öncülle erişilir (gündelik öncülde 0/29). Atlanmayan ayraçlar: uzun tire (U+2013,
U+2014), eğik çizgi, açılı ve kıvrık tırnak, köşeli ayraç, yıldız, alt çizgi, üç nokta işareti (U+2026), ünlem,
sıfır genişlikli boşluk (U+200B), yön işareti (U+200E); araya sayı; araya "sayılı / nolu / tescil". Listede
olmayan taşıt sözcükleri: gündelik araç adları ve sürücü, tescil, ruhsat türünden bağlam sözcükleri (18/40).
Plaka sözcüğü ÖNDE ise kural onu görmez (4/6). Asıl bekçi öncül koşuludur; bu yüzden NOT. "trafik" ve "kaza"
listeye EKLENMEMELİ: trafik dairesi atfını yanlış alarma çevirir. Zaman: push'tan sonra olabilir.

**G-20 · NOT · `tests/test_layer0_hukuki_metin.py:160-168` — kilit eksiği.** Kendi 14 bozma denememin 10'u
yakalandı, 4'ü yaşadı: taşıt kalıbından iki kök silindi (`78 passed`); plaka ve araç dışındaki on kökün tamamı
silindi (`78 passed`); ardıl deseninde noktalama atlama kaldırıldı (`78 passed`); tam eşleşme arama eşleşmesine
çevrildi (`78 passed`; zararsız yönde, eşdeğere yakın). Orkestranın "on üçün on üçü" beyanı çürümedi (denemeler
farklı); ama on taşıt kökü ve noktalama atlama bugün kilitsiz. Zaman: push'tan sonra olabilir.

**G-24 · NOT · miras · `oa_hafiza.py:735` (`_PLAKA_RE`).** Küçük harfli, tireli ve noktalı plaka yazımı ana
dalda da temiz. Farkın dışında; kayıt için.

## 3. E-3 (güvenlik yönü) — ŞART KAPANDI

Yer: `plugins/ortak-avukat/skills/oa-pipeline/scripts/pipeline_kayit.py:5404` (tavan), `:5432` ve `:5463-5481`
(`_son_denetim_hatirlatmasi`), `:6694` (sıra), `:6697-6699` (belge güvenlik bloğu), `:6753-6756` (pay ve
yerleştirme); `tests/test_sayi_ve_kapsam_siniri_yok.py:163-245`.

### 3.1 Kapanış kanıtı (gerçek kanca yolu; 230 karakterlik sentetik uyarılar; künyede gizli katman işareti)

- **Onarımdan önce (`a3b4da4`):** 38 uyarı → 9.896 karakter; 60 uyarı → 15.066 karakter, belge güvenlik bloğu
  14.606–15.066 aralığında: tavanın DIŞINDA.
- **Onarımdan sonra:** 60 uyarı → 9.803; 200 → 9.805; 1.000 → 9.806; 3.000 → 9.807 karakter. 60 uyarıda blok
  9.343–9.803 aralığında: tavanın İÇİNDE. Taşınan uyarı 37; sığmayanların sayısı ve okunacağı yer yazılı.
- 10 ve 38 uyarıda çıktı önce ile sonra aynı boyda (3.316 / 9.896): sığan listede davranış değişmedi.
- Tek uyarı 100.000 karakter: toplam 1.106; uyarı adıyla taşınmadı, "sığmadı" satırı var; blok içeride.
- Biçimsiz iz kaydı (dizgi olmayan uyarı; sayı listeden büyük): çıktı var, blok içeride.
- Sıra korunuyor; pay bütün öbür bloklar eklendikten sonra hesaplanıyor, ardından blok eklenmiyor (okundu).

### 3.2 (d) Layer 0 ve gizli talimat savunması — gevşeme YOK

- Fark `gizlilik_tara`, `_pretool_web_layer0`, dış gönderim kilidi ve `oa_hafiza` Layer 0 işlevlerine dokunmuyor.
  Kanca ve ilan dosyaları değişmedi. Uyarı metnine süzgeç eklenmedi, çıkarılmadı.
- **Blok tavanın içinde mi:** ölçülen her kurguda evet — tek istisna bloktan ÖNCE gelen bloğun büyümesi (G-22).
  Bloktan SONRA gelen blok büyüdüğünde (3.000 … 50.000 karakter) liste küçülür; 9.000 ve üstünde asgariye iner
  ve blok 648–1.108 aralığında kalır; dışarıda kalan, kuyruk bloklarıdır.
- **Pay hesabı dolanılabilir mi:** iki yol ölçüldü — hesap birimi (G-21) ve öndeki blok (G-22). İkisi de
  onarımdan öncesine göre gerileme değildir; aynı girdiler onarımdan önce bloğu her birimde dışarı itiyordu.
- Beyan cümlesine düzeltme: "öbür bloklar tek başına aşmıyorsa toplam aşmaz" koşulu ölçümde biraz daha dardır.
  Öbür bloklar tavanın son yaklaşık 470 karakterine girince başlık ve kapanış satırı yine basılır ve toplam
  aşar (ölçüm: öbür blok 9.000 → toplam 10.110).

### 3.3 Yeni bulgular (E-3 farkı)

**G-21 · UYARI · `pipeline_kayit.py:6753-6754`, `:5479`; `:4683-4697` — pay Python karakteriyle sayılıyor;
kancanın tavanı başka birimle ölçülüyorsa blok yine dışarı düşebilir.** Belge güvenlik bloğunun kendisi temel
düzlem dışı bir simge taşıyor (U+1F6E1); blok varken UTF-16 boyu Python boyundan 1 fazla. Liste payı tam
doldurursa Python boyu 10.000, UTF-16 boyu 10.001 olur (hesap). Uyarı metni temel düzlem dışı karakter taşırsa
fark büyür: 60 uyarı, dolgu temel düzlem dışı → Python 9.803, UTF-16 17.759; bloğun bitişi UTF-16 ölçüsüyle
17.759.
Türkçe harfli dolguda fark yok (9.803 / 9.804). Tavanı uygulayan tarafın birimi ÖLÇÜLMEDİ (tahmin: UTF-16
birimi). Uyarı metni dosya adı taşıyabilir; dosya adı karşı taraf belgesinden gelebilir. Gerileme değil; kalan
açıklık. Önerilen: payı UTF-16 birimiyle say ya da belge güvenlik bloğunu listenin ÖNÜNE al (G-22 ile aynı
onarım). Zaman: push'tan sonra olabilir.

**G-22 · NOT · `pipeline_kayit.py:6680-6699` — belge güvenlik bloğu en çok dördüncü sırada (hat kaydı uyarısı,
zincir özeti ve uyarı listesinden sonra); önündeki blok büyürse dışarı düşer.** Ölçüm (zincir özeti yerine sentetik
dolgu): öndeki blok 8.000 → blok içeride; 9.000 → 9.650–10.110 (kısmen dışarıda); 12.000 → dışarıda. Zincir özeti
ölçülen kurguda 296 karakterdir; büyüyüp büyümediği ölçülmedi. Miras sıradır, fark değiştirmedi. Önerilen: blok ilk
sıraya. Zaman: push'tan sonra olabilir.

**G-23 · NOT · `pipeline_kayit.py:5477-5481` — liste her adımda baştan kuruluyor; süre uyarı sayısının karesiyle
büyüyor.** Gerçek kanca yolu, önce / sonra: 3.000 uyarı 0,17 sn / 0,44 sn; 10.000 uyarı 0,19 sn / 5,20 sn;
20.000 uyarı 0,32 sn / 21,74 sn. `hooks/hooks.json` süre sınırı vermiyor; varsayılan sınır ve aşımda bağlamın
ulaşıp ulaşmadığı ölçülmedi. Uyarı sayısının belge içeriğiyle bu ölçeğe çıkıp çıkmadığı ölçülmedi. Aynı girdi
onarımdan önce 2,35 milyon karakterlik bağlam üretiyordu (blok yine dışarıda). Önerilen: boyu tek geçişte
biriktir. Zaman: push'tan sonra olabilir.

## 4. Kapılar (geçici kopya, `4623f8f`; komutların son satırı)

- İki farkın test dosyaları (`tests/test_layer0_hukuki_metin.py tests/test_sayi_ve_kapsam_siniri_yok.py -q`):
  `115 passed in 5.48s`
- Yalnız §3b seçimi: `29 passed, 49 deselected in 0.07s`
- Mutlak yol kapısı (`tests/test_v0514_vitrin.py -k b38`): `3 passed, 16 deselected in 1.85s`
- Metin hijyeni (`tests/test_v0518_metin_hijyeni.py tests/test_kaynak_hijyeni.py`): `7 passed in 0.94s`
- Güvenlik kümesi (ilk rapordaki 51 dosya + `test_sayi_ve_kapsam_siniri_yok.py`; `-n 4 -m "not perf"`):
  `1299 passed in 41.43s`
- Toplama (`--collect-only -q`): `4919 tests collected in 5.41s`; `tests/README.md` işaretçisi 4919.
- Tam süit, CI ayarı (`tests/ -q -n 4 -m "not perf"`): `4906 passed, 12 skipped in 223.84s (0:03:43)` —
  orkestranın beyanıyla aynı.

## 5. Sır ve hijyen taraması (iki commit'in eklenen 284 satırı + iki commit iletisi)

- Mutlak yerel yol, e-posta, anahtar ve belirteç, IBAN, kimlik numarası, telefon, ağ adresi: 0. Desenin
  eşleştiği yedi satırın beşi test süsleyicisi (yanlış eşleşme), ikisi commit iletisindeki araç ortak yazar
  satırıdır.
- Ağ, alt süreç ve dinamik kod eklemesi: 0. Yeni içe aktarma yok.
- Plaka biçimli 12 örnek türü var; tümü kısaltma harfli ya da sıradan harfli sentetik kurgudur.
- Değişen dosya 9; kanca ağı, eklenti ilanı ve CI dosyaları değişmedi.

## 6. Güncel öneri — ŞARTLI PUSH

İlk raporda yazdığım gibi: onarım ve ters yön testleri geldi, önerim PUSH ETME'den ŞARTLI PUSH'a döndü.

**Push'tan ÖNCE:**

1. **Layer 0 artığı beyanla örtüşsün (G-17, G-18).** İki yoldan biri:
   (a) tercihim — ikinci daraltma ve G-17'nin tek satırlık onarımı commit'lenir (önce kırmızı test, ters yön
   bekçisiyle); bu üye yalnız o farkı doğrular;
   (b) asgari — `CHANGELOG.md:317-319` sınır cümlesi ölçülen davranışa göre düzeltilir (G-17 ve G-18 adıyla) ve
   avukat KARAR.md'de bu artığı kendi kararı olarak kabul eder (tek satır).
   Gerekçe: Layer 0'da ana dala göre gevşeme sessiz yayımlanmaz; ya kapanır ya da karar vericinin beyanlı
   kararı olur.
2. **G-2 avukat teyidi** (KARAR.md, tek satır) — ilk rapordan devreder. Ölçüm anında klasörde KARAR.md yok.

**Push'tan sonra olabilir:** G-19, G-20, G-21, G-22, G-23; ilk rapordaki G-3, G-4, G-5 ve heyet tanımındaki
ölçüt metni. G-24 ve ilk rapordaki NOT'lar onarım defterine girer.

**Kurulu kopyaya alma:** çalışma kopyası listesine göre kurulu kopya onarımdan önceki bir commit'tedir
(dosyalarına dokunulmadı, okunmadı); bu fark oradaki geniş muafiyete göre iyileşmedir, G-17 ve G-18 almayı
engellemez. Karar avukatındır.

## 7. Ölçülmeyenler

- Kancanın bağlam tavanını uygulayan tarafın ölçü birimi ve aşımdaki davranışı (kesme mi, dosyaya alma mı).
- Kanca süre sınırının varsayılanı; aşımda `additionalContext`in ulaşıp ulaşmadığı.
- Gerçek denetim koşusunun ürettiği uyarı metninin belge kaynaklı parça ve temel düzlem dışı karakter taşıma
  sıklığı; uyarı sayısının üst sınırı.
- Zincir özetinin ve öbür blokların gerçek dosyadaki boyu.
- Gerçek UDF yazıcısıyla tam süit (orkestranın beyanı: 4917 geçti, 1 atlandı) — bu üyece koşturulmadı.
- Canlı oturum davranışı: ölçümlerin tamamı betik düzeyindedir.

## 8. Commit'lenmemiş işler (karar dışı, bekliyor)

Ana çalışma ağacında, benim yazmadığım şu değişiklikler vardı; `4623f8f`'te yokturlar ve bu raporun kararına
girmediler. Liste ölçüm sırasında büyüdü (başka bir oturum çalışıyordu); aşağıdaki, rapor kapanırkenki hâldir:

- Değişmiş, izlenen (8): `CHANGELOG.md`, `README.md`, `SOZLUK.md`, `plugins/ortak-avukat/README.md`,
  `plugins/ortak-avukat/skills/oa-pipeline/references/degisiklik-gunlugu.md`,
  `plugins/ortak-avukat/skills/oa-pipeline/scripts/oa_hafiza.py`, `tests/README.md`,
  `tests/test_layer0_hukuki_metin.py`.
- İzlenmeyen: `docs/ISTEM-DENETIMI-2026-12-12.md`, `docs/SAHA-RAPORU-2026-12-07.md` ve `.pdf`,
  `docs/TEK-CAGRI-AILE-PLANI-2026-12-07.md` ve `.pdf`, `docs/heyet/2026-12-14/`.

`oa_hafiza.py` ve test dosyasındaki değişiklik plaka muafiyetinin ikinci daraltmasıdır (G-18 ile aynı yönde).
Bilgi için tek bir anda, salt okunur kopya üzerinde ölçtüm; commit'lenmemiş ve akış hâlindeki iş olduğu için karar
dayanağı DEĞİLDİR: G-18 doğal cümleleri 12/12 bulgu; G-17 kurgularının 141/225'i bulgu (84'ü muaf); dokuz meşru
atıf 9/9 temiz. Commit'lenince Layer 0'a dokunan fark push'tan önce bu üyece ayrıca doğrulanmalıdır (§6 şart 1a).
