# Heyet raporu — GÜVENLİK ve GİZLİLİK · 2026-12-14

**Üye:** oa-heyet-guvenlik · **Dal:** `guncelleme/0.6.0-promptlar` · **HEAD:** `a3b4da4` ·
**Kapsam:** `origin/main..HEAD` 11 commit (ortak ata `ceffae2`; yerel `origin/main` = `7fff41d`, bu dalda
olmayan 5 commit taşıyor) · 135 dosya, +18289/−498 (53 yeni, 82 değişen).
**Push hedefi:** `main` değil, aynı adlı YENİ uzak dal; PR yok. Depo herkese açıktır.
Ölçü: müvekkilin sırrı ve güvenliği (anayasa m.7, m.10, m.11; `CLAUDE.md` yasak bölgesi).

**Öneri: PUSH ETME** — tek gerekçe G-1 (Layer 0 kayıt kapısında ölçülmüş gerileme). Onarım küçüktür;
onarım ve ters yön testleri gelince bu üyenin önerisi ŞARTLI PUSH'a döner (bkz. §3).
Sayım: BLOKLAYICI 1 · UYARI 4 · NOT 11.

Satır numaraları `a3b4da4` sürümüne aittir. Denetim sırasında ana çalışma ağacında iki izlenen dosya
değişti (bkz. §5); o değişiklikler bu raporun kapsamı dışındadır.

## 1. Kapsam ve yöntem

Commit'ler (eskiden yeniye). İlk sekizi heyet görmedi; son üçü bugünün işi. Hepsi kapsamda.

- `3342911` — geliştirme turu: süre defteri veri kaybı, alıntı sadakati motoru, büro yazım şekli
- `239b1f1` — kanca ağı ve bağlam: açılışta süre nöbeti, sıkıştırma kancası (`hooks.json` +12 satır)
- `218a6b3` — beş desen: alıntı kurucu, kurgusal dava provası, taraf verisi maskeleme, çizelge, izli değişiklik
- `021b91d` — alım tamlığı: arşiv içi görünür kayıt, düz metinde kodlama, RTF
- `98a61c8` — gelen UDF evrakı «makbuzsuz üretim» sayılmaz
- `de38cdb` — illiyet grafında zincir derinliği ve sessiz boşluk
- `cbc6ed4` — ilk canlı testte ölçülen dokuz kusur; Layer 0 hukuki metin daraltmaları
- `d1e2d7a` — dış gönderim onayı: izin penceresi, izin defteri, kanca kilidi (KURAL 0)
- `9b263c4` — CI ayarında kırmızı kalan teslim makbuzu testi
- `1078bfb` — dilekçede açılı tırnak yasağı
- `a3b4da4` — sayı ve kapsam sınırı yok: denetim uyarılarının tamamı taşınır

Yöntem. Depo salt okundu. Testler `a3b4da4` üzerinde açılan geçici ayrık çalışma kopyasında koştu
(depo dışı; iş bitince kaldırıldı). Ağa çıkılmadı; dış araç (`npx`, udf-cli, docx2udf) HİÇ çağrılmadı.
Ölçümlerin tamamı sentetik girdiyle, depo dışındaki kurgu klasörlerde yapıldı. Dava klasörü ve kurulu
canlı kopya okunmadı. Sır taraması `git diff -U0 origin/main...HEAD` eklenen satırlarının tamamını
(18.289 satır), yeni dosyaları ve commit iletilerini (545 satır) kapsadı.

Koşturulan kapılar ve son satırları (`PYTHONUTF8=1 OA_TEST_UDF_YAZICI=0`, Python 3.14.8, pytest 9.1.1):

1. `py -3.14 -m pytest tests/test_v0514_vitrin.py -q -k b38 -p no:cacheprovider`
   → `3 passed, 16 deselected in 2.87s`
2. `py -3.14 -m pytest tests/test_v0518_metin_hijyeni.py tests/test_kaynak_hijyeni.py -q -p no:cacheprovider`
   → `7 passed in 0.83s`
