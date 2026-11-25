# KURGUSAL PROVA DOSYASI

**Bu klasördeki her şey UYDURMADIR.** Kişiler, kurumlar, mahkeme, karar, tarihler ve olaylar gerçek
değildir; hiçbir gerçek dosyadan alınmamıştır. Tarihler bilerek 2093–2099 yıllarındadır.

## Ne işe yarar

Sistemin gerçek dosyalarla yapılan saha sınamaları kamuya yazılamaz (meslek sırrı). Bu klasör,
hattın her sürümde aynı dosyada baştan sona koşturulabilmesi ve sürümler arası gerilemenin
görülebilmesi için vardır. `tests/test_kurgusal_dava_provasi.py` deterministik motorları bu
dosyada zincirleme koşturur.

## Uyuşmazlık (özet)

Müvekkil **davalı kiracıdır**. Kiraya veren, iki döneme ait kira bedeli için ilamsız icra takibi
başlatmış, müvekkil süresinde itiraz etmiş, kiraya veren itirazın iptali davası açmıştır.

- Görev: kira ilişkisinden doğan alacak davasına sulh hukuk mahkemesi bakar (HMK m.4/1-a);
  yargılama basittir (HMK m.316/1-a). Dava dilekçesi 02.03.2099'da tebliğ edilmiştir → cevap
  süresi iki haftadır (HMK m.317/2; süre kataloğunda `hmk_cevap_basit`).
- Dava şartı: kira ilişkisinden kaynaklanan uyuşmazlıkta dava açılmadan önce arabulucuya
  başvurulması dava şartıdır (6325 sayılı Kanun m.18/B). Karşı tarafın dava dilekçesinde
  arabuluculuk tutanağı yoktur → **dava şartı itirazı** (usul önce gelir).
- 2093 yılı Haziran dönemi kirası: muacceliyetinden takibe kadar beş yıldan fazla geçmiştir →
  **zamanaşımı def'i** (TBK m.147).
- 2098 yılı Haziran dönemi kirası: banka havalesiyle ödenmiştir → **ödeme def'i** (Ek-2 dekont).

Normlar resmî kanun metninden teyit edilmiştir (teyit kaydı gelişim defterindedir). Dosya
uydurmadır; bu özet bir hukuki görüş değil, provanın senaryosudur.

## Klasör

- `001_…` – `005_…`: dava evrakı (UYAP sıra adıyla).
- `emsal/`: kurgusal karar metni. Prova sırasında `_oa/teyit/dokum/` altına konur.
- `prova/`: vakıa matrisi, işaretli taslak, kusurlu taslak, revize sözleşme ve ölçüt cetveli taslağı.

## İki sınır

1. **Ölçüt cetvelini avukat yazar.** `prova/OLCUT-CETVELI-TASLAK.json` bir TASLAKTIR; avukat
   onaylamadan `olcut_cetveli.py` onunla sonuç üretmez.
2. **Ölçüm yalnız bu klasörde yapılır.** `olcut_cetveli.py` bu dosyayı (KURGUSAL-DOSYA.md)
   görmediği klasörde çalışmaz; gerçek dosyanın çıktısına hükmü avukat verir.

Motorları bu klasörün İÇİNDE koşturmayın: çalışma evrakı (`_oa/`) oluşur. Klasörü geçici bir yere
kopyalayıp orada koşturun.
