# oa-el-yazisi

*Ortak Avukat ailesi · v3.26 · bir `oa-*` parçası (hat dışı)*

El yazılı ve zor taranmış evrakı **yalnız bu bilgisayarda** okur. `oa-ingest`'in boş bıraktığı
sayfaları tamamlar. Her sayfa iki kez okunur; ayrılan yer `[?bu veya şu?]` ile görünür; çıktı her zaman TASLAK damgalıdır ve
ad, tarih, tutar, süre, olumsuzluk asıl görüntüden doğrulanır.

## Üç adımda

```bash
python scripts/el_yazisi.py kur            # indirme komutlarını yazar (yaklaşık 3,3 GB), ineni doğrular
python scripts/el_yazisi.py oku "<evrak ya da klasör>"
python scripts/el_yazisi.py durum
```

Ya da sohbette: "Bu tutanaktaki el yazısını oku."

## Deterministik script

`scripts/el_yazisi.py` — inen dosyayı doğrular (sabit sürüm, SHA-256), sayfayı görüntüye çevirir, yerel
modele iki kez okutur, iki okumayı karşılaştırır, tekrar döngüsünü ve yarım sayfayı ayırır. Ağ kullanmaz. Gereken
kitaplıklar: `pymupdf`, `pillow`.

## Referanslar

- `references/olcum.md`
- `references/degisiklik-gunlugu.md`

## Üçüncü taraf

Model MoganOCR-TR-1.5 (moganai, Apache-2.0), motor llama.cpp (ggml-org, MIT). Bu depoda taşınmazlar.

Kurulum ayrıntısı ve ailenin tamamı için: [plugin README](../../README.md).

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.
