# Üçüncü doğrulama — GÜVENLİK ve GİZLİLİK üyesi — 2026-12-14 (fark `f9fcbd3..6013543`)

**Dal:** `guncelleme/0.6.0-promptlar` · **Doğrulanan HEAD:** `6013543` (tek commit; 7 dosya, +116/−8) ·
**Kapsam:** yalnız bu fark · **Push:** yapılmadı. Önceki raporlarım: [03-guvenlik.md](03-guvenlik.md),
[04-dogrulama-guvenlik.md](04-dogrulama-guvenlik.md), [05-dogrulama-guvenlik.md](05-dogrulama-guvenlik.md).
Bu belge karar değildir; karar materyalidir. Commit'in ve orkestranın beyanları beyan sayıldı, ağaçta ölçüldü.

## Sonuç satırları

- **G-25 (yutma kaçışı): ŞART KAPANDI.**
- **G-26 (kapı): ŞART KAPANDI** — `6013543` temiz kopyada tam süit yeşil. Son HEAD için anlatılan düzen yeterli (§6).
- **G-2 (avukat teyidi): bugün KAPANMADI** — `KARAR.md` hâlâ taslak. Anlatılan düzen şartı karşılar (§6).
- **Push'tan ÖNCE kalan şart: iki kayıt işi; kod işi yok.** (1) G-2: `KARAR.md` kesinleşir, §6 madde 1 aynen
  kalır, kayıt commit'ine girer. (2) Son HEAD: kayıt commit'i kod, test, kanca ve ilan dosyası içermez; temiz
  kopyada CI ayarıyla tam süit yeşildir. İkisi yerine gelince önerim PUSH'tur; yeniden doğrulamam gerekmez.
- **Yeni bulgular:** NOT G-32, NOT G-33, NOT G-34 — üçü de push'tan sonra olabilir. BLOKLAYICI yok, UYARI yok.
- G-28 ve G-29 kapandı. Fark kanca, ilan, CI ve gizlilik dosyalarına dokunmuyor; eklenen satırlarda sır deseni 0.

## 1. Düzenek

Geçici çalışma kopyası depo dışında, `6013543`'te (ayrık HEAD; ağaç özeti beyandakiyle aynı); iş bitince
kaldırıldı. Tarayıcının beş sürümü yan yana yüklendi. Python 3.14.8, Windows; süit CI ayarıyla. Ağ yok; dış
araç çağrısı yok; yalnız sentetik veri. Satır numaraları `6013543`'e göredir. Dörtlü sayılar hep şu sıradadır:
ana dal · `4623f8f` · `f9fcbd3` · `6013543`.

## 2. G-25 — ŞART KAPANDI

Onarım: `oa_hafiza.py:950-967` (`_muaf_olmayan_plaka_var_mi`), çağrı yeri `:1096`, eş desen `:735-739`.

### 2.1 Kapanış ölçümü (plaka bulgusu)

- Sekiz kurgum: 8 · 0 · 0 · 8.
- Izgaram (10.080): 10.080 · 0 · 1.680 · 10.080.
- Beyandaki tarife göre kurduğum ızgara (7 öncül × 72 madde numarası × 4 kanun × 5 plaka; üç kuyruk): her üç
  kuyrukta 10.080 · 0 · 4.032 · 10.080. Beyan aynen yeniden üretildi.
- Bitişik yazım, sayı kısaltmaya bitişik (6.048): 6.048 · 0 · 1.008 · 6.048. Beyandaki `f9fcbd3` değeri 0'dır;
  fark plaka kümemden gelir (il kodu 01–09 olanlar orada da yakalanıyordu). İl kodu da bitişik (1.008) ve tümü
  bitişik (1.008): 1.008 · 0 · 168 · 1.008.
- 05 raporundaki deneme onarımım bitişik yazımı kapatmıyordu (1.008/6.048). Sol sınırsız eş desen kapatıyor.
- Kısaltma ile il kodu arasında bölünemez boşluk (iki tür), sekme, satır sonu, ince boşluk: `f9fcbd3`'te temiz,
  şimdi bulgu (5/5). Denediğim öbür on ayraç zaten bulguydu (10/10).

### 2.2 Yeniden taramanın açabileceği kaçışlar — aranan, bulunmayan

- Çok halkalı zincirin sonundaki plaka: bulgu. Daire atfından sonra plaka (yalnız yıl, yıl ve sıra kuyruğu,
  tarih kuyruğu): bulgu; daire kolunda yutma yok. Karma dizi (daire atfı + madde zinciri + plaka): bulgu.
