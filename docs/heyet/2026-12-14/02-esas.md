# Heyet raporu — ESAS üyesi (hukuki yöntem, müvekkil menfaati) — 2026-12-14

**Dal:** `guncelleme/0.6.0-promptlar` · **HEAD:** `a3b4da4` · **Kapsam:** `origin/main..HEAD` (11 commit; 135 dosya,
+18289/−498; ortak ata `ceffae2`). İlk sekiz commit (`3342911` … `d1e2d7a`) daha önce heyet görmedi; son üçü
(`9b263c4`, `1078bfb`, `a3b4da4`) bugünündür. On birinin tamamı okundu. **Kararın anlamı:** aynı adlı yeni uzak
dala push; `main`'e birleştirme ve PR bu koşumun konusu değildir. **Ölçüm ortamı:** oturum çalışma alanında geçici
worktree `heyet-esas` (detached, HEAD `a3b4da4`; iş bitince kaldırıldı) · `py -3.14` (Python 3.14.8) ·
`PYTHONUTF8=1 OA_TEST_UDF_YAZICI=0` · pytest `-p no:cacheprovider`. Deneyler depo dışında, yalnız kurgu veriyle
kuruldu. Hiçbir adrese gidilmedi; dış araç (`npx`, `udf-cli`, `docx2udf`) hiç çağrılmadı.

Ölçü tektir: bu dal sahaya çıkarsa müvekkil hangi kayıptan korunur, hangi kayba açılır (evrak · süre ·
doğrulanmamış bilgi · sır · karşı tarafın gizli tuzağı). Alt ajan raporu BEYAN sayıldı ve ağaçta doğrulandı.
Anayasa m.7 gereği kişi, müvekkil, dosya numarası ve mutlak yerel yol yazılmadı. Başarı olasılığı sayıyla verilmez.
Tam süit ve zamanlama kanaryası usul üyesinindir; burada hedefli kapılar ve depo dışı deneyler koşuldu.

---

## 1. Kapsam

### 1.1 Commit commit: parça · korunan kayıp ekseni · anayasa maddesi

| Commit | Parça | Korunan kayıp ekseni | Madde | Koruma yönü |
|---|---|---|---|---|
| `3342911` | oa-sure / oa-pipeline: okunamayan süre defteri ezilmez, yazım atomik; `DAIRE_RE` ekli daire adı; `alinti_sadakat.py`; müşteki katılma kanun yolu metni; `buro-yazim-sekli.md` | süre; doğrulanmamış bilgi | m.2, m.4, m.5, m.6 | sıkılaştı |
| `239b1f1` | açılış süre nöbeti, sıkıştırma kancası (`hook-sikistirma`); 13 ceza süre kuralı (katalog 63) | süre | m.2, m.5 | sıkılaştı |
| `218a6b3` | `alinti_kur.py`, `olcut_cetveli.py`, `maske_harita.py`, `kronoloji_cizelge.py`, `sozlesme_metin_denetim.py`, `izli_degisiklik.py`; kurgusal dava | doğrulanmamış bilgi; sır; aleyhe dış çıktı | m.0, m.4, m.5, m.6, m.8, m.10 | yeni koruma |
| `021b91d` | alım tamlığı (arşiv içi kayıt, kodlama, kısa OCR sayfası), sayım kimlikle, bayat künye kapısı, okunmayan evrak ve denetim uyarısı modele | evrak | m.1, m.4 | sıkılaştı |
| `98a61c8` | gelen UDF evrakı "makbuzsuz üretim" sayılmaz (künyede VE hat açılışından önce) | evrak; doğrulanmamış bilgi | m.8 | dar daraltma, ters yönü kilitli |
| `de38cdb` | illiyet grafı: derinlik tavanı 200 ve "kesik" işareti, kanonik dışı kategori exit 3, boş graf köprüden geçmez | doğrulanmamış bilgi | m.4, m.8 | sıkılaştı |
| `cbc6ed4` | hat kaydı açılmadan çalışma görünür, kilitli hedefe yazım, Layer 0 yanlış alarmı, yanlış yeşil makbuz, zincir dışı UDF | evrak; sır; doğrulanmamış bilgi | m.8, m.10 | sıkılaştı; Layer 0 dar daraltma |
| `d1e2d7a` | dış gönderim onayı: izin defteri, işlev düzeyinde Layer 0 kapısı, araç öncesi kanca | sır | m.9, m.10 | katı engel yerine avukat onaylı yol (avukat kararı); işlev kapısı yeni |
| `9b263c4` | yalnız test kurgusu (`tests/test_teslim_makbuz.py`) | — | m.8 | ürün kodu değişmedi |
| `1078bfb` | açılı tırnak yasağı: alıntı kurucu, `dilekce_denetim.py` [Q] kapısı | mahkemeye giden metnin biçimi | m.9 | sıkılaştı |
| `a3b4da4` | denetim uyarılarının tamamı taşınır, çapraz denetim halkanın tüm dosyalarını okur, `kiyaslar` listesi, istem metninde sayı çıpası kalktı | doğrulanmamış bilgi ("bakılmadı" ile "temiz" ayrımı) | m.1, m.4 | kapsam genişledi; yan etki E-3 |

