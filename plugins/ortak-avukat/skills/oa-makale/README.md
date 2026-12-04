# oa-makale

*Ortak Avukat ailesi · v3.26 · bir `oa-*` parçası (hat dışı)*

Büro sitesi, bülten ya da dergi için Türk hukukunda doğrulanmış makale ve karar notu yazım
yöntemi. Yazan ile doğrulayan ayrıdır: yazar ayrı bir çalışma alanında yazar; bağımsız okuyucu
her hukuki önermeyi resmî kaynaktaki tam metinden yeniden doğrular, metni düzeltmez, bulguyu
ENGEL / ÖNEMLİ / KÜÇÜK diye yazar. Turlar ENGEL kalmayana dek sürer. Taslak karar
materyalidir; yayın avukatın açık onayıyla ayrı bir adımdır.

## Konum

Hat dışı bağımsız parça: `oa-pipeline`'ın dava akışında çağrılmaz. Makale işinde tek başına ya
da `oa-ictihat`, `oa-kontrol`, `oa-gizlilik` ile çalışır.

## Deterministik scriptler

Yok. Biçim ve alıntı birebirliği için deterministik bir kapı önerilir (SKILL.md §5); kapı her
büronun kendi aracıdır ve hukuki isabete karar vermez.

## Referanslar

- `references/yazar-brifingi.md`
- `references/okuyucu-brifingi.md`
- `references/degisiklik-gunlugu.md`

## Nasıl çalışır

`/ortak-avukat:oa-makale` ile ya da "makale yaz", "karar notu yaz", "makaleyi denetle" gibi
isteklerle çağrılır.

## Teyit kanalı (resmî kaynak beyaz listesi)

Teyit yalnız resmî portallardandır; eklenti üçüncü taraf MCP sunucusu ilan etmez. Beyaz liste:
[resmî kaynaklar](../ortak-avukat/references/resmi-kaynaklar.md).

Kurulum ayrıntısı ve ailenin tamamı için: [plugin README](../../README.md).

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.