- Döngünün sonlanması: yeni konum, sınanan eşleşmenin sondaki sayısının başıdır; eşleşmenin başından büyüktür,
  eşleşme de önceki konumdan önce başlamaz. Konum her adımda kesin ilerler. 1.276.000 kurguda asılma yok;
  ilerlemeyi bozan bozma denemeleri yakalandı.
- Muaf eşleşmenin içinde, sondaki sayıdan önce rakam yoktur; orada başka plaka başlayamaz. Sondaki sayı üç ve
  üstü haneyse eş desen eşleşmez; ana dal da o diziyi plaka saymaz.
- Sol sınırsız eş desen yalnız muaf eşleşmenin sondaki sayısının başında ve yalnız o konumda denenir. Ana dalın
  temiz dediği metinde ilk eşleşme hiç oluşmaz; eş desene ulaşılamaz. Ölçüm: ana dal temiz → `6013543` bulgu 0.
- 30 av kurgusundan ana dalın yakalayıp `6013543`'ün temiz bıraktığı 3 tanedir; üçü de yeniden taramanın
  dışındadır (G-34).

### 2.3 Tekdüzelik ve ana dala göre alarm

- `f9fcbd3` bulgu → `6013543` temiz: **0**. Üç rastgele üreteç (200.000 + 200.000 + 300.000) ve bir yapılı ızgara
  (576.000). Ana dal temiz → `6013543` bulgu: **0** (aynı 1.276.000 kurgu).
- `f9fcbd3` temiz → `6013543` bulgu: 573, 216, 0 ve 4.380. Beyandaki "eklenen bulgu 64" başka üreteçtendir.
- Yapısal gerekçe: yeni tarama eskisinin sınadığı her eşleşmeyi sınar, fazlasını da sınar; öncül deseni yalnız
  daraldı. Bulgu veren bir sorgunun temize dönmesi için yol yok.

## 3. G-28 ve G-29 — kapandı

- **G-28** (`oa_hafiza.py:912`). Şapkalı öncül, on yazım (birleşen şapka işareti dahil), 960 kurgu:
  960 · 960 · 700 · 960. G-17 denetimi (225 kurgu, kuyruktan eşleşen öncül): `6013543`'te 225 bulgu; sol sınır
  tek başına yetiyor. Şapkalı harfi geri koyan ve sol sınırı kaldıran bozma denemeleri yakalandı.
- **G-29** (`tests/test_layer0_hukuki_metin.py:302`, 3e). 05 raporunda yaşayan dört gevşeten deneme artık
  yakalanıyor (4/4). Bu turda 27 deneme yaptım: 25'i yakalandı. Yaşayan 2'si daha çok bulgu veren yöndedir (il
  kodu aralığının genişlemesi; plaka gövdesinde sağ sınırın kalkması); güvenlik kilidi eksiği değildir.
  Yeniden taramaya yönelik on denemenin onu yakalandı. Orkestranın "54'ün 54'ü" beyanı çürümedi.
- Önce kırmızı: `f9fcbd3` modülü + yeni testler `8 failed, 171 passed`. Beyanla aynı (sekiz).

## 4. G-26 — ŞART KAPANDI; kapılar (`6013543` temiz kopya, son satırlar)

- Tam süit, CI ayarı: `5007 passed, 12 skipped in 177.81s`. Beyanla aynı. Koşudan sonra kopya temiz.
- Zamanlama (seri): `1 passed, 5019 deselected in 7.33s`.
- Toplanan `5020 tests collected` = işaretçi 5020 = iki vitrin 5.020. Satır sayacı testi `6 passed`.
- Test dosyası `179 passed` · b38 `3 passed, 16 deselected` · metin ve kaynak hijyeni `7 passed` · güvenlik
  kümesi (52 dosya) `1400 passed in 37.68s`.
- Gerçek UDF yazıcısıyla süit (beyan: `5018 passed, 1 skipped`): koşturulmadı (dış araç).

## 5. Yeni bulgular