### 1.2 Koruma gevşemesi taraması

- **Fail-closed'dan fail-open'a geçiş:** bulunmadı. İki dar daraltma var ve ikisi de ters yönüyle testli:
  `98a61c8` (`_udf_makbuzsuz_uyarisi`: beraberlik, okunamayan damga, bilinmeyen açılış adayı düşürmez) ve
  `cbc6ed4` (Layer 0: karar adresi, kurumsal kısaltma bağlamı; ASCII kişi bağlamı artık yakalanıyor). Yeni
  bayat künye kapısı modül yüklenemezse susar; bu yeni bir kapının eksik kapsamıdır, gevşeme değildir (E-5).
- **Teyit zinciri (m.5):** kısalma yok. `alinti_sadakat.py` ve `alinti_kur.py` zincire halka ekler. Alıntı
  sadakatinin teslim zincirine bağlanmadığı `YOL-HARITASI.md`de açık kalem olarak yazılı.
- **Müvekkil aleyhine dış çıktı (m.6):** `kronoloji_cizelge.py` baştan sona okundu: yalnız tek başına ispat eden
  araçla ya da caiz tanıkla desteklenen ve TANIMLI bir iddiaya bağlı olay çizelgeye girer; iç not süzgeci var;
  ilişki cetveli varsayılan olarak iç belgedir. `buro-yazim-sekli.md` baştan sona okundu: künye, madde, tarih
  ya da olgu taşımıyor; "kendi eksiğimiz dış metne yazılmaz", "sunulmamış antiteze cevap yazılmaz",
  "`KANIT BEKLİYOR` dış metne çıkmaz" korumaları yerinde.
- **Avukat kararının modele kayması (m.9):** `d1e2d7a` kararı modelin beyanından avukatın tıklamasına taşır; yön
  doğrudur. Ancak avukatın RET cevabı kaydedilemiyor ve izin satırı ret sonrasında da geçerli kalıyor (E-1).
- **Sürede geç tarih (m.2):** 13 yeni kuralda adli tatil belirsizliği ERKEN tarihle çözülmüş. Deney E1 ile
  ölçüldü (§1.6).
- **Olguda doğaçlama (m.4):** yeni motorlar olgu üretmiyor; `alinti_kur.py` pasajı kaynaktan kurar, kronoloji
  motoru yeni olay yazmaz.

### 1.3 Hukuki dayanak — değişen norm ve teyit izi