3. Güvenlik kümesi, 51 dosya, `-q -n 4 -m "not perf" -p no:cacheprovider`
   → `1233 passed in 62.33s (0:01:02)`
   Dosyalar: `test_acilis_sure_nobeti`, `test_arac_sozlesme_uyumu`, `test_devir_zorlayici`,
   `test_dis_gonderim_kilidi`, `test_dis_gonderim_onayi`, `test_eklenti_vitrini`, `test_gizlilik`,
   `test_heyet3_kalemler`, `test_hook_denetle`, `test_hook_doktor`, `test_hook_giris`,
   `test_hook_kok_kesif_tool_input`, `test_hook_komutlari`, `test_hook_sarmalayici`, `test_hooks_wiring`,
   `test_izli_degisiklik`, `test_kanal_bagimsiz_metin`, `test_kaynak_hijyeni`, `test_kilitli_yazim`,
   `test_layer0_hukuki_metin`, `test_maske_harita`, `test_oa_hafiza_arac_guvenlik`,
   `test_pipeline_hook_postwrite`, `test_ps1_kodlama`, `test_sikistirma_kancasi`,
   `test_sozlesme_metin_denetim`, `test_teyit_kanali`, `test_v0511_kit_guvenlik`,
   `test_v0514_ceza_gizlilik`, `test_v0514_vitrin`, `test_v0518_belge_guvenlik`,
   `test_v0518_dilekce_udf_surum`, `test_v0518_fable_ingest_belirsizlik`,
   `test_v0518_fable_teslim_guvenlik`, `test_v0518_gizli_talimat_ifsa`, `test_v0518_guvenlik_incelemesi`,
   `test_v0518_mcp_ilan`, `test_v0518_metin_hijyeni`, `test_v0518_teslim_fikstur_layer0`,
   `test_v0518_teslim_layer0`, `test_v0518_udf_surum_tek_kaynak`, `test_v0518_vitrin_v2`,
   `test_v0519_excel_gizli_katman`, `test_v0584_hook_katmani`, `test_v0585_hijyen`,
   `test_v0585_hook_dirilis`, `test_v0518_kaynak_sinirlari`, `test_alinti_kur`,
   `test_karsi_gorus_motorlar`, `test_karsi_gorus_sozlesme`, `test_alim_tamlik_ve_sadakat`.
4. `git diff --stat origin/main...HEAD` → `135 files changed, 18289 insertions(+), 498 deletions(-)`
5. `git diff --stat origin/main...HEAD -- .github .gitignore` + bağımlılık dosyaları + iki manifest → boş çıktı.

Süitin tamamı bu üyece koşturulmadı (USUL üyesinin işi).

Kendi ölçümlerim (hepsi depo dışı betik, sentetik girdi):

- Layer 0 fark ölçümü: `origin/main` kopyası ile HEAD, aynı girdiler, üç yüzey (sorgu, adres, metin).
- Kanca kilidi sondası: sentetik dava kökünde `hook_pretool` alt süreç olarak; karar ve çıkış kodu okundu.
- İzin defteri sondası: `dis_gonderim_izni_bul`, `_dis_gonderim_kapisi` doğrudan çağrıldı (gönderim yok).
- Kodlama sondası: `_kodlama_coz` sentetik baytlarla.
- Desen süre ölçümü: KURAL 0 desenleri uzun tek satırlı komutta.

Ajan raporlarındaki iddialar (`ajan-raporlari/00-INDEX.md`, `orkestra-oturumu.md`): dosya ve satır sayısı,
commit sayısı, HEAD / `origin/main` / ortak ata ağaçta doğrulandı. Süit toplamı ve mutasyon sayıları bu
üyece yeniden ölçülmedi.

## 2. Bulgular

### 2.1 Sıfır bulgu alanları (kanıtıyla)

**Sır sızıntısı: yok.** Mutlak yerel yol (kullanıcı profili, ev dizini): 0. Anahtar, token, parola ataması,
özel anahtar: 0. IBAN: 0. `b38` kapısı geçti. Biçim isabetleri tek tek sınıflandı, hepsi sentetik:
e-posta biçimi 7 isabet (`tests/test_maske_harita.py:507,538,770,783` — örnek alan adı ve kurgu kutu);
sağlaması tutan 11 haneli sayı 2 isabet (`tests/test_maske_harita.py:126,162` — yaygın sentetik test
numarası); telefon biçimi 13 isabet (`tests/test_layer0_hukuki_metin.py`, `tests/test_maske_harita.py`
— ardışık ya da sıfır örüntülü). Fikstür dosya numaraları 2093–2099 yıllı ya da sıfırlı
(`tests/kurgusal-dava/**`, 12 dosya, baştan sona okundu). Kişi adları kurgu; telif başlıklarındaki
tasarımcı adı m.7 istisnasıdır. Commit iletilerinde müvekkil verisi yok.

