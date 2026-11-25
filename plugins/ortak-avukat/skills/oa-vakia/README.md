# oa-vakia

*Ortak Avukat ailesi · v3.26 · bir `oa-*` parçası*

Ortak Avukat sisteminin VAKIA/DELİL YÖNETİM parçası. Bir dosyanın olgu ve delil tarafını disipline eder: olayların kronolojisini kurar, her iddiayı dayandığı delile eşler, ispat boşluklarını ve hiçbir iddiaya bağlanmamış (yetim) delilleri yakalar, dosyayı tasnif eder. "Olayları sıralayalım", "kronoloji çıkar", "hangi delil neyi ispatlıyor", "ispat yükü", "dosyayı düzenle/tasnif et", "elimizde ne var" → kullanıcı açıkça istemese bile bir dosya analiz edilirken veya dilekçe öncesi tetikle. Hukukta güçlü olan sistemin olgu/delil yarısını tamamlar. Deterministik motor (bundled script) kronoloji + iddia↔delil matrisini ve boşluk denetimini üretir. Bağımsız çalışır; `oa-interview` (olgu toplama), `oa-dilekce` (vakıa anlatımı/deliller), `oa-antitez` (ispat/delil cephesi) ile takım oynar.

## Deterministik scriptler

- `scripts/vakia_matris.py`
- `scripts/kronoloji_cizelge.py` (vakıa matrisi ve illiyet grafından, her satırı delile bağlı kronoloji çizelgesi ve ilişki cetveli — dış çıktı eki)
- `scripts/ozne_eslestirici.py` (özne eşleştirme — v0.5.18: BAGLA yalnız yapısal eşdeğerlikte; Türkçe katlama, parça-bazlı skor ≥0.80 → AVUKATA-SOR, `tur` farklıysa BAGLA asla)

> Scriptler modelin muhakemesini **denetler** (eksiksizlik/tutarlılık); model kurar, script sağlamasını yapar.

## Referanslar

- `references/degisiklik-gunlugu.md`

## Nasıl çalışır

`ortak-avukat` çekirdeği tetiklendiğinde `oa-pipeline` bu parçayı otomatik zincire sokar (elle seçmeye gerek yok). Tek başına `/ortak-avukat:oa-vakia` ile de çağrılabilir.

## Teyit kanalı (resmî kaynak beyaz listesi)

Ailenin içtihat/mevzuat doğrulaması **resmî portallardan** yapılır; model bu portallara Claude Code'un web araçlarıyla (**WebFetch** tam metin / **WebSearch** keşif) ulaşır. Kurulacak ya da bağlanacak bir sunucu yoktur — eklenti üçüncü taraf MCP sunucusu ilan etmez (2026-10-15 avukat kararı). Teyidin kanıtı resmî portalın adresi ve diske inmiş tam metindir; beyaz liste: [resmî kaynaklar](../ortak-avukat/references/resmi-kaynaklar.md).

Kurulum ayrıntısı ve ailenin tamamı için: [plugin README](../../README.md).

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.