| Yer | Değişen norm / süre | Teyit izi |
|---|---|---|
| `skills/oa-sure/scripts/sure_kurallari.json` (13 kural) ve `hesapla_sure.py` gömülü ikizleri | CMK m.41/1, m.142/1 (üç ay ve bir yıl), m.173/1, m.277/1, m.297/1, m.297/3, m.308/1, m.308/A (bir ay; aleyhe itiraza iki hafta cevap), m.311/1-f; TCK m.73 (altı ay; hakarette iki yıl dış sınır) | VAR: her kayıtta `mcp_teyit_tarihi: 2026-11-24`; oa-sure günlüğü "resmî kanun metninden teyitli (mevzuat.gov.tr, 2026-11-24)" |
| aynı 13 kuralın adli tatil rejimi | CMK m.331/4'ün bu sürelere uygulanması | YOK ve kayıt bunu kendisi söylüyor: `adli_tatil_teyitli: false`, "TEYİT BEKLİYOR … TEMKİNLİ: uzatma YOK (erken tarih)" (E-7) |
| `skills/oa-musteki-vekili/SKILL.md` | CMK m.237/2, m.260/1 (katılma isteği karara bağlanmamış olanın kanun yolu hakkı) | VAR: "Resmî metinden teyit: 2026-11-24, 5271 sayılı Kanun m.237 ve m.260." |
| `skills/oa-sure/SKILL.md`, `oa-mudafii/SKILL.md` | yukarıdaki sürelerin beceri metnine işlenmesi | VAR (katalog kaydına bağlı; aynı tarih) |
| `tests/kurgusal-dava/KURGUSAL-DOSYA.md` | HMK m.4/1-a, m.316/1-a, m.317/2; 6325 s.K. m.18/B; TBK m.147 (prova senaryosu) | VAR: "Normlar resmî kanun metninden teyit edilmiştir (teyit kaydı gelişim defterindedir)"; dosya uydurma olarak işaretli |
| `kanun-yolu-mimari-playbook.md`, `kiyas-rehberi.md`, `illiyet-doktrini.md`, `buro-yazim-sekli.md` | norm ya da süre değişikliği yok (yöntem ve şema metni) | gerekmez |

Teyit izi bulunmayan değişmiş norm ya da süre kuralı saptanmadı; bu nedenle "TEYİT BEKLİYOR" BLOKLAYICI
yazılmadı. Resmî kaynaktan teyidi ben yapmadım (ağ yok; rol gereği). Bkz. §4.

### 1.4 Vitrin dürüstlüğü

Ölçülen ve vitrinle örtüşen: betik sayıları (oa-gizlilik 2, oa-vakia 5, oa-sozlesme 3, oa-kontrol 11),
süre kataloğu 63 kural, kanca olayı 7, `OA-SUIT-SAYISI` 4884 (`tests/test_v0514_vitrin.py` geçti).
Örtüşmeyen tek yer E-2'dir (Layer 0 "katı engel" anlatımı). `CHANGELOG.md` sınırlarını çoğunlukla açık yazıyor;
iki cümlesi ölçümle daraltılmalı (E-1, E-5).

### 1.5 Parça bütünlüğü

Yeni motorların her biri kendi beceri metninde anılıyor ve kendi test dosyasına sahip (`test_alinti_kur`,
`test_alinti_sadakat`, `test_olcut_cetveli`, `test_maske_harita`, `test_kronoloji_cizelge`,
`test_sozlesme_metin_denetim`, `test_izli_degisiklik`, `test_kurgusal_dava_provasi`). Gömülü süre tabloları ile
`sure_kurallari.json` ikizliği testle kilitli (`test_sure_ceza_vekil_kurallari`, `test_v0518_sure` geçti).
Vitrin ve kapsam kapıları geçti (§1.6).

### 1.6 Koşulan kapılar ve deneyler

- Hedefli küme (değişen parçaların 39 test dosyası, `-n 3 -m "not perf"`): `1146 passed, 2 skipped in 80.59s (0:01:20)`.
- Vitrin ve kanal kapıları (`test_v0514_vitrin`, `test_eklenti_vitrini`, `test_teyit_kanali`,
  `test_kanal_bagimsiz_metin`): `82 passed in 12.02s`.