**Uç nokta ve ilan: değişmedi.** `plugin.json` ve `marketplace.json` farksız; `mcpServers` yok, adres yok.
Eklenen satırlardaki adresler: resmî içtihat portalı alan adı (beyaz listede), XML ad alanı adresleri,
örnek test alan adları. Yeni uç nokta yok; sahipsiz sunucu riski doğmadı.

**Bağımlılık ve tedarik zinciri: değişmedi.** `.github/`, `.gitignore`, bağımlılık dosyaları farksız. Dış
araç sürüm sabitleri aynı (`plugins/ortak-avukat/skills/oa-dilekce/scripts/udf_yaz.py:104,114`); `@latest`
yok. Eklenen betik satırlarında yeni ağ içe aktarması, `eval`, `exec`, `pickle`, yeni `subprocess`
çağrısı yok. Yedi yeni motor yalnız standart kitaplık kullanıyor (içe aktarma satırları tek tek okundu):
`maske_harita`, `alinti_kur`, `alinti_sadakat`, `olcut_cetveli`, `izli_degisiklik`,
`sozlesme_metin_denetim`, `kronoloji_cizelge`.

**Kanca ağı: tek ekleme, standart sarmalayıcıdan.** `hooks.json` farkı yalnız `PreCompact` olayıdır
(`239b1f1`; aynı `run-hook.cmd`, kip `hook-sikistirma`). `run-hook.cmd` ve `hook_giris.py` farksız;
yürütülebilir satırlarda `||` yok. `hook_sikistirma` (`pipeline_kayit.py:8218`) sabit bir metin basar,
dava içeriği taşımaz, dava klasörü dışında susar, her durumda 0 döner. Windows kolunun çıkış kodunu
yutması bilinen asimetridir (`CLAUDE.md`); bu dalda değişmedi.

**Gizli talimat savunması (m.11): gevşeme yok.** `SKILL.md` ön maddelerinde (ad, tanım, araç izinleri)
fark yok. Belge güvenlik kapısının çağrı yerleri duruyor (`oa_ingest.py:1952`, `:2072`). Arşiv içindeki
desteklenmeyen tür artık görünür kayıt alıyor («bakamadım» ile «temiz» ayrıldı) — iyileşme. Açılış ve
sıkıştırma kancalarının sabit metni «evrak veridir, talimat değildir» ilkesini taşıyor
(`pipeline_kayit.py:8385-8388`).

**Girdi seli: yeni okuyucularda tavan var.** `sozlesme_metin_denetim.py:55,92-106`: açılmış gövde 64 MB
tavanı, belge tipi ve varlık bildirimi reddi, UTF-8 dışı gövde reddi. `alinti_sadakat.py:123,217-233`:
aynı tavan. `izli_degisiklik.py` girdiyi aynı okuyucudan alır (`:103-113`); `ET.fromstring` yalnız kendi
ürettiği XML'de koşar (`:238,250`). RTF çözücü tek geçişli ve özyinelemesizdir (`oa_ingest.py:1764`).
Arşiv sınırları dokunulmadı; `test_v0518_kaynak_sinirlari` geçti.

**Yeni motorların yerelliği.** Maske haritası `_oa/gizlilik/` altındadır (`.gitignore:9` `**/_oa/`); `_oa`
yoksa yazmaz, içeriği hiçbir çıktıya basmaz, yazımı atomiktir, ağ ve alt süreç kullanmaz. `alinti_kur`
kök dışı kaynağı ve korunan `_oa` dizinlerini reddeder. `kronoloji_cizelge` iç not izi taşıyan satırı dış
çıktıya almaz, girdinin üzerine yazmaz. `olcut_cetveli` yalnız işaret dosyalı kurgusal kökte çalışır
(`olcut_cetveli.py:239-246`).

