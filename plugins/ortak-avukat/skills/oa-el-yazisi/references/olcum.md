# oa-el-yazisi — Ölçümler

**NEDEN VAR:** SKILL.md'de "ölçülmeyen başarı oranı söylenmez" yazar; bu sayfa ölçüleni, nasıl ölçüldüğünü ve neyi
kanıtlamadığını taşır.

## 2026-12-25 — gerçek el yazısı sayfaları

**Ne ölçüldü:** herkese açık bir Türkçe OCR ölçüm kümesinden 12 el yazısı sayfası (977 kelime). Doğru metinleri kümeyle birlikte gelir. Sayfaların lisansı yazılı olmadığı için depoya konmadı. Karşılaştırmada
büyük-küçük harf, noktalama ve biçim işareti sayılmaz.

| Aynı 12 sayfa | Yanlış kelime | Yanlış harf |
|---|---|---|
| Tesseract (Türkçe, `oa-ingest`'in motoru) | %87,1 | %59,9 |
| **Bu parça** (birinci okuma, metne yazılan) | **%12,9** | **%5,8** |
| Bu parçanın ikinci okuması (yalnız karşılaştırma için) | %14,0 | – |

Sayfa sayfa yanlış kelime oranı %0 ile %26 arasında değişti: düzgün el yazısında bir-iki kelime, sıkışık ya da formüllü
sayfada dörtte bir.

**İşaret neyi yakalıyor:** metindeki yanlış kelimelerin %43'ü `[?…?]` işaretinin içindeydi; işaretlenen kelimelerin %56'sı
gerçekten yanlıştı. **İşaretsiz kelimelerin %6,5'i de yanlıştı.** Yani işaretsiz yer temiz demek değildir; ad, tarih, tutar,
süre ve olumsuzluk her durumda asıl görüntüden okunur.

Sayılar parçanın aleyhine biraz yüksektir: iki sayfada doğru metin çizimin içindeki yazıları ve bir tabloyu içermiyor, modelin
onları okuması da "yanlış" sayıldı. Düzeltilmedi, olduğu gibi yazıldı.

**Süre:** sayfa başına iki okuma birlikte ortalama 118 saniye (en kısa 72, en uzun 174). Intel Core Ultra 7 255H, tümleşik
grafik birimi, 32 GB bellek; ölçüm sırasında bilgisayarda başka ağır işler de çalışıyordu.

## Ölçümün değiştirdiği iki karar

- **İkinci okumanın ölçeği.** İlk ayar iki okumaya sabit iki tavan (2048 ve 1400 görüntü parçası) veriyordu. Küçük sayfa ikisinin
  de altında kaldığı için motor aynı görüntüyü iki kez okudu; yanlış içeren ilk altı sayfanın beşinde tek
  yanlış bile işaretlenmedi.
  Şimdi ikinci okuma sayfanın kendi boyunun %60'ıyla yapılır.
- **Görüntü bölümü işlemcide.** Intel tümleşik grafik biriminde görüntü bölümü 87 saniyede bitmedi, işlemcide 17-24 saniye sürdü.
  Metin üretimi grafik biriminde kalır.

## Ne kanıtlamaz

- 12 sayfa küçük bir örnektir; çoğu düzgün yazılmış ders notudur, hiçbiri adliye evrakı değildir. Aceleyle yazılmış duruşma
  notu, tebliğ şerhi ya da senet arkasında oran daha kötü olabilir (ölçülmedi).
- `kur --motor islemci` ile (grafik birimsiz) süre ve doğruluk ölçülmedi.
- İkinci okumanın %60 ölçeği bu 12 sayfada denenerek seçildi; işaret oranları başka sayfalarda biraz düşebilir.