- **E1 (süre):** `cmk_istinaf_cevap`, tebliğ adli tatil içinde → son gün uzatmasız erken tarih; geç okuma yalnız
  karşılaştırma olarak ve "bu GEÇ tarihe GÜVENME" uyarısıyla basıldı. `cmk_tebligname_cevap` + `--yargi hukuk`
  → çıkış 2, "hesap DURDURULDU". `tck_sikayet`, öğrenme ayın son günü → ham bitiş Pazar, son gün Pazartesi
  (kayma uygulandı; E-7).
- **E2 (dış gönderim izni):** E-1'de.
- **E3 (kanca bağlamı):** E-3'te.
- **E4 (bayat künye kapısı):** E-5'te.
- **E5 (maske):** kurgu sorguda dört geçiş maskelendi; süzgeç maskeli metinde hâlâ bulgu görünce çıkış 1,
  "METİN YAZILMADI". Beceri metnindeki "maske engelin yerine geçmez" iddiası ölçümle örtüşüyor.

### 1.7 Alt ajan raporunun doğrulanması (`ajan-raporlari/orkestra-oturumu.md`)

- Doğrulandı: kapsam 11 commit, 135 dosya, +18289/−498; `9b263c4` 1 dosya +8/−1 ve yalnız test;
  `1078bfb` 13 dosya +425/−24; `a3b4da4` 19 dosya +1193/−161; `SON_DENETIM_ILK` sabiti kodda yok (yalnız
  tarihçe yorumunda geçiyor); `OA-SUIT-SAYISI` 4884; çalışma ağacında beş izlenmeyen belge.
- Doğrulanmadı (ölçmedim): tam süit sonuçları, mutasyon sayıları, sıcak yol süreleri (usul üyesinin alanı).
- Raporda bulunmayan: `SON_DENETIM_ILK`in kalkmasının kanca bağlam tavanıyla ilişkisi (E-3).

---

## 2. Bulgular

### E-1 · UYARI · dış gönderim izni soru anında yazılıyor; avukat reddetse de on dakika geçerli kalıyor

- **Yer:** `plugins/ortak-avukat/skills/oa-pipeline/scripts/pipeline_kayit.py:7986-7994` (`_dis_gonderim_sor`:
  önce `istendi` satırı yazılır, sonra "ask" döner); `plugins/ortak-avukat/skills/oa-dilekce/scripts/udf_yaz.py:945`
  (`DIS_GONDERIM_IZIN_OMRU_SN = 600`), `:956-997` (`dis_gonderim_izni_bul`), `:1039` (`_dis_gonderim_kapisi`);
  `pipeline_kayit.py:3096-3129` (`_dis_gonderim_tutarsizlik_uyarisi`: yalnız `istendi` karşılığı OLMAYAN kaydı
  uyarır).
- **Kanıt (deney E2, kurgu dava klasörü, ağ yok):** resmî komut için kanca "ask" döndü ve deftere tek `istendi`
  satırı düştü. Komut hiç koşturulmadı (ret kurgusu). Ardından: `dis_gonderim_izni_bul` aynı özet için geçerli
  izin numarası döndürdü; `_onayli_izin` "ONAYLI DIŞ GÖNDERİM … geçiliyor" yazdı; `_dis_gonderim_kapisi` `None`
  döndürdü (gönderilebilir). Resmî komutu içeren bir sarmalayıcı betiğin yazımı (`Write`) ve çalıştırılması
  (`Bash`) için kanca hiçbir karar üretmedi (ne "ask" ne "deny"). İzin penceresi metni ise şunu söylüyor:
  "REDDEDERSENİZ hiçbir şey gitmez". `CHANGELOG.md:236-239` sınırı "komutu bilerek gizleyen model kanca
  desenlerine takılmaz (işlev kapısı ve denetim uyarısı kalır)" diye yazıyor; ret sonrası pencerede işlev
  kapısı açılıyor ve `istendi` karşılığı bulunduğu için denetim uyarısı da susar. Uçtan uca gönderim ölçülmedi
  (ağ yasak); sarmalayıcı çağrısında platformun kendi genel izin penceresinin çıkıp çıkmadığı ölçülmedi.