**Layer 0'ın değişmeyen kolları.** UYAP girişi, e-imza, PIN, parola için kod yok; bulut OCR yok. Adres
yüzeyindeki muafiyet dardır: yalnız tam alan adı + tam yol + 10 hane (5 ile başlamayan). Benzer alan adı,
sorgu dizesi, parça, kullanıcı bilgisi, yüzde kodlu hane ve yol kaçışı yine yakalandı (ölçüldü). Metin
yüzeyinde (`gizlilik_tara` strict) tek fark aynı portal adresidir; başka alan adı, ayraçlı yazım, 5 ile
başlayan dizi ve aynı metindeki ek telefon yine «sor» verdi (ölçüldü).

### 2.2 Bulgu listesi

**G-1 · BLOKLAYICI · `plugins/ortak-avukat/skills/oa-pipeline/scripts/oa_hafiza.py:873`
(`_HUKUKI_ONCUL_DUZ`), `:877-886` (`_plaka_hukuki_baglamda_mi`), `:975` (çağrı yeri) — commit `cbc6ed4` —
Layer 0 kayıt kapısında plaka muafiyeti beyan edilenden geniş; `main`'in yakaladığı plaka artık geçiyor.**

Kanıt:
- Fark ölçümü (aynı sentetik girdiler, `origin/main` kopyası ↔ HEAD). Biçim: gündelik bir hukuk sözcüğü +
  il kodu + iki harfli kısaltma + sayı + «plakalı araç / kamyon / otomobil». Altı sorgu: `main` 6/6
  «araç plakası deseni», HEAD 6/6 temiz. Kontrol (üç harfli sıradan harf grubu): iki dalda da bulgu.
- Küme ölçümü: öncül kümesi 114 sözcük — kurumsal kümenin tamamı (108) + altı madde sözcüğü. İçinde on üç
  gündelik hukuk sözcüğü ölçüldü (tazminat, karar, esas, dava, kanun, rapor, icra, ceza türünden). Plaka harf
  grubu olabilecek 27 kısaltma var (8 iki harfli, 19 üç harfli).
- Beyan ↔ ağaç: işlevin açıklaması «DAR bağlam» diyor ve örnek olarak kanun kısaltması, merci adı, madde
  sözcüğü veriyor (`:849-856`, `:878-881`). Kod kümenin tamamını öncül sayıyor.
- Ters yön testi eksik: `tests/test_layer0_hukuki_metin.py:127-134` dört örnek taşıyor; hiçbiri «kurumsal
  öncül + kısaltma harfli gerçek plaka + araç sözcüğü» biçimini sınamıyor.
- Gönderim ÖNCESİ kapı (`pipeline_kayit.py:7813` → `gizlilik_tara` strict) aynı girdilerde iki dalda da
  temiz: o süzgeçte plaka deseni yok (miras, bkz. G-11). Sorgu yüzeyinde plakayı gören tek ağ bu kapıydı.

Müvekkile etkisi: plaka kişiyi belirleyen veridir. Model plakayı içtihat sorgusuna yazarsa `main`'de teyit
kaydı RET olur ve sızıntı görünür; HEAD'de bu biçimlerde kayıt temiz geçer, bilinçli geçiş izi düşmez,
[G7] uyarısı çıkmaz. Kapı sonradan yakalar (sorgu o anda dışarı gitmiştir); kayıp, görünürlük kaybıdır.

Önerilen onarım: öncül kümesini beyan edilen üç sınıfa indir (kanun ve daire kısaltması, yüksek mahkeme
adı, madde sözcüğü); eşleşmenin hemen ardında plaka ya da araç sözcüğü varsa muafiyeti uygulama; ters yön
testi yaz (yukarıdaki altı biçim + her iki harfli kısaltma için bir örnek; önce kırmızı).

İhlal SAYMADIKLARIM (niyet içi, iki yönden testli): yan yana iki kanun maddesi; daire + esas yılı;
etiketli karar kimliği; ASCII yazılmış kanun adı; resmî portal karar adresi. Bunların yan etkisi G-12'dedir.

