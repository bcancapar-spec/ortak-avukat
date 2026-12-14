# Ajan raporu — orkestra oturumu: üç commit ve push öncesi durum (2026-12-14)

**Dal:** `guncelleme/0.6.0-promptlar` · **HEAD:** `a3b4da4` · **Taban:** `origin/main` = `7fff41d` · **Ortak ata:**
`ceffae2` · **Kapsam:** `origin/main..HEAD` — 11 commit; `origin/main...HEAD` 135 dosya, +18289/−498 · **Push:** yok;
dal uzakta yok. Bu dosya beyandır; heyet ağaçta doğrular.

## Avukat talimatları (2026-12-14, bu oturuma doğrudan)

1. "Sayıyı ya da kapsamı daraltan üç yapıyı kodun içinden tamamen kaldıralım" → `a3b4da4` (kod kısmı).
2. İki istem satırındaki sayı çıpası için "Evet, kaldır" → `a3b4da4` (metin kısmı).
3. "işle ve push et github'a ardından yerel plugin ile eşle" → bekleyen iş üç commit'e ayrıldı; push'tan önce bu heyet
   koşumu yapılıyor (yerleşik kural: tek BLOKLAYICI push'u durdurur).

## Heyetin bilmesi gereken iki durum

- **İlk sekiz commit heyet görmedi.** `3342911`, `239b1f1`, `218a6b3`, `021b91d`, `98a61c8`, `de38cdb`, `cbc6ed4`,
  `d1e2d7a` (2026-11-24 … 2026-12-05) yereldeydi. `d1e2d7a` iletisi kendisi söyler: "Karşı görüş turu ve heyet
  yapılmadı — push'tan önce gerekir." Bu koşumun kapsamı on bir commit'in tamamıdır.
- **Dal `main`'den ayrıştı.** `origin/main`'de bu dalda olmayan beş commit var (`c8a8b7a`, `20573ec`, `f583d99`,
  `348c21c`, `7fff41d`: oa-makale ve görsel örtü sınama kurgusu, PR #12 ve PR #13). Push hedefi `main` değil, aynı adlı
  yeni uzak daldır; PR açılmayacak. Kuru birleştirme denemesi (`git merge-tree`, ağaca dokunmaz) dört dosyada çatışma
  gösteriyor: `CHANGELOG.md`, `README.md`, `plugins/ortak-avukat/README.md`, `tests/README.md`. `main`'e birleştirme
  bu koşumun konusu değildir.

## `9b263c4` — CI ayarında kırmızı kalan teslim makbuzu testi (kurgu düzeltmesi)

1 dosya, +8/−1 (`tests/test_teslim_makbuz.py`). Push öncesi kapılar CI'nin ayarıyla (`OA_TEST_UDF_YAZICI=0`)
koşturulunca `test_teslim_sonrasi_taslak_degisince_sha_uyumsuz_denetle_engeller` kırmızı çıktı. Commit commit ölçüm
(aynı test, aynı ayar): `ceffae2`, `3342911`, `239b1f1`, `218a6b3` → `1 passed`; `021b91d`, `98a61c8`, `de38cdb`,
`cbc6ed4`, `d1e2d7a` → `1 failed`. Kök neden kurguda: taslak dava köküne yazılıyordu; UDF adımı atlanınca bayat künye
kapısı onu "künyede olmayan evrak" sayıyor, `--isle` sha kapısına varmadan reddediliyordu. Onarım: kurgu taslağı
`_oa/cikti` altına yazar. Ürün kodu değişmedi. Sonuç: aynı test iki ayarda `1 passed`; dosyanın tamamı CI ayarıyla
`25 passed, 2 skipped`, gerçek yazıcıyla `27 passed`. Doğrulanamayan: gerçek yazıcılı ortamda kökteki taslağın hangi
yoldan muaf kaldığı kod okumasıdır, ayrıca ölçülmedi; Linux koşucusunda ölçülmedi. Açık soru (avukat kararı):
`--udf-yok` ile kökte bırakılan taslağın bayat künye kapısına takılması istenen davranış mı.

## `1078bfb` — dilekçede açılı tırnak yasağı

13 dosya, +425/−24. Avukat talimatı (2026-12-08): açılı tırnak dilekçede kullanılmaz. `alinti_kur.py` alıntıyı hep düz
çift tırnakla sarar, pasaj içindeki çift tırnak türevlerini tek tırnağa indirir (`--json` şema sürümü 2).
`dilekce_denetim.py` yeni kapı [Q]: mahkemeye giden metinde açılı tırnak BLOK (çıkış 1); alıntı içi muaf değil; avukat
istisnasıyla açılmaz. Kural `oa-dilekce` ve `oa-kontrol` beceri metinlerine, `buro-yazim-sekli.md`ye işlendi. Testler:
`tests/test_dilekce_tirnak_kurali.py` (13), `tests/test_alinti_kur.py` (+3; bir kilit bilinçli tersine çevrildi).
OA-SUIT-SAYISI 4837 → 4853. Kapılar (bu commit'in temiz geçici kopyasında): tam süit CI ayarıyla
`4840 passed, 12 skipped`; gerçek yazıcıyla `4851 passed, 1 skipped`; zamanlama `1 passed`; ruff temiz; aile TEMİZ;
künye güncel. Sınır: `udf_yaz.py` doğrudan çağrılırsa ayrı denetim yok; eski taslak kendiliğinden çevrilmez; canlı
oturumda gözlenmedi.

## `a3b4da4` — sayı ve kapsam sınırı yok

19 dosya, +1193/−161. Üç yapı koddan kalktı: (1) sonraki tura yalnız ilk üç denetim uyarısının taşınması
(`pipeline_kayit.py`, `SON_DENETIM_ILK` silindi); (2) çapraz denetimin halka başına yalnız ilk dosyayı okuması
(`capraz_denetim.py` `_dosyalari_bul`, yinelenebilir `--graf/--vakia/--kiyas`; `pipeline_kayit.py` önbellek şeması 2,
anahtar her dosyanın içerik özeti); (3) kıyas motorunun dosya başına tek kıyas kurması (`kiyas_denetim.py` `kiyaslar`
listesi; çıkış 0 sözleşmesi değişmedi). `motor_koprusu.py` motor başına tek girdiyle koşmayı sürdürür, ek girdiyi
adıyla söyler. İki istem metni: kanun yolu GİRİŞ'inde "2-3 taşıyıcı dayanak" ve büro yazım şeklinde "A, B, C…
başlıkları" sayı çıpası kalktı (`oa-dilekce/SKILL.md`, `kanun-yolu-mimari-playbook.md`, `buro-yazim-sekli.md`).
Testler: `tests/test_sayi_ve_kapsam_siniri_yok.py` (31); iki eski kilit yeni sözleşmeye göre değiştirildi
(`test_teslim_makbuzu_dogrulugu.py`, `test_v0518_zincir_capraz.py`). OA-SUIT-SAYISI 4853 → 4884. Bozma denemesi: 14 kod
mutasyonunun 14'ü, 6 metin mutasyonunun 6'sı yakalandı. Kapılar (commit öncesi çalışma ağacı): tam süit CI ayarıyla
`4871 passed, 12 skipped`; gerçek yazıcıyla `4882 passed, 1 skipped`; zamanlama `1 passed`; ruff temiz; aile TEMİZ;
künye güncel. Sıcak yol: `hook_olc --gercekci` hook-prompt 101.0 ms, hook-denetle 122.0 ms, "ağır modül YOK" (yalnız
çalışma ağacı); ikinci Stop çağrısının iş sayımı `d1e2d7a` ↔ çalışma ağacı (cProfile): JSON ayrıştırma 27 ↔ 27, dosya
açma 74 ↔ 74, sha256 23 ↔ 23, dizin listeleme 16 ↔ 19, toplam çağrı 88.315 ↔ 88.968.

Doğrulanamayanlar: modelin başlık ve dayanak sayısı davranışı ölçülmedi (testler metni ve betik davranışını kilitler);
iki dal arasında duvar saati kıyası makine yükü yüzünden geçersizdi, `docs/PERFORMANS-STATUS.md`'ye sürüm tablosu
eklenmedi (CLAUDE.md sürüm defteri kuralı: sessiz makinede yeniden alınmalı); yarışan norm biçimindeki kıyasta yalnız
seçilen önerme denetlenir (önceden de böyleydi, onarılmadı); hiçbiri canlı oturumda gözlenmedi.

## Onarım turu (heyet raporlarından sonra, aynı gün)

Bu bölüm üç üye raporunu verdikten sonra yazıldı; üyelerin ilk koşumda görmediği iştir. İki kod commit'i ilgili üyelere
yalnız fark üzerinde doğrulatıldı ([../04-dogrulama-guvenlik.md](../04-dogrulama-guvenlik.md),
[../04-dogrulama-esas.md](../04-dogrulama-esas.md)).

### `b6264a3` — uyarı listesi kancanın bağlam tavanına göre kurulur (ESAS E-3; önce kırmızı test)

7 dosya, +158/−14. `a3b4da4` uyarı listesinden üç uyarı sınırını kaldırmıştı; liste kullanıcı turu kancasında BELGE
GÜVENLİK KAPISI bloğunun önünde durduğu için çok uyarılı dosyada o bloğu bağlam tavanının (10.000 karakter; kodun kendi
beyanı) dışına itebiliyordu (ESAS deneyi: 38 uyarıda 10.276 karakter; orkestra kurgusu: 60 uyarıda 15.066). Onarım:
`pipeline_kayit.py` `KANCA_BAGLAM_TAVANI`; `hook_prompt` listeyi yerinde bırakır, metnini en sonda öbür bloklardan ve
ayraçlardan artan payla kurar; `_son_denetim_hatirlatmasi(kok, butce)` sığanı adıyla basar, sığmayanı sayar ve okunacak
yeri söyler. Sayı sınırı geri gelmedi. Testler: `tests/test_sayi_ve_kapsam_siniri_yok.py` +6 (37); üçü önce kırmızı
görüldü; yedi bozma denemesinin yedisi yakalandı. OA-SUIT-SAYISI 4884 → 4890. Kapılar: tam süit CI ayarıyla `4877
passed, 12 skipped`; gerçek yazıcıyla `4888 passed, 1 skipped`; zamanlama `1 passed`; ruff temiz; aile TEMİZ; künye
güncel; sıcak yolda "ağır modül YOK". Pay verilmeden çağrıda eski ve yeni işlevin çıktısı 12 kurguda bayt bayt aynı.
Doğrulanamayanlar: tavan değeri platformda yeniden ölçülmedi; öbür blokların toplamı tek başına tavanı aşarsa toplam
yine aşar (kurgusu yapılmadı); açılış kancası kapsam dışı; canlı oturumda gözlenmedi.

### `4623f8f` — Layer 0 plaka muafiyeti dar bağlama indirildi (GÜVENLİK G-1, BLOKLAYICI; önce kırmızı test)

7 dosya, +129/−18. `oa_hafiza.py` `_plaka_hukuki_baglamda_mi` üç koşulu birlikte ister: harf grubu yalnız kanun ya da
daire kısaltması (`_HUKUKI_KISALTMALAR`, tek kaynak); hemen önceki sözcük kısaltma, yüksek merci adı ya da madde
sözcüğü; hemen ardından plaka ya da taşıt sözcüğü gelmez. Kurumsal sözcük kümesi (ad-soyad sezgisi) değişmedi. Fark
ölçümü (sentetik; 115 öncül × 27 harf grubu = 3.105 kurgu, ardında "plakalı araç"): plaka bulgusu ana dalda 3.105,
onarımdan önce 27, onarımdan sonra 3.105. Ardında sözcük olmadan: 3.105 / 27 / 2.030; muaf kalan 1.075 kurgunun tamamı
üç sınıflı öncül ve kısaltma harfi taşır. Dokuz meşru hukuki atıf kurgusu önce de sonra da temiz. Testler:
`tests/test_layer0_hukuki_metin.py` §3b +29 (78); 22'si önce kırmızı görüldü, yedisi ters yön bekçisi; on üç bozma
denemesinin on üçü yakalandı. OA-SUIT-SAYISI 4890 → 4919. Kapılar: tam süit CI ayarıyla `4906 passed, 12 skipped`;
gerçek yazıcıyla `4917 passed, 1 skipped`; zamanlama `1 passed`; ruff temiz; aile TEMİZ; künye güncel; sıcak yolda
"ağır modül YOK". Doğrulanamayanlar: ardında sözcük olmayan üç sınıflı öncüllü dizi daire atfıyla aynı biçimdedir ve
muaf kalır; "aracı" iki anlamlıdır (şüphe plaka lehine); gönderim öncesi web kapısı plaka tanımaz (miras); canlı
oturumda gözlenmedi.

### `f9fcbd3` — plaka muafiyeti yalnız kurulu atıf biçimine (ESAS E-10; GÜVENLİK G-17, G-18; önce kırmızı test)

Doğrulama turunda iki üye `4623f8f`'ten sonra da gerçek plakanın aklandığını ölçtü; GÜVENLİK bunun push'tan önce
kapanmasını şart koştu. 7 dosya, +239/−26. `oa_hafiza.py` `_plaka_hukuki_baglamda_mi` iki kurulu biçimden birini
ister: kanun maddesi zinciri (öncül madde sözcüğü ya da BÜYÜK harfli kanun kısaltması; harf grubu kanun kısaltması;
sondaki sayı sıfırla başlamaz, 1535'i aşmaz) ya da daire atfı (öncül yüksek merci adı ya da BÜYÜK harfli merci
kısaltması; harf grubu HD, CD, İD; sondaki sayı yıl + esas kuyruğu, gün + tarih kuyruğu ya da yıl). Öncül tam
sözcüktür (sol sınır, şapkalı harf); taşıt sözcüğü her ayracın ve köprü sözcüklerinin ardında da aranır; daire
kısaltması öncül değildir; kısaltma kümesi tek kaynakta üç sınıftır. Fark ölçümü (sentetik; `de38cdb` / `b6264a3` /
`4623f8f` / `f9fcbd3`): ESAS'ın 13 gerçek plaka biçiminden yakalanan 13 / 5 / 8 / 13; 11 doğal cümlesinden 11 / 1 /
2 / 11; 8.850 kurguluk ızgarada kuyruksuz dizide 8.850 / 300 / 5.625 / 8.318 (kalan 532'nin tamamı madde zinciri
biçiminde), dört köprü kuyruğunda 8.850 / 300 / 5.625 / 8.850; kuyruktan eşleşen on üç öncüllü 325 kurguda
(`de38cdb` / `4623f8f` / `f9fcbd3`) 325 / 25 / 325. Ters yön: ESAS'ın 71 meşru sorgusundan temiz kalan 7 / 58 / 38 /
37. Testler: `tests/test_layer0_hukuki_metin.py` §3c, §3d +85 (163); 32'si ve değişen bir küme testi önce kırmızı
görüldü, 9'u ters yön bekçisi, 44'ü sonradan eklenen sınır ve kök kilidi; 44 bozma denemesinin 44'ü yakalandı.
OA-SUIT-SAYISI 4919 → 5004. Kapılar: tam süit CI ayarıyla `4991 passed, 12 skipped`; gerçek yazıcıyla `5002 passed,
1 skipped`; zamanlama `1 passed`; ruff temiz; aile TEMİZ; künye güncel; sıcak yolda "ağır modül YOK". Süit ölçümü
çalışma ağacında alındı; ağaçta ayrıca commit'lenmemiş vitrin taslağı ve heyet klasörü vardı. BU BEYAN TEMİZ KOPYA
İÇİN YANLIŞTIR (GÜVENLİK G-26): commit'in kendisi temiz kopyada CI ayarıyla `1 failed, 4990 passed, 12 skipped` verir —
vitrin dosyaları kısmi sahnelenirken sayaç satırındaki test sayısı eksik alındı; `6013543` ile giderildi. Doğrulanamayanlar:
kurulu biçimi taşıyan gerçek plaka muaf kalır ("madde 34 BK 123 ele geçirildi", "Yargıtay 34 HD 2019"); ardıl bakışı
araya giren sayıyı atlamaz, listede olmayan taşıt adlarını ve öndeki plaka sözcüğünü görmez; yanlış alarm sınıfları
ve ret iletisi (E-9) açık; saha sıklığı ölçülmedi; canlı oturumda izlenmedi.

### `6013543` — muaf atıf ardındaki plakayı yutamaz (GÜVENLİK G-25, G-26, G-28, G-29; önce kırmızı test)

GÜVENLİK ikinci doğrulamada `f9fcbd3`'ü kapalı buldu, ama üç şey ölçtü: plaka taraması çakışmasızdı ve muaf madde
zinciri ardından gelen gerçek plakanın il kodunu madde numarası diye tüketiyordu (G-25; `cbc6ed4`'ten beri, beyansız);
şapkalı yazılmış madde sözcüğü öncül olmuştu (G-28); `f9fcbd3` temiz kopyada bir kırmızı veriyordu (G-26). 7 dosya,
+116/−8. `oa_hafiza.py`: tarama `_muaf_olmayan_plaka_var_mi` işlevine alındı — muaf eşleşmeden sonra o eşleşmenin
sondaki sayısından yeniden başlar (bitişik yazımda sol sınırsız eş desenle); öncül deseninden şapkalı harfler çıktı.
İki vitrindeki test sayısı işaretçiyle birlikte commit'lendi. Fark ölçümü (sentetik; ana dal / `4623f8f` / `f9fcbd3` /
`6013543`): yutma ızgarası (10.080 kurgu) 10.080 / 0 / 4.032 / 10.080; bitişik yazım (6.048) 6.048 / 0 / 0 / 6.048;
şapkalı madde sözcüğü (192) 192 / 192 / 0 / 192; 2.576 saf madde zinciri üç dal sürümünde de temiz; 200.000 rastgele
sorguda geri adım 0, eklenen bulgu 64, ana dalın temiz dediği yerde bulgu 0. Testler: §3e +16 (179); 8'i önce kırmızı
görüldü, 3'ü ters yön bekçisi, 5'i kırmızı görülmedi (bozma kilidi); 54 bozma denemesinin 54'ü yakalandı.
OA-SUIT-SAYISI 5004 → 5020. Kapılar bu kez COMMIT AĞACININ TEMİZ KOPYASINDA koşuldu (ağaç özeti commit'inkiyle aynı):
CI ayarı `5007 passed, 12 skipped`; gerçek yazıcı `5018 passed, 1 skipped`; zamanlama `1 passed`; ruff temiz; aile
TEMİZ; künye güncel. Sıcak yol çalışma ağacında ölçüldü ("ağır modül YOK"). Bedeller ve doğrulanamayanlar: yeni yanlış
alarm sınıfı (zincirin son numarasının ardından boşlukla iki ya da üç harfli BÜYÜK kısaltma ve sayı); çok atıflı uzun
metinde süre 618 ms → 1.062 ms (karesel büyüme önceden var; paylaşımlı makine, tek ölçüm); beyanlı artık değişmedi;
canlı oturumda izlenmedi.

### Kayıt commit'i (USUL şart 1 ve 2; kod yok)

`STATUS.md` ve `YOL-HARITASI.md` notu; `CHANGELOG.md`'ye `9b263c4` kaydı, heyet koşum paragrafı ve bir sayı düzeltmesi
("4778" → "4779"); oa-pipeline değişiklik günlüğüne `9b263c4` satırı; vitrin ve sözlükte Layer 0 lafzı (iki README,
`SOZLUK.md`); üç üye raporu, dört doğrulama raporu (ESAS bir, GÜVENLİK üç) ve [../KARAR.md](../KARAR.md). Betik, test,
kanca, ilan ve CI dosyası içermez. Yarım yazım artığı sayısındaki ayrışmanın ("on" ↔ "üç") kaynağı doğrulanamadı; açık
kalem olarak yazıldı. Vitrin lafzı avukatça onaylanmadı — avukat kuralın değişmesini istedi; vitrin ağacın bugünkü
hâlini anlatır (karar belgesi §6). Süit bu commit'in ağacının temiz kopyasında koşulur; sonucu commit iletisindedir.

## Commit'lenmemiş iş

Beş izlenmeyen belge (`docs/` altında bir istem denetimi raporu, bir saha raporu ve PDF'i, bir plan taslağı ve PDF'i).
Bu oturumun ürünüdür, karar dışıdır, push'a girmez; depoya alınıp alınmayacağı avukatın ayrı kararıdır.