**G-32 · NOT · ters yön · `oa_hafiza.py:961`; `CHANGELOG.md:376-379` — yeniden taramanın yanlış alarm sınıfı
beyandan geniş.** Tetik: madde zincirinin iki haneli son numarası (10–81) + boşluk + bir ila üç BÜYÜK harf +
iki ila beş haneli sayı. Ölçüm (20 kurgu: madde zinciri + boşluk + kısaltma + sayı), temiz kalan:
0 · 20 · 20 · 6. Bulguya dönen 14 kurgu: merci kısaltması + yıl; daire kısaltması tek başına; içtihadı
birleştirme kısaltması; Resmî Gazete kısaltması; tek harfli esas kısaltması; kurum kısaltması + kanun numarası;
listede olmayan kanun kısaltması (sentetik örnek: "TBK 49 TBK 55 KTK 109 zamanaşımı"). Aynı diziler virgülle
8/8 temiz; saf madde zinciri 12/12 temiz; 82 meşru kurgum değişmedi (59 → 59). Beyan "iki ya da üç harfli" ve
"27 kurgudan 1'i" diyor; tek harf de tetikliyor, benim kümemde 14/20. En çok dokunduğu yer trafik tazminatı
araştırmasıdır: iki haneli madde numaraları ile trafik kanunu atfı yan yana yazılır. Kök: kanun kısaltma
kümesinde o kanun yok; eklemek beyanlı artığı o harf grubunda büyütür — karar ESAS ve avukatta. Yön kapalı
taraftır; gizlilik zararı yok. Alarm yorgunluğu ESAS'ın E-9 kaydına girer. Zaman: push'tan sonra olabilir.

**G-33 · NOT · süre · `oa_hafiza.py:961`, `:985` — karesel sınıf genişledi; olağan sorguda fark yok.**
4.000 halkalı boşluklu zincir (28 bin karakter): 1,9 ms · 605 ms · 594 ms · 1.085 ms. Beyan (618 → 1.062 ms)
yeniden üretildi. Yeni: sayısı kısaltmaya bitişik zincir (24 bin karakter) 1,9 ms · 4,7 ms · 4,7 ms · 831 ms;
`f9fcbd3`'te doğrusaldı. Ayrık muaf atıflar ve daire atıfları değişmedi (4.000 atıfta 2.629 → 2.607 ms;
6.059 → 5.872 ms). Olağan boyda sorgu (çağrı başına): 137 karakter 33,2 → 34,7 µs; 45 karakter 16,2 → 10,3 µs;
61 karakter 16,8 → 16,7 µs. Yüzey kısadır: sorgu argümanı (`:1504`) ve adres (`:1543`); kanca yolunda değil.
Düzey: kabul edilebilir; şart koşmuyorum. Önerilen: G-31 ile birlikte öncül sabit bir pencerede aransın.
Zaman: push'tan sonra olabilir.

**G-34 · NOT · kayıt · `oa_hafiza.py:735` (miras G-24) — küçük harfli ve tireli plaka muaf atfın ardında da
tanınmaz.** Bu yazımları plaka kuralı hiçbir sürümde tanımıyor. Ana dal aynı metni, önündeki atıf plaka
biçiminde olduğu için yakalıyordu; atıf muaf olunca metin temiz kalıyor. Yeniden tarama da tanımaz (gövde
BÜYÜK harf ister). Beyanlı sınırın (G-24) bir görünümüdür; yeni sınıf değildir. Üçüncü kurgu plaka değildir
(üç haneli sayı). Zaman: push'tan sonra olabilir; onarım plaka deseninin ayrı kararıdır.

Değişmeyen: beyanlı artık (G-27; kurulu biçimi taşıyan gerçek plaka) bu farkla ne büyüdü ne küçüldü.

## 6. G-26 ve G-2 için anlatılan düzen

Anlatılan: bu rapordan sonra `KARAR.md` kesinleşir; kayıt commit'i kod içermez; gönderilecek son HEAD odur;
tam süit onun temiz kopyasında iki ayarla yeniden koşulur.

- **G-26: düzen yeterli.** Koşullar: (1) `6013543..<son HEAD>` farkı betik, test, kanca, ilan ve CI dosyasına
  dokunmaz; (2) süit commit ağacının temiz kopyasında koşulur, çalışma ağacında değil; (3) CI ayarının son
  satırı yeşildir ve kayda geçer. Kayıt commit'i vitrini, sözlüğü ve heyet raporlarını değiştirir; bunları
  okuyan testler var (yol denetimi, metin hijyeni, vitrin kilitleri, satır sayacı). Yeniden koşu bu yüzden
  gereklidir. Farka betik ya da test girerse bu doğrulama onu kapsamaz; o fark ayrıca doğrulanır.