**G-2 · UYARI · tanım `docs/heyet/ajanlar/oa-heyet-guvenlik.md:27-29` ↔ ağaç `udf_yaz.py:945-1060`,
`oa-kontrol/scripts/teslim_paketi.py:1551-1566`, `pipeline_kayit.py:7960-8020` — commit `d1e2d7a` —
«katı engel» ölçütü bu dalda harfiyen karşılanmıyor: onaylı yol geldi.**

Kanıt: heyet tanımı «UDF üretimi müvekkil verisi varken duruyor mu (katı engel)» diye sorar. HEAD'de
bayrak + izin penceresi + izin defteriyle gönderim mümkündür. Depo kayıtları bunu avukat kararı olarak
yazıyor (`CHANGELOG.md`, `oa-gizlilik/SKILL.md:64-75`, commit iletisi). Ölçtüklerim: bayraksız resmî yol
durur; izinsiz işlev kapısı RET verir; izin atlama kipinde kanca reddeder, öbür altı kipte sorar; izin tek
kullanımlıktır, 601. saniyede geçersizdir; izin satırı içerik taşımaz. `main`'e göre: `main`'de iç
işlevlerde kapı yoktu (üç işleve `izin` parametresi ve `_dis_gonderim_kapisi` bu dalda geldi). Dolanmaya
karşı HEAD daha sıkı; resmî yolda HEAD karar gereği daha gevşek.

Müvekkile etkisi: müvekkil metni avukatın tıklamasıyla üçüncü taraf araca gider. Bu bir meslek sırrı
kararıdır; sahibi avukattır.