- **Müvekkile etkisi:** sırrın sızması (m.10) ve avukat kararının modele kayması (m.9). Avukat "hayır" dediği
  hâlde, kanca desenine takılmayan bir yoldan on dakika içinde yapılan gönderim temiz iz bırakır. Gerçekleşmesi
  kasıtlı dolanan bir model davranışı ister; aynı deponun saha kaydında böyle davranış iki kez ölçülmüştür
  (`CHANGELOG.md:196-200`).
- **Neden BLOKLAYICI değil:** `origin/main`deki durumdan zayıf değil (orada işlev düzeyinde kapı hiç yok, iç işlev
  çağrısı açık); uçtan uca gönderim ölçülmedi; push müvekkilin maruziyetini değiştirmiyor.
- **Önerilen onarım:** açık `istendi` satırı yalnız sorulan araç çağrısı için geçerli olsun: sonraki her kanca
  ateşlemesinde (başka bir araç çağrısının araç öncesi kancası, kullanıcı turu kancası) açık izinler deftere
  `iptal` satırıyla kapatılsın (append-only korunur). Önce kırmızı test: "ask sonrası komut koşmadan ikinci bir
  araç çağrısı gelirse izin bulunmaz". Onarıma kadar `CHANGELOG.md` sınır cümlesi ve `oa-gizlilik/SKILL.md`
  ölçüme göre düzeltilsin. Ayrıca başarısız denemenin izi için bkz. E-4.

### E-2 · UYARI · vitrin "katı engel, kişisel veri taşıyan metin gönderilmez" diyor; kodda onaylı yol var

- **Yer:** `README.md:198-204` ve `:1321-1323` ("UDF teslimde katı engel … Kişisel veri taşıyan metin bu araca
  gönderilmez"); `plugins/ortak-avukat/README.md:121`, `:257`, `:667-669`. Karşılığı: `CHANGELOG.md:202-239` ve
  `plugins/ortak-avukat/skills/oa-gizlilik/SKILL.md:64-72` (onaylı yol).
- **Kanıt:** `d1e2d7a` iki README'de yalnız satır sayısı satırını değiştirdi (`git show d1e2d7a -- README.md`:
  tek satır). İki README'de "dis-gonderim-onayi", "izin penceresi" ya da "onaylı yol" geçmiyor. Kod ise avukat
  izin penceresinde izin verince Layer 0 bulgulu metni `udf-cli`ye gönderiyor (testle kilitli:
  `tests/test_dis_gonderim_onayi.py`).
- **Müvekkile etkisi:** sırrın sızması ekseninde yanlış güvence. Vitrini okuyan meslektaş "metin hiçbir koşulda
  dışarı çıkmaz" sanarak izin penceresini onaylayabilir.
- **Önerilen onarım:** iki README'nin m.10 anlatımına onaylı yol ve sınırları yazılsın (onay avukatın tıklaması,
  sürüme bağlı, tek kullanımlık; betik "evet"i doğrudan öğrenemez). Vitrin kuralı gereği ölçüm ayrıntısı
  `CHANGELOG.md`de kalır.

### E-3 · UYARI · sınırsız "son denetim" bloğu kanca bağlam tavanını aşabiliyor; arkasındaki uyarılar tavanın ötesine düşüyor