- **G-2: düzen yeterli.** Şartım, taslağın §6 madde 1'indeki söz kesinleşmiş `KARAR.md`'de aynen durunca
  kapanır. Bugün belge taslaktır: dört tür yer tutucu duruyor; `f9fcbd3`, `6013543`, 05 ve bu rapor henüz
  işlenmemiş. Korunması gereken ayrım aynıdır: sözdeki yeni talimat (katı engelin kalkması) ağaçta
  uygulanmadı; teyit yalnız bugünkü ağacı kapsar.
- Bir öneri (şart değil): taslaktaki gönderim yanıtı "temizse" koşuluna bağlıdır ve iki commit ile G-25'ten
  önce verilmiştir. Avukata sunulan özet, açık kalanları adıyla saysın: beyanlı artık (G-27), yanlış alarm
  sınıfları (G-30, G-32), dış gönderim kilidinin açıkları (G-3, G-4, G-5). Koşulun sağlandığına avukat karar verir.

## 7. Farkın kapsamı, sır ve hijyen

- Değişen yedi dosya: tarayıcı, iki günlük, iki vitrin (yalnız test sayısı), test belgesi işaretçisi, bir test
  dosyası. Kanca ağı, ilan dosyaları, CI, `.gitignore`, gizlilik ve denetim betikleri, `pipeline_kayit.py`,
  `tools/`: fark boş.
- Tarayıcıda dört fark bloğu: plaka gövdesinin tek kaynağa alınması ve eş desen, öncül deseni, yeni tarama
  işlevi, çağrı yeri. Plaka deseni aynı; Layer 0'ın öbür kolları ve adres tarayıcısı değişmedi.
- İçe aktarma satırları aynı; sıcak yola yeni modül yok.
- Eklenen 116 satır ve 69 satırlık commit iletisi: sır, belirteç, mutlak yol, TCKN, IBAN, telefon, adres deseni
  0 (tek eşleşme iletideki standart katkı satırıdır); görünmez karakter 0; ağ, süreç, dinamik kod ilkeli 0.
  Plaka ve sıra numarası biçimli 12 örnek türü sentetik kurgudur.

## 8. Güncel öneri — ŞARTLI PUSH (yalnız kayıt koşulları)

**Push'tan ÖNCE:**

1. **G-2.** `KARAR.md` kesinleşir; §6 madde 1 aynen kalır; kayıt commit'ine girer.
2. **Son HEAD.** Kayıt commit'i betik, test, kanca, ilan ve CI dosyası içermez; temiz kopyada CI ayarıyla tam
   süit yeşildir.

İkisi yerine geldiğinde önerim **PUSH**'tur. Bu iki koşulu orkestranın ölçümü kapatır; yeni bir güvenlik turu
gerekmez. Push kararı avukatındır.

**Kapanan:** G-25, G-26 (`6013543` için), G-28, G-29; önceki turdan G-17, G-18.

**Push'tan sonra olabilir:** G-27, G-30, G-31, G-32, G-33, G-34; önceki raporlardan G-19 artığı, G-21, G-22,
G-23, G-3, G-4, G-5 ve heyet tanımındaki ölçüt metni. G-24 ve ilk rapordaki NOT'lar onarım defterinde kalır.

**Kurulu kopyaya alma:** bu fark kurulu kopyadaki geniş muafiyete göre iyileşmedir (tahmin: kurulu kopya
okunmadı). Karar avukatındır.

## 9. Ölçülmeyenler

- Gerçek UDF yazıcısıyla tam süit. Linux ve Python 3.12/3.13. Canlı oturum davranışı. Saha sıklığı.
- ESAS'ın 71 sorgusu ("37 → 37"), beyandaki 2.576 zincir kurgusu ve 54 bozma denemesi: kümeler elimde yok.
  Kendi kümelerim aynı yönü gösteriyor (82 meşru kurgu 59 → 59; 12 saf zincir 12 → 12).
- Kayıt commit'i ve kesinleşmiş `KARAR.md`: henüz yok; §6 bir düzen değerlendirmesidir, ölçüm değildir.
- Kurulu kopya okunmadı.

## 10. Commit'lenmemiş işler (karar dışı, bekliyor)

Çalışma ağacında başka oturumlara ait değişiklik var: `README.md`, `SOZLUK.md`, `plugins/ortak-avukat/README.md`
(değişmiş); `docs/` altında beş izlenmeyen belge ve heyet klasörü (taslak `KARAR.md` dahil). Bunlardan yalnız
`KARAR.md`'nin yer tutucu sayısına ve §6 madde 1 satırına baktım (§6 için); hiçbirini değiştirmedim,
denetlemedim. Depoda bu turda yazdığım tek dosya bu rapordur.