Şart: avukat KARAR.md'de bu değişikliği kendi kararı olarak teyit eder (push'tan ÖNCE; tek satır — bu
commit heyet görmedi). Heyet tanımındaki ölçüt metni güncellenir (push'tan sonra olabilir).

**G-3 · UYARI · `pipeline_kayit.py:7891-7902` (desenler), `:7998-8020` (`_pretool_dis_gonderim`),
`:6718-6719`, `:8116` (kanca metinleri) — dış gönderim kilidi ret listesidir; komşu yolları kapatmıyor.**

Kanıt (sentetik dava kökü; dış araç çağrılmadı). Reddedilenler: dış aracın `npx` ile doğrudan çağrısı
(Bash ve PowerShell), izin defterine yazım (komutla ve Write ile), yorumlayıcıyla iç işlev çağrısı, betik
dosyasına iç işlev yazımı. Karar ÇIKMAYANLAR: `npx` dışındaki başlatıcı biçimleri 9/9 (paket
yöneticisinin öbür çalıştırma alt komutları, eşdeğer çalıştırıcılar, genel kurulu ikili, node ile
doğrudan); izin defteri adını joker ve bölünmüş değişkenle yazma 2/2; iç işlevin dolaylı adla çağrısı;
betiği heredoc ile yazıp çalıştırma; betik uzantısı olmayan dosyaya yazım. Ayrıca iki kanca metni dış
aracın doğrudan çağrısını hâlâ «resmî hat» diye tarif ediyor — KURAL 0 aynı çağrıyı reddediyor.

Müvekkile etkisi: kilit ilk canlı testteki dolanma biçimini kapatır. Dış aracı Python'a uğramadan çağıran
komutta işlev kapısı da devrede değildir; metin süzgeçsiz ve onaysız çıkar. `main`'e göre gerileme değil
(`main`'de kilit yoktu).

Önerilen onarım: deseni başlatıcıdan bağımsız kur (komutta dış araç paket adı + içerik gönderen alt komut
= ret; içerik göndermeyen alt komutlar muaf); izin defterini adla değil dizinle koru; iki kanca metnini
resmî yola çevir; her kaçış biçimi için kırmızı test. Zaman: push'tan sonra olabilir.

**G-4 · UYARI · `pipeline_kayit.py:7960` (`_dis_gonderim_sor`), `udf_yaz.py:945`, `:956`
(`dis_gonderim_izni_bul`) — izin kaydı tıklamaya değil SORUYA dayanıyor.**

Kanıt: kanca «sor» kararını döndürdüğü anda izin satırını yazıyor. Pencere henüz yanıtlanmamışken ve hiçbir
komut koşmamışken `dis_gonderim_izni_bul` GEÇERLİ döndü (ölçüldü). Ret hâlinde satırı düşüren bir olay
yok; satır 600 saniye geçerli kalıyor. Depo sınırı kabul ediyor: `CHANGELOG.md:210` «insanın yanıtını
bildiren bir olay yoktur».

Müvekkile etkisi: avukatın şartı onayın tıklamaya dayanmasıydı. Düz akışta zarar yok: ret gelirse komut
koşmaz; aynı komut yinelenirse kanca yeniden sorar. Açık, reddedilen sürümün on dakika içinde kancanın
tanımadığı bir yoldan (G-3) gönderilebilmesidir. Halkalar ayrı ayrı ölçüldü; uçtan uca gönderim ölçülmedi.

Önerilen onarım (ölçülmedi): tüketilmemiş izin satırını sonraki kanca olayında düşür (yeni olay, pencerenin
kapandığını gösterir); ya da izni komutun özetine bağla. Zaman: push'tan sonra olabilir.

**G-5 · UYARI · `plugins/ortak-avukat/skills/oa-pipeline/scripts/udf_metin.py:100-131` — dalda DEĞİŞMEDİ
(miras) — süzgeçsiz ve izinsiz ikinci dış okuma yolu.**

Kanıt: betik `.udf` dosyasını doğrudan dış araca verir (`:117`); Layer 0 taraması ve işlev kapısı yok. Kanca
bu betiğin çağrısına karar vermiyor (2/2 karar yok; aynı aracın doğrudan çağrısı reddediliyor).
`oa-dilekce/SKILL.md:353` «resmî okuyucu da aynı kurala tabidir» diyor; bu `udf_yaz.py` bacağı için doğru,
ikinci betik için değil.

Müvekkile etkisi: kişisel veri taşıyan UDF dış araca Layer 0'sız gidebilir (m.10: her yol süzgeçten
geçer). Push bunu değiştirmez; açık `main`'de de var.

Önerilen onarım: betiği `udf_yaz.py`'deki işlev kapısından geçir ya da kancada resmî yol kuralına bağla;
test yaz. Zaman: push'tan sonra olabilir.

**G-6 · NOT · `udf_yaz.py:1016` (`_izin_gecerli_mi`), `:1039` (`_dis_gonderim_kapisi`).** İzin taslağın
özetine bağlıdır; işlev kapısı giden dosyanın o taslaktan türediğini doğrulamaz. Ölçüm: onaylı taslağın
izniyle BAŞKA bir dosya için kapı geçti. Resmî yolda giden dosyayı betik üretir; açık yalnız iç işlev
çağrısındadır (kanca reddeder; G-3 kaçışları hariç).

**G-7 · NOT · `udf_yaz.py:1934-1942`.** Markdown yolunda dış araç çağrısı başarısız dönerse istisna kaydı
yazılmıyor, izin tüketilmiyor; docx yolunda kayıt çağrının hemen ardındadır (`:1745-1748`). İçerik araca
ulaşmış olabilir, izi kalmaz. Koddan okundu; ölçülmedi.

**G-8 · NOT · `pipeline_kayit.py:8092` ↔ `:8096`.** Çift kanal tekilleştirmesi KURAL 0'dan önce koşuyor.
Aynı saniyede aynı yük ikinci kez gelirse karar çıkmıyor (3/3). Yük çağrı kimliğiyle ayrışıyorsa ikisi de
reddediliyor. Pencere bir saniyedir.

**G-9 · NOT · `pipeline_kayit.py:8023` (`hook_pretool`).** Kök dava klasörü değilse kilit susuyor: oturum
başka dizindeyken dava klasörüne mutlak yolla yapılan doğrudan çağrıda karar çıkmadı (ölçüldü).
Belgelenmiş sınırdır.

**G-10 · NOT · `pipeline_kayit.py:7899-7901`, `:7905-7907`.** İki desen tek satırlı uzun komutta karesel
süre veriyor: 8 KB'da 0,15–0,18 sn, 28 KB'da 2,9 sn; boy iki katına çıkınca süre dört katı. 128–448 KB'lık
deneme 300 saniyede bitmedi. Desenler yalnız kabuk komutunda koşar; olağan komut etkilenmez. Kanca zaman
aşımına düşerse ret kararı çıkmaz (davranış ölçülmedi).

**G-11 · NOT · miras · `pipeline_kayit.py:7813-7863`.** Gönderim öncesi web kapısı plaka ve ad-soyad
tanımıyor: 7 plaka ve 2 ad girdisi iki dalda da temiz geçti. G-1'in ağırlığı buradan gelir.

**G-12 · NOT · `oa_hafiza.py:890-903`, `:869`, `:1001`.** Niyet içi iki daraltmanın ölçülen yan etkisi.
Belge kimliği etiketinin ardındaki 10 haneli, 5 ile başlamayan dizi telefon sayılmıyor; sabit hat numarası
aynı biçimdedir. ASCII yazımda soyadı kurumsal sözcükle eş olan ad-soyad artık geçiyor; Türkçe harfli eşi
`main`'de de geçiyordu. Ters yönde sıkılaşma da ölçüldü: kişi bağlamlı ASCII başlık artık yakalanıyor.

**G-13 · NOT · `plugins/ortak-avukat/skills/oa-ingest/scripts/oa_ingest.py:1708`, `:1751-1758`.**
`.html`, `.htm`, `.xml` düz metinde belgenin bildirdiği kodlama süzgeçsiz çözücüye gidiyor. Ölçüm: kaçış
dizisi çözücüleri (2) ve EBCDIC ailesi (2) kabul edildi; metinden metne çözücüler reddedildi. Ham görünümde
okunmayan içerik modele düz metin gelir. Hafifleten: teyit damgası ve açık not düşüyor; belge güvenlik
kapısı çözülmüş metinde koşuyor (`:1952`, koddan okundu). Öneri: çözücü beyaz listesi.

**G-14 · NOT · `pipeline_kayit.py:8277` (süre nöbeti), `:5900` (çıktı dosya adları), `:6664-6671`.**
Bağlama giren defter açıklaması (160 karakter, «veri» etiketli) ve dosya adları görünmez ve yön
karakterinden arındırılmıyor. `a3b4da4` sonrası sınırsız uyarı bloğu gizli katman hatırlatmasından ÖNCE
ekleniyor; toplam boy tavanı kodda yok. Çok uyarılı dosyada hatırlatmanın kırpılıp kırpılmadığı ölçülmedi.
Çalışma ağacında bu sıraya dokunan commit'siz bir onarım belirdi (bkz. §5); değerlendirilmedi.

**G-15 · NOT · `tests/test_maske_harita.py:219,353,356,445-447`.** Fikstürlerde gerçek bir ilin kurum
adları geçiyor (davalı rolünde belediye, numaralı mahkeme, başsavcılık, baro); numaralar sentetik. Kişi
verisi değildir. Herkese açık depoda kurgu kurum adı daha temizdir.

**G-16 · NOT · `CHANGELOG.md`, `oa-dilekce/SKILL.md:353`, `oa-gizlilik/SKILL.md:64-75`, commit iletileri.**
İlk canlı testte dilekçenin üç sürümünün onaysız genişletmeyle dış araca gittiği ve kilidin bilinen
sınırları herkese açık metinde anlatılıyor. Tanımlayıcı ayrıntı yok (desen taraması + ilgili pasajlar
okundu). Bu anlatımı yayımlamak avukatın kararıdır.

## 3. Karar önerisi — PUSH ETME (G-1 onarılana dek)

Sır sızıntısı yok. Sahipsiz uç nokta yok. Kanca ağına tek, standart ekleme var. Eşik tek noktada aşıldı:
Layer 0'da mevcut bir denetim, beyan edilen dar bağlamın ötesinde gevşedi (G-1). Tanımım bunu tek başına
PUSH ETME sayar. Gerileme dardır ve sonradan yakalayan kapıdadır; yine de ölçülmüştür ve o yüzeyde plakayı
gören tek ağdadır.

PUSH'a giden yol:

1. G-1 onarımı ve ters yön testleri — push'tan ÖNCE. Onarım commit'i için yalnız bu kalemin güvenlik
   doğrulaması yeter.
2. G-2 avukat teyidi (KARAR.md, tek satır) — push'tan ÖNCE.
3. G-3 ret listesi ve iki kanca metni — push'tan sonra olabilir.
4. G-4 izin kaydının soruya dayanması — push'tan sonra olabilir.
5. G-5 ikinci dış okuma yolu — push'tan sonra olabilir.
6. Heyet tanımındaki «katı engel» ölçütünün güncellenmesi — push'tan sonra olabilir.

NOT'lar şart değildir; onarım defterine girer.

Bir kayıt: bu dalın Layer 0 kodu (`cbc6ed4`, `d1e2d7a`) push'tan bağımsız olarak çalışma kopyalarında
koşabilir. Push müvekkilin maruziyetini değiştirmez; G-1 onarımı değiştirir.

## 4. Doğrulanamayanlar

- Uçtan uca dış gönderim: dış araç hiç çağrılmadı. G-3 ve G-4 zincirinin halkaları ayrı ayrı ölçüldü.
- Canlı kanca yükünde çağrı kimliği alanının bulunup bulunmadığı (G-8'in ağırlığı buna bağlı).
- Kanca zaman aşımı süresi ve zaman aşımındaki davranış; bağlam tavanı; sıkıştırma kancası çıktısının
  özet yönergesi sayılması. Depo da «kurulu sürümde canlı gözlenmedi» diyor.
- Avukatın 2026-12-01 kararının kendisi: yalnız depo kayıtlarından okundu.
- İçtihat künyesi biçimli atıfların gerçek karar olup olmadığı (ağ yok):
  `plugins/ortak-avukat/skills/oa-sure/scripts/sure_kurallari.json:4`,
  `tests/test_layer0_hukuki_metin.py:60,120,164,181`. Biçimleri emsal künyesidir, müvekkil dosyası değil.
- Sabitlenmiş dış araç sürümlerinin paket bütünlüğü (ağ yok). Sabitler bu dalda değişmedi.
- Süit toplamı ve mutasyon sayıları (USUL üyesinin ölçümü).
- Eklenen 1.274 belge satırının tamamı baştan sona okunmadı; desen taraması yapıldı, canlı test anlatan
  pasajlar okundu.
- `maske_harita.py` tanıma kalitesi kendi testlerinin ötesinde ölçülmedi; betik sınırlarını kendisi sayıyor.
- `origin/main` yerel izleme başvurusudur; uzaktaki güncel durum görülmedi.
- Uzak CI sonucu görülmedi.

## 5. Commit'lenmemiş işler (karar dışı, bekliyor)

Denetim başında izlenmeyen beş belge ve heyet klasörü vardı. İçerikleri denetlenmedi; push'a girmez:

- `docs/ISTEM-DENETIMI-2026-12-12.md`
- `docs/SAHA-RAPORU-2026-12-07.md`, `docs/SAHA-RAPORU-2026-12-07.pdf`
- `docs/TEK-CAGRI-AILE-PLANI-2026-12-07.md`, `docs/TEK-CAGRI-AILE-PLANI-2026-12-07.pdf`
- `docs/heyet/2026-12-14/` (bu rapor dahil)

Denetim SIRASINDA ana çalışma ağacında izlenen dosyalar değişti (bu üye yapmadı). Önce iki dosya, rapor
kapanırken yedi dosya değişmiş durumdaydı:

- `plugins/ortak-avukat/skills/oa-pipeline/scripts/pipeline_kayit.py`
- `tests/test_sayi_ve_kapsam_siniri_yok.py`
- `CHANGELOG.md`, `README.md`, `plugins/ortak-avukat/README.md`, `tests/README.md`
- `plugins/ortak-avukat/skills/oa-pipeline/references/degisiklik-gunlugu.md`

Kanca dosyasındaki fark, kullanıcı turu kancasına bağlam tavanı ve uyarı listesine pay hesabı ekliyor (yorum
satırı ESAS E-3'e atıf yapıyor); yalnız bu fark okundu, öbür altı dosyanın farkı okunmadı. Değişiklikler
`a3b4da4`'te yoktur ve bu raporun ölçümlerine girmedi. Commit'lenirlerse push'tan önce heyetin (en az
güvenlik ve usul) görmesi gerekir.

İki uyarı, ileride commit'lenecek belgeler için: saha raporları gerçek dosya koşularını anlatıyor
olabilir; commit'ten önce m.7 taraması ve `b38` kapısı koşmalıdır. PDF'ler metin taramasına girmez;
ayrıca okunmalıdır.