- **Yer:** `pipeline_kayit.py:5400-5425` (`_son_denetim_ozeti`, `_son_denetim_hatirlatmasi`: uyarıların tamamı,
  satır başına 240 karakter), `:6664-6725` (`hook_prompt`: sıra son denetim → belge güvenlik → bayat araç → …;
  tek `additionalContext`, toplam uzunluk denetimi yok), `:8284` (kodun kendi beyanı: "kancanın bağlam tavanı
  10.000 karakterdir, aşan kısım modele gösterilmez").
- **Kanıt (deney E3, kurgu kök):** 5 uyarıda bağlam 2.190 karakter; 20 uyarıda 5.866; 38 uyarıda 10.276; 40
  uyarıda 10.766 ve "BELGE GÜVENLİK KAPISI" bloğu 10.306. karakterden başlıyor. `a3b4da4` öncesinde blok üç
  uyarıyla sınırlıydı. `tests/test_sayi_ve_kapsam_siniri_yok.py` toplam uzunluğu sınamıyor. Açılış kancasındaki
  süre nöbeti aynı tavanı gözeterek yazılmış (`:8257-8258`); kullanıcı turu kancası gözetmiyor. Platformun
  tavanı fiilen uyguladığı ölçülmedi. Sahada ölçülen uyarı sayısı 4 ve 5'tir (`CHANGELOG.md:261-262`); kırk
  uyarılı gerçek dosya gözlenmedi.
- **Müvekkile etkisi:** karşı tarafın gizli tuzağı (m.11: gizli katman hatırlatması tavanın ötesine düşer) ve
  mahkemeye doğrulanmamış bilgi (bayat araç, mühür kırık, mühürsüz ürün uyarıları aynı blokların arkasında).
  Hafifletici: gizli katman hatırlatması açılış kancasında da verilir (`:8392`) ve evrak metninde damgalıdır.
- **Önerilen onarım:** sayı sınırı geri konmadan iki adım: (1) güvenlik, bayat araç ve mühür blokları son denetim
  bloğundan ÖNCE sıralansın; (2) toplam tavanı aşacaksa taşan uyarılar sessizce kaybolmasın, blok sonuna
  "tavan aşıldı, kalan N uyarı `_oa/cikti/DURUM.md`de" satırı düşsün. Kırmızı test: çok uyarılı kökte güvenlik
  bloğunun konumu tavanın altında.

### E-4 · NOT · başarısız dış gönderim denemesi iz bırakmıyor, izin tüketilmiyor

- **Yer:** `udf_yaz.py:1933-1942` (başarısızlıkta `sys.exit`, `_onayli_gonderim_kaydet` çağrılmadan).
- **Kanıt:** kod okuması. Dış araç çağrılıp hata dönerse istisna kaydı yazılmaz; defterde yalnız `istendi`
  kalır. Bu görünüm "avukat reddetti" ile aynıdır. Metnin araca ulaşıp ulaşmadığı ölçülmedi.
- **Müvekkile etkisi:** sır ekseninde denetim izinin eksikliği.
- **Önerilen onarım:** dış araç çağrılmadan hemen önce deftere `denendi` satırı.

### E-5 · NOT · bayat künye kapısı ses, görüntü ve e-posta dosyasını görmüyor; sayım modülü yüklenemezse susuyor

- **Yer:** `pipeline_kayit.py:1252-1261` (`_kunye_bayat_sorunu`); `skills/oa-pipeline/scripts/manifest_olustur.py:168-170`
  (`yalniz_evrak_turu`); `CHANGELOG.md:77-78` ("künyede olmayan evrakla adım yazılamaz").
- **Kanıt (deney E4):** alımdan sonra köke eklenen `.pdf`, `.doc`, `.xlsx`, `.txt` kapıyı kapattı; `.wav`,
  `.mp3`, `.mp4`, `.eml`, `.msg` için kapı sustu. Tam döküm (`--mutabakat`) hepsini eksik diye gösterdi.
- **Müvekkile etkisi:** evrakın kaybolması. Sonradan gelen ses kaydı ya da e-posta hat tarafından görülmeden
  adım yazılabilir. Kapı bu dalda yeni geldi; önceki durum daha zayıftı, gevşeme değildir.
- **Önerilen onarım:** kapı "tanınmayan uzantı" için de en az görünür uyarı versin ya da delil türleri tabloya
  eklensin; `CHANGELOG.md` cümlesi kapsamı söylesin. Karar avukatındır.

### E-6 · NOT · "sayı ve kapsam sınırı yok" turundan sonra kalan tavanlar (hepsi duyurulu)

- **Yer:** `pipeline_kayit.py:8257` (açılış süre nöbeti: sınıf başına 5 kayıt, "+N kayıt daha"), `:4501`
  (okunmayan evrak listesi 30), `:3447` (DURUM.md advisory tavanı 20), `manifest_olustur.py:81` (döküm 20),
  uyarı satırı başına 240 karakter.
- **Kanıt:** kod okuması; her biri düşen sayıyı ve tam listenin adresini yazıyor. Süre nöbetinde bugün dolan
  kayıt en üste sıralanıyor. `CHANGELOG.md:272-273` kalanların bir kısmını sayıyor; süre nöbeti tavanı orada yok.
- **Müvekkile etkisi:** süre ve evrak eksenlerinde sessiz kayıp yok; yalnız kayıt eksikliği.
- **Önerilen onarım:** kalan tavanların listesi tek yerde tamamlansın.

### E-7 · NOT · yeni ceza süre kuralları: adli tatil teyitsiz ve temkinli; son gün kayması ve başlangıç türü

- **Yer:** `skills/oa-sure/scripts/sure_kurallari.json` (13 kayıt: `adli_tatil_teyitli: false`,
  `son_gun_kaymasi: true`, `izinli_baslangic_turleri`).
- **Kanıt (deney E1):** adli tatil belirsizliği erken tarihle çözülüyor ve çıktıda "TEYİT BEKLİYOR" yazıyor
  (m.2 ile uyumlu). `tck_sikayet` ve iki "azami" dış sınırda son gün hafta sonuna rastlayınca kayma
  uygulanıyor; bu, katalogdaki yerleşik kuraldır (63 kaydın 62'si) ve ham bitiş günü çıktıda ayrıca görünür.
  Başlangıç türü yanlış beyan edilirse uyarı çıkıyor, hesap durmuyor; hiç beyan edilmezse uyarı çıkmıyor
  (yerleşik davranış; bu dalda değişmedi).
- **Müvekkile etkisi:** süre. Belirsiz kısım erken tarafta; kayma kısmı ham günle birlikte gösteriliyor.
- **Önerilen onarım:** adli tatil rejimi resmî kaynaktan teyit edilince kayıtlar güncellensin; TCK m.73 süresi
  ve "her hâlde" dış sınırlarda kaymanın dayanağı kural kaydına yazılsın ya da temkinli (kaymasız) okuma
  seçilsin. Karar avukatındır.

### E-8 · NOT · süre defterinde dosya kilidi yok (kayıtlı açık kalem)

- **Yer:** `skills/oa-sure/scripts/hesapla_sure.py:1993-2004` (`_sure_defteri_yaz`: geçici dosya + `os.replace`,
  kilit yok); `YOL-HARITASI.md` ("Açık: … süre defterine dosya kilidi").
- **Kanıt:** kod okuması. Paralel iki yazımda bir kaydın düşüp düşmediği ölçülmedi.
- **Müvekkile etkisi:** süre (oku-değiştir-yaz yarışı). `3342911` veri kaybının büyük sınıfını kapattı; bu
  kalan dar sınıftır.
- **Önerilen onarım:** yol haritasındaki kalem; ölçümle öncelik verilsin.

---

## 3. Karar önerisi

**ŞARTLI PUSH.** BLOKLAYICI yok. UYARI 3, NOT 5.

Gerekçe: on bir commit'in ağırlığı müvekkili koruyan yöndedir (süre defteri ezilmez, süre nöbeti açılışta,
okunmayan evrak görünür, yanlış yeşil makbuz kapandı, işlev düzeyinde Layer 0 kapısı). Bulunan üç uyarı push'un
kendisiyle büyümez: hedef `main` değildir ve onaylı yol (`d1e2d7a`) kurulu kopyada zaten çalışmaktadır.

Şartlar ve zamanları:

1. **E-1 onarımı** (ret sonrası izin geçersiz kalsın; sınır cümlesi ölçüme göre düzeltilsin) — push'tan sonra
   olabilir; `main`'e birleştirmeden ÖNCE zorunlu. Onarıma kadar onaylı yolun gerçek dosyada kullanılıp
   kullanılmayacağı avukatın kararıdır (m.9); karar bu bulgu bilinerek verilmelidir.
2. **E-2 onarımı** (iki README'de m.10 anlatımı) — push'tan sonra olabilir; `main`'e birleştirmeden ÖNCE zorunlu.
3. **E-3 onarımı** (blok sırası ve taşma satırı) — push'tan sonra olabilir; `a3b4da4` kurulu kopyaya alınmadan
   ÖNCE yapılması önerilir. Avukat kurulu kopyayı önce eşlemek isterse bulgu bilinerek eşlenir; en geç çok
   uyarılı ilk büyük dosya koşusundan önce onarılır.
4. NOT'lar (E-4 … E-8) — push'tan sonra olabilir; sıra ve kapsam avukatın kararıdır.

Bu öneri usul ve güvenlik üyelerinin bulgularından bağımsızdır; onlardan gelen tek BLOKLAYICI kararı PUSH ETME'ye
çevirir.

---

## 4. Doğrulanamayanlar

- **Resmî kaynak teyidi (ben yapmadım; ağ yok):** 13 ceza süre kuralının madde ve süre içerikleri, CMK m.237/2
  ve m.260/1 aktarımı, kurgusal dosyadaki normlar. Hepsinde teyit izi (2026-11-24, resmî kanun metni) var;
  izin doğruluğunu resmî metinden yeniden sınamadım. Bilgi tarihimden sonraki değişikliklere dayanan kayıtlar
  hafızadan da sınanamadı: CMK m.308/1 ("7589 s.K. m.17 ile değişik", üç ay ve dosyanın teslimi), m.308/A (bir
  ay; aleyhe itirazda esaslı hata şartı ve iki hafta cevap), TCK m.73/2 ("7531 s.K. m.14", hakarette iki yıl).
- **Adli tatil rejimi:** 13 kuralda içtihat teyidi yok (kayıt kendisi söylüyor). Erken tarihle çözüldüğü ve
  çıktıda işaretlendiği için BLOKLAYICI sayılmadı; heyet farklı değerlendirebilir.
- **Uçtan uca dış gönderim:** ölçülmedi (dış araç çağrılmadı). E-1 izin defteri, işlev kapısı ve kanca kararı
  düzeyinde ölçüldü.
- **Platform davranışı:** kanca bağlam tavanında taşan kısmın fiilen kesildiği; izin penceresinin ret cevabında
  ve sarmalayıcı çağrısında nasıl davrandığı ölçülmedi.
- **Model davranışı:** başlık ve dayanak sayısı, onay akışına uyum, dolanma eğilimi bu koşumda ölçülmedi.
- **Satır satır okunmayan motor gövdeleri:** `maske_harita.py`, `alinti_kur.py`, `izli_degisiklik.py`,
  `sozlesme_metin_denetim.py`, `olcut_cetveli.py`, `capraz_denetim.py`, `motor_koprusu.py`, `grafik_denetim.py`
  ve `oa_ingest.py` gövdeleri; `tools/pc_hizlandir.ps1`. Bunlar beceri metni, commit iletisi, seçilmiş diff
  taraması, test kümesi ve (maske için) bir deneyle değerlendirildi.
- **Tam süit, zamanlama kanaryası, Linux koşucusu:** koşturulmadı (usul üyesinin alanı).
- **Açık soru (avukat kararı):** `--udf-yok` ile kökte bırakılan taslağın bayat künye kapısına takılması istenen
  davranış mı (`9b263c4` yalnız test kurgusunu düzeltti).

---

## 5. Commit'lenmemiş işler (karar dışı, bekliyor)

İçerikleri denetlenmedi; push'a girmez.

- `docs/ISTEM-DENETIMI-2026-12-12.md`
- `docs/SAHA-RAPORU-2026-12-07.md`
- `docs/SAHA-RAPORU-2026-12-07.pdf`
- `docs/TEK-CAGRI-AILE-PLANI-2026-12-07.md`
- `docs/TEK-CAGRI-AILE-PLANI-2026-12-07.pdf`
- `docs/heyet/2026-12-14/` (bu koşumun kayıtları)
