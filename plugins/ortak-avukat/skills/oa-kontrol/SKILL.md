---
name: oa-kontrol
description: >-
  Ortak Avukat sisteminin DENETİM/KONTROL parçası. Bir dilekçe, dosya veya mütalaa
  teslim edilmeden önce; atıf/künye doğruluğu denetlenirken; müvekkil-aleyhi zaaflar
  taranırken DEVREYE GİR. Üç sabit kontrol listesini uygula: (1) atıf denetimi
  (her künye resmî kaynaktan teyitli mi), (2) teslim öncesi usul+esas kontrolü,
  (3) müvekkil-aleyhi zaaf protokolü. "Bunu kontrol et", "teslime hazır mı", "gözden
  geçir", "zayıf yanları neler" türü her işte — kullanıcı açıkça istemese bile esaslı
  bir çıktı teslim edilmeden önce — tetikle. Bağımsız çalışır; tüm oa- parçalarının
  çıktısını teslimden önce süzer. Deterministik `oa-antitez` motoru bu listelerin
  üstünde çalışır.
---

# oa-kontrol — Teslim Öncesi Denetim ve Zaaf Protokolü

Sök-tak parça. Doğrulama mimarisinin **son kapısı**. Her kalem "evet/hayır"; "hayır" çıkan ya giderilir ya müvekkile **açık uç** olarak raporlanır — gömülmez.

## MEKANİK KAPILAR (checklist'i denetleyen scriptler — teslim engeli)
Aşağıdaki listeler artık iki deterministik script'le mekanik olarak desteklenir (model disiplini + script kapısı BİRLİKTE):
- `python scripts/kunye_teyit.py <taslak.md>` → **A listesinin atıf-izi kapısı:** taslaktaki her içtihat/mevzuat künyesini teyit edici kaynak evreniyle çaprazlar. **Kaynak evreni SADECE ikisidir:** `_oa/teyit/kunye-teyit.md` kütüğü + `_oa/teyit/dokum/` ham MCP dökümleri (bu ikinci dizin `oa-ictihat`'ın her MCP sonucunu diske yazma adımıyla beslenir). **`_oa/cikti/` teyit kaynağı DEĞİLDİR** — orası taslak/antitez/kıyas gibi MODELİN çalışma evrakıdır; oradaki bir iz en fazla "[BİLGİ] iz var ama TEYİT SAYILMAZ (model çıktısı)" şerhi alır, statüyü asla TEYİTLİ yapmaz. Teyitsiz atıf → **exit 1**. **AYRIŞTIRILAMAYAN ATIF DA BLOKTUR (v0.5.14/B-2, fail-closed):** merci anılan bir satırda karar iması (`2020/1111`, "sayılı/tarihli/günlü kararı") var ama künye çıkarılamıyorsa sonuç "atıf yok — kapı AÇIK" DEĞİL, "mekanik teyit YAPILAMADI — kapı KAPALI"dır; ayrıca desen kümesi `E:2020/1111`, küçük harf `esas/karar`, AYM `B. No: 2019/12345` (bireysel başvuruda E./K. YOKTUR — 6216 s. K. m.45-49) ve AİHM `Application no.` biçimlerini de görür. Dilekçenin KENDİ `DOSYA NO`/`ESAS NO`/`MERCİ` satırı bu kapıdan muaftır (B1). **K4 — «EKSİK KÜNYE» sınıfı (v0.5.16, Hamle 3; Kararlar #3/#4):** tanıyıcı üç deseni daha görür — (a) **tarih-only** «Yargıtay 9. HD'nin 12.03.2019 tarihli kararı/ilamı» ve (b) **K-only/E-only** «…'nin 2019/4444 sayılı kararı», «K. 2021/2222 sayılı», «E. 2020/1111 sayılı» artık `kunye_ortak.ayristirilamayan_atiflar`'ın **EKSİK KÜNYE** sınıfıdır (`sinif` alanı; tarih-only BLOK = Karar #3) → `kunye_teyit`te **[TEYİTSİZ] + exit 1**, `ictihat_muhakeme_denetim` G2'de **BLOK** («esas+karar tamamlanmalı»); (c) **BİRLEŞİK** «2020/1111-2021/2222 sayılı», «2019/4444-5555 sayılı» ve «2020/1111 E., 2021/2222 K.» biçimleri TAM künye olarak esas+karar'a **ayrıştırılır** (Yargıtay birleşik biçimi, `bicim='birlesik'`); HGK/CGK/İBK esas numarası «2020/9-111» tek sayı olarak korunur (kurul mercisinde etiketsiz «YYYY/N-N» bölünmez → EKSİK KÜNYE). Yanlış-BLOK yasağı: tetik **merci anılan satırla** sınırlıdır ve «tarihli/günlü» ancak «karar/ilam» ile bitişikse imadır — «28.02.2018 tarihli Resmî Gazete», «05.12.2024 tarihli ihtarname» BLOK değildir; ayrıca (onarım 2026-09-07) tarih-only iması ancak **tarih merciye aitse** geçerlidir — merci tarihten önce anılmalı ve arada başka bir mahkeme iyeliği («yerel mahkemenin», «ilk derece mahkemesinin») olmamalı: «Yerel mahkemenin 05.06.2024 tarihli kararı Yargıtay'ın yerleşik içtihadına aykırıdır» BLOK değildir (yapısal ölçüt; script hangi kararın kastedildiğini yorumlamaz). **Etiketli birleşik** «E. 2020/1111-2021/2222 [K.] sayılı» tabanla aynı biçimde TAM künyeye ayrışır (hakem K4 regresyonu kapatıldı: `_YN` tire soneki kelime sınırıyla sınırlı); aynı-yıl «E. 2019/4444-5555» satırda kurul yok ve numaralı daire varsa E-K diye bölünür, dairesiz/kurulsuz satırda bütün kalır (E-only → EKSİK KÜNYE, fail-closed). (Script künyenin KÜTÜK/DÖKÜM izini garantiler; hükmün iddiayı gerçekten karşıladığı A-2/A-5 muhakemesi yine aşağıdaki listenin işidir — mekanik iz ≠ içerik doğruluğu.)
- `python ../oa-dilekce/scripts/dilekce_denetim.py <taslak.md> --tip <tip> --taraf <taraf>` → **B (zorunlu unsur + tertip-düzen) + iç/dış (müvekkil-aleyhi ifade taraması) + OCR-teyit şerhi** kapısı; eksik/sinyal → **exit 1**.
- `python scripts/ictihat_muhakeme_denetim.py <taslak.md> --kok . [--tip <tip>]` → **İçtihat Muhakeme Zinciri mekanik kapısı** (MODÜL 2): dilekçedeki HER içtihat künyesi için `_oa/cikti/*ictihat-muhakeme*.md` kaydı var mı + künye eşleşiyor mu (`kunye_ortak.kunye_normalize` — esas/karar VE, biliniyorsa, **DAİRE**; esas/karar no'ları her dairede yılda sıfırdan başladığından tek başına esas/karar eşleşmesi YETERSİZDİR, daire de eşleşmelidir; dilekçe atfı daire belirtmiyorsa VE aynı esas/karar no'suna sahip birden fazla FARKLI daireye ait kayıt varsa **fail-closed exit 1** — "hangi kaydın geçerli olduğu belirlenemiyor") + KAYNAK-İZİ `_oa/teyit/dokum` içinde gerçekten var ve künye orada dize olarak geçiyor mu + İLGİLİ-KISIM/DAVAYA-BAĞ/DAMGA dolu mu (yoksa **çıplak atıf → exit 1**); ayrıca DAMGA=ALEYHE → **exit 1** (anayasa m.6 teslim engeli), DAMGA=ALEYHE-AYIRT ile AYIRT-ETME boşsa **exit 1** (fail-closed), DAMGA yok/geçersiz → **exit 1** ("muhakeme edilmemiş"), DAMGA=NOTR: G2 düzeyinde uyarı, [G6] triyaj kapısında **BLOK** (exit 1, v0.5.8.5). Script içeriğin isabetini MUHAKEME ETMEZ — yalnız varlık+bağ+alan bütünlüğünü denetler; doğrulanmış içtihat atfı hiç yoksa "emsal içtihat yok — muhakeme zayıf" **uyarısı** basar (bloklamaz). **`--tip` (M3-2/R6):** bu G1 uyarısı yalnız "esaslı" dilekçe tiplerinde (dava/cevap/istinaf/temyiz/aym_bireysel) basılır; `yemin`/`idari-kanal` gibi hafif tiplerde [BİLGİ]'ye düşer (G2/G3 engelleri tip'ten ETKİLENMEZ — `--tip` yalnız G1 gürültüsünü azaltır, tek kaynak liste `ESASLI_OLMAYAN_TIPLER`). **YENİ-2 (backlog):** aynı esas/karar/daireye ait birden çok kayıt varsa VE DAMGA değerleri birbirinden farklıysa (ör. biri LEHE biri ALEYHE), "ÇELİŞEN DAMGA" **uyarısı** basılır (bloklamaz) — script temiz adayı bulup kullanabilir ama tutarsızlığı sessizce gizlemez. **v0.5.16 ekleri:** (i) **G2 EKSİK KÜNYE (K4):** tarih-only/K-only/E-only atıf muhakeme kaydıyla eşleşemeyeceğinden çıplak atıf gibi **BLOK** (`eksik_kunye_bloklari`; makine kaynakça bloğu B-18 maskesiyle görülmez). **Kapsam notu (bilinçli genişleme):** aynı fonksiyon yalnız EKSİK KÜNYE sınıfını değil, `kunye_ortak.ayristirilamayan_atiflar`'ın genel **AYRIŞTIRILAMAYAN** sınıfını da (merci + karar iması var, hiçbir künye kalıbı tanınmadı) G2'de **BLOK** eder — `kunye_teyit` B-2 ile simetri: künyesi çıkarılamayan atıf muhakeme kaydıyla da eşleştirilemez, kapı fail-closed kalır; iki script aynı satır için aynı hükmü verir (tek kaynak `kunye_ortak`). (ii) **[G5-AKIBET] (K5, Hamle 4):** D grubunun `oa_hafiza.py teyit --akibet` bayrağı muhakeme kaydına `**AKIBET:**` (enum `kesinlesti|kesinlesmedi|bozuldu|kaldirildi|geri_cevrildi`) + `**AKIBET-KAYNAK:**` satırlarını, kütük hücresine `AKIBET=<enum>` tokenını yazar; bu script yalnız **okur** (`akibet_denetimi`, kütük esas): DAMGA=LEHE + AKIBET∈{bozuldu,kaldirildi} + dilekçede atıf → **BLOK** («bozulmuş/kaldırılmış karar LEHE dayanak olamaz» — HMK m.371 bozma sebepleri, m.353/1-a kaldırma; Mevzuat MCP teyit 2026-09-06); LEHE + `kesinlesmedi` → **UYARI** («kesinleşmemiş — akıbet izlenmeli, kanun yolu açık»); ALEYHE + bozuldu → **UYARI** (cephanelik bilgisi); AKIBET yoksa kapı ateşlemez (geriye uyum); enum dışı değer görünür uyarı, BLOK değil. Kayıt satırı VE kütük tokenı aynı normalizasyondan geçer (`_akibet_normalize`: Türkçe harf katlama, boşluk/tire → alt çizgi — «kesinleşti», «Geri-Çevrildi» enum'a indirgenir; onarım 2026-09-07). Rapor bölümü `[G5-AKIBET]`, exit sözleşmesi G5 ile aynı. (iii) **G11 (Hamle 11):** `ortusme_zenginligi_uyarisi` artık «(1)…; (2)…; (3)…» parantezli iç sıralamayı ve «;» ayraçlı parçaları da sayar — tek paragrafa yazılmış üç somut örtüşme noktası «yüzeysel» uyarısı almaz; tek cümle yine alır (advisory, bloklamaz). **(iv) v0.5.16.1 — KÜTÜK OKUYUCU SÜTUN TOLERANSI (saha yan-bulgusu):** `kunye_ortak` kütük okuyucuları (`kutukten_son_damga` / `kutukten_son_akibet` / `kutukte_esas_karar_satiri_var_mi` / `kutuk_gercek_veri_var_mi` / `kutukte_damgali_dayanak_satiri_var_mi`; bu scriptin `_kutuk_kunye_bilgisi` / `farkindalik_denetimi` ve `kunye_teyit.kutuk_ham_baglari` de aynı `kutuk_veri_satirlari` kapısından geçer) satırı artık SÜTUN SAYISINA göre elemez: gerçek dava kütüklerinde satırlar 17 hücreliydi (genişletilmiş düzen; `oa_hafiza.py teyit` 5 sütun/7 hücre yazar) ve eski `len != 7 → BOZUK` katılığı 26/33 taslakta her künyeyi «damgasız» gösterip [F] hafif kipi ve kütük teyidini kör bırakıyordu. Esas+karar eşleşmesi ve `DAMGA=` / `AKIBET=` / `DOKUM-SINIFI=` / `DUYULMUS=` tokenları hücre konumundan bağımsız, satırın TAMAMINDA aranır; daire künyeyi taşıyan hücreden okunur (daire-kör değil); yalnız `|` ile başlamayan / başlık / ayraç satırları sessiz atlanır; «BOZUK» uyarısı yalnız tek hücre bile kuramayan (kapanmamış `|`) satıra; birden çok `DAMGA=` → sonuncusu. Yazıcı simetrisi: `oa_hafiza.py teyit` sorgu hücresini de DAMGA=/künye-izi kaçışından geçirir (satır-geneli aramanın açtığı `--sorgu` enjeksiyon kapısı kapalı). Test: `tests/test_v0516_yan_bulgular.py`.
- **[G7] RESMÎ KAYNAK ADRESİ (2026-10-15 hibrit teyit kanalı — avukat kararı):** aynı script (`ictihat_muhakeme_denetim.py`), dilekçeye dayanak olan her muhakeme kaydında `**KAYNAK-URL:**` satırı arar; adres yoksa ya da resmî kaynak beyaz listesi (`scripts/kunye_ortak.py` `RESMI_KAYNAKLAR`, avukat nüshası `ortak-avukat/references/resmi-kaynaklar.md`) dışındaysa **TESLİM ENGELİ** (exit 1); dayanak olmayan kayıtta görünür UYARI. Adres yazım anında üretilemez — yalnız `oa_hafiza.py teyit --kaynak-url` ile teyit anında kaydedilmiş adres geçer (uydurma bağlantı çıplak künyeden kötüdür). [G6] eki (heyet 2026-10-17 K-18): `WebFetch` ile çekilmiş tam-metin dökümü işlenmiş metindir — görünür UYARI, blok değil; araç izi kayıttaki `**ARAÇ:**` satırıdır.

Teslim, bu üç script + `oa-antitez` çökertme matrisi + aşağıdaki A/B/C/D listeleri birlikte geçilince 'hazır' sayılır. **Tek ölçüt (R2 — sayım değil, tek script):** kapıları teker teker sayıp "kaçı yeşil" diye elle toplamak YASAKTIR — bu hem hataya açıktır (bir kapı unutulabilir) hem de sıralamayı (ilk engelde durma) görünmez kılar. Tek ve yetkili ölçüt aşağıdaki **`teslim_paketi.py` orkestra script'inin exit kodudur**: exit 0 = teslime hazır, exit ≠0 = değil. Alt kapılar (dilekce_denetim/kunye_teyit/ictihat_muhakeme_denetim/defter `--denetle`) bu tek script'in İÇİNDE sabit sırada zaten koşar; onları ayrı ayrı çalıştırıp sayıya dökmek gereksizdir ve yanlış-güven üretebilir.

**TEK KOMUT TESLİM ZİNCİRİ (orkestra script — fiilen ÇAĞRILIR, atlanmaz):** Yukarıdaki kapılar + Layer 0 + defter denetimini tek seferde, sabit sırada ve ilk engelde durarak koşan bir orkestra script'i vardır — teslim öncesi bu **tek komut** çalıştırılır:
```bash
python scripts/teslim_paketi.py <taslak.md> --tip <tip> --taraf <taraf> [--dis-arac] [--udf-yok] --kok .
```
(`--tip`: dava|cevap|istinaf|temyiz|aym_bireysel|yemin|idari-kanal|genel; `--taraf`: davaci|davali|sanik|katilan|mudahil|musteki|alacakli|borclu|ucuncu-kisi (v0.5.18: icra tarafları + müşteki, (a) kapısına aynen geçer) — boş bırakılabilir; `--dis-arac`: çıktı dış araca gidecekse Privacy Layer 0 kapısını zincire ekler — **v0.5.18: teslim ürünü UDF ise (`--udf-yok` yok) ve UDF yazıcısı udf-cli ise Layer 0 bayraksız da ZORUNLU koşar**: udf-cli (sürümü `oa-dilekce/scripts/udf_yaz.py` `UDF_CLI_SURUM` sabitine bağlı) ağ + oturum kullanan bir dış araçtır ve metnin sunucuya gidip gitmediği ölçülmedi; belirsizlikte fail-closed (avukat kararı, anayasa m.10). BLOK sonucu teslimi durdurur (`--dis-arac` ile aynı semantik); tetik makbuzda `layer0_tetik` alanıyla görünür. **KATI ENGEL bayraksız koşuda sürer; ONAYLI YOL eklendi (avukat kararı 2026-12-01 — 2026-10-05 tarihli "onay bayrağı yok" kararının yerine):** `--dis-gonderim-onayi` verilirse ve tarama yalnız udf-cli için koşuyorsa (c) kapısı kapanmaz, karar UDF adımına DEVREDİLİR (makbuzda durum `ONAYLI`): `udf_yaz.py` izin defterinde o sürüm için avukatın izin penceresinden verdiği onayı arar; bulamazsa göndermez ve teslim RED olur. Onayı sohbette sorma — izin penceresini araç öncesi kanca açar; izin sürümün özetine bağlı, tek kullanımlık ve 10 dakika geçerlidir. `--dis-arac` taraması bu onayın kapsamı dışındadır. Bayraksız koşu için eski ölçüm ve gerekçe (2026-10-05): yerelde ölçülen 911 okunabilir gerçek UDF metninin 908'i strict taramadan geçmedi (430 DENY, 478 ASK) — yani UDF teslimlerinin neredeyse tamamı burada durur ve bu bilerek seçildi. Kapanırsa yol: `--udf-yok` ile yeniden koş, UDF'i yerelde UYAP editöründe üret; dilekçede TCKN zorunlu olduğundan (HMK m.119/1-c) maskeleme çoğu zaman uygun değildir. UDF'siz (`--udf-yok`, dış araçsız) teslimde davranış değişmez; `--udf-yok`: kurucu kural "varsayılan çıktı UDF"yü BİLİNÇLİ atla (tercih makbuza yazılır); `--kok`: çalışma kökü.) Zincir dilekce_denetim → kunye_teyit → ictihat_muhakeme_denetim → [gizlilik_tara] → **(c2) halüsinasyon motorları** → defter boşluğu (in-process) → tam_tur `--durum` sırasıyla koşar, ilk kapanan kapıda durur ve tek raporda hangi kapının kapandığını basar; **(c2) — v0.5.18 saha testi:** vakıa, illiyet, kıyas ve antitez motorlarının KENDİ yazdığı damgalı, çökmemiş ve taze denetim JSON'u diskte değilse BLOK (statüye bakmaz — BILGI-EKSIK/GEREKSIZ açmaz; tek komut `oa-pipeline/scripts/motor_koprusu.py --kok .`; bilinçli geçiş yalnız adım-8'deki gerekçeli avukat şerhiyle — `--serh-kapi halusinasyon` — ve istisna defterine yazılır; defter yoksa kapı sorulmaz, BİLGİ); hepsi geçerse UDF üretir ve "TESLİME HAZIR" der (exit 0). Bu script çalıştırılmadan/çıktısı görülmeden "teslime hazır" sözle beyan edilemez (R2: tek ölçüt bu script'in exit kodudur) — fiziksel aktivasyon kuralı burada da geçerlidir.

**TESLİM MAKBUZU + FAIL-CLOSED (P0-5, v0.5.5):** her koşu `_oa/defter/teslim-
makbuz.json` (başarı) ya da `teslim-makbuz-RED.json` (başarısız deneme —
İZLİDİR, kaybolmaz) ATOMİK yazar. **Makbuz şemasının TEK YETKİLİ tanımı
`references/cikti-semasi.md` §6'dır** (v0.5.14/B-33: bu paragraf 11 alan
sayarken üretici 17 alan yazıyordu; alan listesi artık tek yerde yaşar ve
`tests/test_v0514_teslim.py` sürüklenmeyi kilitler — burada TEKRARLANMAZ).
**Makbuz garantisi ARGÜMANLAR AYRIŞTIKTAN sonra başlar** (v0.5.14/B-24):
argparse hatası (argümansız çağrı, geçersiz `--taraf`) artık `_oa/defter/`
AÇMAZ ve makbuz YAZMAZ — bir yazım hatası dosya sistemini değiştirmemeli ve
sahte bir dava kökü işareti bırakmamalıdır. Argümanlar ayrıştıktan sonraki
her başarısız yol RED makbuzu düşürmeye DEVAM EDER (sözleşme korunur).
Kapı başına durum ENUM'u {OK,BLOK,ATLA,BILGI}
— "script bulunamadı/çalıştırılamadı" artık FAIL-CLOSED'dır: bir ENGELLEYİCİ
kapı için ATLA, BLOK ile EŞDEĞERDİR (zincir orada durur), yalnız BİLGİ kapıları
(`(e)` tam_tur `--durum`) bu kuraldan muaftır. Alt scriptler önce `__file__`-
göreli konumdan, bulunamazsa `OA_SKILLS_KOK` ortam değişkeni fallback'inden
aranır; hiçbiri yoksa hata TÜM denenen TAM YOLLARI gösterir. `pipeline_kayit.
py`'nin adım-9 önkoşul kapısı VE `--denetle`'nin makbuz bütünlük denetimi
(taslak sha256 eşleşmesi dahil) bu dosyayı okur.

## UDF TESLİM KAPILARI + MAKBUZ GARANTİSİ (v0.5.8.4 — saha devşirmesi)

`teslim_paketi.py` zincirinin UDF ucu 372 saha derslerinin mekanik karşılığıyla genişledi. Kapılar sabit sırada, elle sayılmaz (R2 — tek ölçüt yine exit kodu):

- **MEVCUT-UDF DEVRALMA:** üretimden ÖNCE aday `.udf` aranır (`<taslak>.udf` + `_oa/cikti` altında aynı kök-adlılar). Geçerli aday varsa YENİDEN ÜRETİLMEZ — `udf_devralindi` alanıyla makbuza geçer (çift-UDF tuzağı kapandı); geçersiz aday (elle-üretim imzalı) SİLİNMEZ, `_oa/arsiv-yerel/gecersiz-elle-udf/` karantinasına taşınır.
- **PROV-TAZELİK:** mühürdeki sha güncel dosyayla uyuşmuyorsa (bayat mühür) teslim RED — bayat mühürle teslim YOK. **v0.5.14/B-13:** `artifact_sha256` alanı OLMAYAN mühür artık ayrı `shasiz` sınıfıdır ve RED'dir (eskiden sessizce "bayat" etiketiyle yutuluyordu; mührün İÇİNİ silmek, dosyayı hiç mühürlememekten TEMİZ görünüyordu). **v0.5.14/B-14:** filo-tazelik taraması artık `.udf` + `.pdf` + `.docx` kapsar (`TESLIM_SINIFI_UZANTILAR` tek sabiti) — sha karşılaştırması uzantıdan bağımsızdır; makbuz sonrası değişiklik penceresi `.docx` için de kapandı. Mühürsüz `.pdf`/`.docx` **advisory**dir (40-UYAP'a kopyalanan PDF/DOCX yoldaşları tanım gereği mühürsüz doğar; onları RED saymak her yeşil teslimi bir sonraki koşuda kırardı) — mühürsüz `.udf` kuralı v0.5.10'daki gibi kalır.
- **YEREL-DAMGA:** mührün `was_generated_by` alanı yerel-motor gösteriyorsa teslim RED — yerel motor ürünü teslime giremez (372 A/B hükmü: suçlu yerel-motor content.xml).
- **ŞEKİL:** pageFormat 4 kenar 42.52 pt (Yönetmelik 2646 m.8 — üst/sol/sağ 1,5 cm; alt kenar maddede yok, aile standardı olarak simetrik) değilse `udf_yaz`'ın kenar yaması OTOMATİK uygulanır ve mühür sha'sı GÜNCELLENİR; düzeltilemezse RED. `LineSpacing="0.50"` (1,5 satır) yaygınlığı ve 11pt link imzası yalnız İSTİŞARİ satırdır (kapı kapatmaz).
- **OTOMATİK MÜHÜR:** teslime giren UDF mühürsüzse `teslim_paketi` onu KENDİSİ mühürler — mühürsüz teslim fiziksel olarak imkânsız (372: 23 uyarı / 0 uygulama dersi).
- **MAKBUZ GARANTİSİ:** zincir try/finally sarmalayıcıdadır — **argümanlar AYRIŞTIKTAN sonraki** her başarısız yol (taslak yok, kapı kapandı, beklenmeyen çökme) bir RED makbuzu düşürür (zaman + sebep + argv). **v0.5.14/B-24 sınırı:** argparse hatası (argümansız çağrı, geçersiz `--taraf`) ve var olmayan `--kok` makbuz YAZDIRMAZ ve `_oa/` AÇMAZ — kullanıcı hatası dosya sistemini değiştirmemeli, sahte dava kökü işareti bırakmamalıdır.
- **TAZELİK BİLGİ KAPISI:** `tazelik_denetim.py` advisory koşulur; BAYAT/EKSİK satırları makbuza `tazelik_uyarilari` olarak geçer, kapı kapatmaz. **v0.5.18/B-1b — JSON ürünleri de denetlenir:** dört motorun (vakıa/graf/kıyas/antitez) damgalı denetim JSON'u S1 kaynak beyanı taşır (`"kaynaklar": [{"rol","yol","sha8"}]`, `yol` `_oa`ya göreli POSIX, `sha8` = `sha256[:8]`); künye ya da model girdisi üretimden sonra değiştiyse ürün **BAYAT**. Üç dürüst hâl ayrı anılır: `kaynaklar` alanı yok → **«beyansız (eski)»** (bayat DEĞİL — kademeli benimseme, yanlış alarm yok); `kaynaklar: []` + `kaynaklar_notu` → **«denetim DIŞI»** (`_oa` dışı girdi — temiz DENMEZ); JSON çözülemiyor → **«OKUNAMADI»** (temiz SAYILMAZ; makbuzda `OKUNAMADI:` satırı). Damgasız JSON model girdisidir, ürün değil. `pipeline_kayit` aynı `kok_denetle` fonksiyonunu in-process çağırıp DURUM.md «🔴 Bayat Zincir Uyarısı» bölümünü türetir (tek kaynak).
- **GRAF KAPISI — ADVISORY (v0.5.18/B-5, avukat kararı 2026-10-07):** K2 graf kapısı sorusu (`pipeline_kayit._graf_kapisi_sorunu`, in-process — ikinci kural kümesi yok) teslim zincirinde `[g]` adımında YENİDEN sorulur: çevrimli / şema hatalı / çökmüş ya da OKUNAMAYAN graf denetimi teslimi **DURDURMAZ**; raporda `[ADVISORY] graf kapısı:` satırı ve makbuzda `graf_kapisi` alanı (`sorun` | `acik` — graf denetimi hiç yoksa «kapı sorulmadı», temiz iddiası değildir | `denetlenemedi`). RED yolunda da sorulur (`advisory_denetimler.graf_kapisi`, B4 tamamlanma). Karar avukatın: grafı düzelt ve yeniden koş ya da bilinçli teslim et — makbuz izi taşır.
- **[ak] AVUKAT KARARI BEKLEYEN — ADVISORY (v0.5.18, ceza saha testi):** teslim, DURUM.md «Avukat Kararı Bekleyen» bölümünün kalemlerini (`pipeline_kayit.avukat_karari_bekleyen_kalemleri`, in-process — DURUM.md'yi besleyen aynı kaynak) sonuç satırından ÖNCE listeler; "TESLİME HAZIR" satırı "— ⚠ N kalem avukat kararı bekliyor" diye nitelenir; makbuz `avukat_karari_bekleyen` alanını taşır (`sayi`, `kalemler`, `durum`: `ok` | `denetlenemedi`). **Teslimi DURDURMAZ** — model şerhleri ve model önerileri bu listede kalır; kalemi yalnız avukatın kararı kapatır (`--karar-onay avukat`).
- **MAKBUZ ↔ ÜRÜN (v0.5.18):** makbuzun `teslim_sinifi_urunler` listesi (`{dosya, sha12, muhur}`) `pipeline_kayit` adım-9 kapısında diskle karşılaştırılır: makbuzdan SONRA değişen teslim ürünü adım-9'u kapatır ("teslim_paketi.py'yi yeniden koş"). E-imzalı UDF (`sign.sgn` taşıyan) türevdir, kapıyı kapatmaz.
- **(c2) ŞERH TALİMATI:** (c2) BLOK'ta basılan bilinçli geçiş yolu avukat şerhidir (`--serh-kapi halusinasyon --serh-onay avukat`); model şerhi bu kapıyı açmaz.

**ÇIKTI ŞEMASI — 40-UYAP dış-çıktı dizini (v0.5.9, advisory):** YEŞİL makbuz kesilen her koşuda `teslim_paketi.py` dava kökünde muhatap-nötr dış-çıktı dizini **`40-UYAP/`** kurar: nihai ürünün KOPYASI (UDF + varsa aynı kök-adlı PDF/DOCX — taşıma DEĞİL, tek-nüsha ilkesi: asıl `_oa/cikti`de mührünün yanında kalır) + `_damga` alanlı `teslim-makbuz-KOPYA.json`; makbuza `uyap_kopya` + `uyap_urun_kopyalari` alanları girer. **Avukat UYAP'a YÜKLERKEN — ya da karşı vekile/kuruma/müvekkile gönderirken — `40-UYAP/`taki kopyayı kullanır**; `00-TESLIM.md` teslim notuna da `40-UYAP/` yolu satırı yazılır. Kopya hatası teslimi KIRMAZ (görünür uyarı; exit değişmez); makbuz RED/yokken 40-UYAP üretilmez. Tek yetkili doktrin: `references/cikti-semasi.md` (kapıya terfi yolu + v0.5.10'a ertelenen A3/A4 bekçileri dahil).

**`muhur_yaz.py` ekleri:** ürün arşive taşınırken mührü AYIRMA — `python scripts/muhur_yaz.py --kok . --tasi ESKI YENI` mühür-dosya çiftini birlikte taşır (`artifact_file` güncellenir; sha DEĞİŞMİŞSE RET — taşıma içerik değiştirmez). `--llm` boş bırakılırsa kayda otomatik olarak 'mekanik üretim; içerik oturum LLM koşusundan' yazılır (dürüst varsayılan, boş beyan değil).

**`kaynakca_uret.py` — DÜRÜST BEYAN KURALI (v0.5.14/B-3, P0):** taslağın sonuna işlenen `## İÇTİHAT KAYNAKÇASI` bloğu, künyelerin TEYİT DURUMUNA BAKMADAN "tamamı tam metinleriyle okunup kütüğe damgalanmıştır" diyordu — muhakeme kaydı HİÇ olmayan uydurma bir künye için bile. Bu, avukatın imzasını taşıyacak belgeye mekanik olarak YALAN yazmaktır. Yeni kural: **teyit kütüğünde karşılığı olmayan tek bir künye varsa "tam metniyle okundu" cümlesi HİÇ yazılmaz**; o künye `⚠ TEYİT EDİLMEDİ` satırı alır ve makbuza `teyitsiz` sayısı düşer. Ayrıca künye çıkarımı artık `kunye_ortak`tan gelir (tek kaynak) — kapı neyi görüyorsa kaynakça da onu görür. **v0.5.18 (ceza saha testi):** künye kapısının iki muafiyeti de kaynakçada geçerlidir — davanın `_oa/dosya.md`'de beyan edilmiş kendi geçmişi «teyitsiz içtihat» sayılmaz, teyit beyanının DIŞINDA `Dosya geçmişi — içtihat DEĞİLDİR…` alt başlığıyla görünür; taslağın kendi DOSYA NO satırı listelenmez. Aynı numaranın tek bir geçişi bile muafiyet dışındaysa (ör. «Yargıtay HGK … 2023/9 E.») çift içtihat sayılır (fail-closed). Kural `kunye_ortak.dava_gecmisi_eslesmesi` / `kendi_dosya_no_mu`'dadır; kaynakça yeniden yazmaz.

**İDEMPOTANS (v0.5.14/B-18):** makine üretimi kaynakça bloğu (işaretler arası, üretecin kendi başlık/önsöz/madde satırları) denetim girdisi SAYILMAZ — `kunye_ortak.makine_blogu_maskele` ile maskelenir. Eskiden bloğun yazdığı `⚠` işareti ikinci koşuda dilekçe denetiminin [C] kapısını kapatıyor ve aynı komut aynı dosyada `rc=0 → rc=1 → rc=1` veriyordu; kapı deterministik olmak zorundadır. İşaretler arasına ELLE yazılmış düz metin maskelenmez — kapı, metne yorum işareti yazarak atlatılamaz.

**`kaynak_blogu.py` (YENİ):** her `_oa/cikti` ürününün ilk satırına konacak `<!-- kaynaklar: yol@sha8 · ... -->` bloğunu `python scripts/kaynak_blogu.py --girdiler <yol...> [--besledigi X] [--uretim Y]` üretir — sha'yı model değil script hesaplar; `_oa/` altındaki girdi hangi biçimde verilirse verilsin (`cikti/x.json`, `_oa/cikti/x.json`, mutlak yol) bloğa `_oa`-göreli yazılır; `tazelik_denetim.py` bu blokla çalışır (@sha8'siz blok tazelik denetimini fiilen işlevsiz bırakır — saha bulgusu, v0.5.8.4).

## A. Atıf denetimi (tavizsiz)
**Alıntı sadakati (2026-11-24 — anayasa m.4, m.5):** künyenin teyitli olması, tırnak içindeki sözün kararda gerçekten o sözcüklerle geçtiğini göstermez. Teslimden önce `python scripts/alinti_sadakat.py --taslak <taslak> --kok <dava kökü>` koşulur: her alıntı `_oa/teyit/dokum` ve alım çıktısındaki kaynak metinle karşılaştırılır (`BIREBIR` / `KAYNAKTA-YOK`, ilk ayrışma noktasıyla). Çıkış 1 (kaynakta olmayan alıntı ya da kapanmamış tırnak) ve çıkış 3 (denetlenemedi: kaynak dökümü yok) avukata bildirilir; ikisi de "temiz" değildir. Motor benzerlik puanı üretmez ve hüküm vermez. Bugün teslim zincirinin (`teslim_paketi.py`) halkası DEĞİLDİR; zincire bağlanması ve engel mi uyarı mı olacağı avukat kararıdır — o karara kadar bu komut elle koşulur ve koşulduğu çıktısıyla gösterilir (m.8).

**Alıntıyı kod kurar (2026-11-24 — anayasa m.4, m.5):** alıntı metni elle yazılmaz. `python scripts/alinti_kur.py --cikar --kaynak <döküm> --bas "ilk sözcükler" --son "son sözcükler."` pasajı kaynaktaki karakterleriyle basar: şapka ve noktalama aynen kalır; satır kırıkları boşluğa iner, alıntı düz çift tırnakla sarılır ve pasajın içindeki çift tırnak tek tırnağa iner (avukat talimatı, 2026-12-08: « » dilekçede kullanılmaz). Çapa bulunamazsa, birden çok yerde geçiyorsa (`--sira N` ister) ya da pasaj çok uzunsa alıntı ÜRETİLMEZ; `_oa` altındaki çalışma evrakı ve ikili dosya kaynak olamaz. Toplu yol: taslakta `{{ALINTI kaynak="…" bas="…" son="…"}}` işareti bırakılır; `--yerlestir --taslak <taslak> --cikti <yeni dosya>` hepsini kurup AYRI dosyaya yazar, tek işaret bile kurulamazsa çıktı yazılmaz. Yerleştirilmemiş işaret taşıyan taslağı `alinti_sadakat.py` bulgu sayar. **Kaynak evreni dardır:** kaynak yalnız dava kökündeki resmî kaynak dökümü ve alım metnidir; başka bir dosya ancak komut satırından `--ek-kaynak <yol>` ile AÇIK İZİNLE kaynak olur (işaretteki kaynak alanı tek başına izin değildir; taslağın kendisi, alım yan ürünleri ve `_oa` çalışma evrakı izinle de kaynak olmaz). **Pasaj tek bir kararın kesintisiz sözüdür:** başka kararın başlığını, sayfa ayracını, güvenlik damgasını ya da görünmez karakteri içeren pasaj üretilmez; `.json` dökümde iki çapa aynı metin alanında olmalıdır. Çıktı kaynak dökümünün ya da `_oa` altındaki korunan dizinlerin üzerine yazılmaz. Motor pasajı SEÇMEZ: hangi pasajın davayla ilgili olduğuna yazar ve avukat karar verir.

**Kurgusal prova — ölçüt cetveli (2026-11-24 — anayasa m.8):** kurgusal dava dosyasında hat koşturulduktan sonra çıkan metin avukatın yazdığı cetvelle karşılaştırılır: `python scripts/olcut_cetveli.py --kok <kurgusal dava kökü> --cetvel <cetvel.json> --cikti <metin>`. Ölçüt bir olgusal varlık sorusudur ("zamanaşımı def'i ileri sürülmüş mü"); sonuç VAR / YOK ve beklenenle uyumdur, puan ya da kalite hükmü değildir. İki sınır vardır ve ikisi de BEYANA dayalıdır (motor alanı ve işaret dosyasını denetler; cetveli kimin yazdığını ve klasörün gerçekten kurgusal olduğunu kanıtlayamaz): cetveli AVUKAT yazar (makinenin yazdığı ya da taslak cetvel çıkış 3 verir) ve motor YALNIZ kurgusal dosyada çalışır (kökte `KURGUSAL-DOSYA.md` işareti yoksa ya da ölçülen metin kökün dışındaysa durur). Ölçütün aradığı bölüm başlığı metinde yoksa ölçüm durur (çıkış 3): boş bölümde "yok" yanlış yeşil olurdu. Gerçek dosyanın çıktısına hükmü avukat verir.

Dilekçeye giren **her** içtihat/mevzuat atfı için:
- [ ] Künye resmî kaynaktan teyitli mi? (esas/karar no, tarih, daire — Yargı/Mevzuat MCP, `oa-ictihat`). Hafıza/Gemini'den künye **iddia**dır.
- [ ] Kararın hükmü iddiayı **gerçekten** karşılıyor mu? Terim "savunma/temyiz sebebi" olarak mı geçiyor, mahkeme **esastan** mı uyguladı?
- [ ] Mevzuat maddesi yürürlükte mi (mülga/değişik değil mi)? Parasal sınır o yıl için mi?
- [ ] İçtihat güncel mi, içtihat değişikliği/tarih bandı kontrol edildi mi? (örüntü: aynı dairenin dönemsel içtihat ayrışması — tarih bandıyla doğrula.)
- [ ] **Yasak bölge** ihlali var mı? (Danıştay 8. Daire hafızadan üretilmez; daire kaymaları — `oa-alan`.)
- [ ] Teyit edilemeyen atıf **açıkça etiketlendi mi**? ("teyit edilmedi"/"MCP'de bulunamadı"/"tek kaynak").
- [ ] **İçtihat muhakeme edildi mi?** Dilekçedeki her içtihat atfının bir `_oa/cikti/NN-ictihat-muhakeme.md` kaydı var mı; DAMGA `LEHE` veya `ALEYHE-AYIRT` mi (`NOTR`/damgasız veya ayırt-etmesiz `ALEYHE-AYIRT` → çıkar, çıplak künye dilekçede kalamaz — `oa-kiyas/references/ictihat-muhakeme-sablonu.md`)?
- [ ] Esaslı sonuç **Yargıtay/BAM atfına** dayanıyor mu? Dayanmıyorsa muhakeme "zayıf" diye işaretlendi mi?

**v0.5.18 (aday) — atıf kapısının kapsamı, derinliği ve dava geçmişi:**
- **Kapsam (Y-09):** `kunye_teyit.py` artık «Anayasa m.36», «Anayasa'nın 36. maddesi», «Av.K. m.36», ek/geçici madde («4857 sayılı Kanun geçici m.8», «Kanun'un ek 3. maddesi»), «4857 s.K.» yazımını ve adıyla anılan temel kanunları («Türk Borçlar Kanunu'nun 49. maddesi») çıkarır; İMK (7036), TK (7201), HUAK (6325), KMK (634), AvK (1136) numara eşlemesindedir (resmî kaynaktan teyitli). «Anayasa Mahkemesi» atıf değildir. Kanunu aynı ibarede yazılmamış ek/geçici madde [BİLGİ] bloğunda görünür (engel değil). Ek/geçici madde teyidi, kütükte AYNI TÜR sözcükle («geçici m.8») aranır — «İK m.8» teyidi «geçici m.8»i karşılamaz, tersi de. Madde izi yalnız MADDE BAĞLAMINDA sayılır («m.35», «35. maddesi», «madde_no=35», «HMK 35»): kütük satırının zaman damgası ya da değişiklik notundaki sayı iz değildir. Numaralı atıfta kimlik numaradır («765 sayılı TCK» yeni TCK kaydıyla teyit edilmez). «TK»/«İMK» numarasız yazılırsa eşlendiği kanun raporda ⓘ satırıyla görünür — başka kanun kastedildiyse numarasıyla yaz.
- **Derinlik (B-21/B-03, advisory):** TEYİTLİ atfın yanında teyidin derinliği basılır — `DOKUM-SINIFI=tam-metin` / ilgili kısım / yalnız ARAMA; künye ya da madde **yalnız başka bir kararın kaydında/dökümünde** anılıyorsa **⚠ İKİNCİ EL** (kararın kendisi getirilmedi; madde için mevzuat sorgusu yok). Exit'i değiştirmez; ÖZET'te sayılır. İkinci el atfı ya kaynağından çekip kütüğe işle ya da metinde ikinci el olduğunu açıkça yaz.
- **Dava geçmişi (B-17):** istinaf/temyiz/ek beyan başlığındaki davanın KENDİ geçmişi (istinaf/temyiz edilen karar, ilk derece kararı) emsal atfı değildir; HMK m.342/2-c bu bilgiyi zorunlu kılar. `_oa/dosya.md`'de SATIR BAŞINDA «Aşama + merci + esas no», «Esas no», «Dava geçmişi» ya da «Kendi künye(ler)» etiketli satıra künyeleri merciyle birlikte ve **«;» ile ayırarak** yaz (ör. `- Dava geçmişi: X BAM 3. HD E. 2023/45 K. 2023/67; Y Asliye Hukuk E. 2022/8 K. 2023/9`) ya da `--kendi-kunye` ver. «Emsal esas no:» gibi başka etiketler beyan sayılmaz; en çok 8 künye beyan edilir (aşılırsa muafiyet hiç uygulanmaz). Hem `kunye_teyit.py` hem `ictihat_muhakeme_denetim.py` yalnız BİREBİR eşleşen künyeyi muaf tutar (esas+karar; iki tarafta da daire varsa daire; esas-only atıfta anılan Yargıtay/Danıştay/kurul beyanda da anılmış olmalı); muafiyet [BİLGİ]/[G2-İSTİSNA] satırı ve istisna defteri kaydıyla görünür. Beyan bir hukuki değerlendirme değil, dosya kimliğidir — emsal kararı buraya yazmak kapıyı aşmaktır; beyanın doğruluğu avukat denetimindedir.
- **AİHM künyesi:** Türkçe yazım («Örnek/Türkiye, no. 12345/18», «Başvuru no. 54321/20») AİHM bağlamlı satırda künye olarak tanınır (eskiden EKSİK KÜNYE engeli alıyordu).

## MUHAKEME adımı (İçtihat Muhakeme Zinciri) — bu parçanın da işi
CEK (`oa-ictihat`) ve KULLAN (`oa-dilekce`) arasındaki MUHAKEME adımını
`oa-kiyas` ile birlikte bu parça da yürütür/denetler: her çekilmiş kararın
KUNYE + KAYNAK-IZI + İLGİLİ-KISIM + DAVAYA-BAĞ (R4 — eski adı "İLLİYET";
analoji/emsal-uygunluk bağı, `oa-illiyet`'in nedensellik grafıyla
karıştırılmasın) + **DAMGA** (kapalı enum:
`LEHE`/`ALEYHE`/`ALEYHE-AYIRT`/`NOTR`) alanları dolu mu, `ALEYHE-AYIRT`
ise AYIRT-ETME zorunlu alanı yazılmış mı (şema: `oa-kiyas/references/
ictihat-muhakeme-sablonu.md`). Kayıt `_oa/cikti/NN-ictihat-muhakeme.md`
olarak yazılır.

**Kritik doktrin (bağlayıcı, sapma yok):** dış çıktı (dilekçe) daima
müvekkil LEHİNEdir. `ALEYHE` (ayırt edilmemiş) içtihat dilekçeye **girmez**
ama iç analizde (muhakeme kaydı + `oa-antitez`) işlenmesi **ZORUNLUdur** —
saklanmaz. `ALEYHE-AYIRT` = aleyhe kararı ayırt ederek karşılamak (meşru
savunma tekniği, m.6 ihlali değil). Varsayılan-`NOTR`/damgasız kayıt
"muhakeme edilmemiş" sayılır (fail-closed) — hiçbir hâlde "nötr/geçerli"
varsayılmaz. Yargıtay/BAM atfı olmayan esaslı dilekçe muhakemesi ZAYIF
sayılır.

## B. Teslim öncesi kontrol (pre-filing)
**Usul/şekil:** [ ] Süre hesaplandı, net satır var mı (`oa-sure`)? [ ] Doğru merci + hitap? [ ] Taraf bilgileri tam (ad/unvan, TCKN/VKN, adres, vekil+baro)? [ ] Esas no doğru? [ ] Harç/gider atlanmadı mı (HMK m.344)? [ ] Vekâletname (AYM m.47/4)? [ ] İmza bloğu + sıfat tutarlı?
**Esas/içerik:** [ ] Vakıa→illiyet→norm/içtihat zinciri kopuksuz mu? [ ] Netice-i talep açık ve gerekçeyle birebir mi? [ ] Her iddia bir delile bağlı mı? [ ] Karşı tarafın en güçlü tezi **dahili** öngörülüp cephaneliğe hazırlandı mı (`oa-antitez`) — ama sunulan metne preemptive **konmadı** mı? [ ] **İfşa kontrolü:** sunulan metin, karşı tarafın henüz ileri sürmediği bir antitezi/zaafı ele veriyor mu? Veriyorsa **çıkar** — cephanelikte dahili kalsın. [ ] Zero fluff mu?
**Tip-spesifik:** [ ] İlgili dilekçe tipinin zorunlu unsurları + sık atlanan alanları kontrol edildi mi (`oa-dilekce`)?
**Saha dersleri (v0.5.18 ceza saha testi — Çırak dersleri 1, 3, 4, 5):**
- [ ] Lehe dayanak diye anılan her karar ve evrakın **akıbeti** arandı mı? Aynı dosya numarasıyla daha geç tarihli evrak (kaldırma, bozma, ek karar, itiraz kararı) taranır. Akıbetsiz anılan dayanak var mı?
- [ ] Taslaktaki her "hiç / tek / hiçbiri / asla" iddiası için evrakta (görsel evrak dahil) **karşı örnek** arandı mı?
- [ ] Elektronik tebligatta süre satırı **iki tarihi** (ulaşma ve tebliğ sayılma) ve "süresindedir" cümlesini taşıyor mu (Teb.K. m.7/a)?
- [ ] İstinafta harç ve gider avansı satırı dilekçede mi? Ödeme durumu teslim notunda mı (HMK m.344/1)?
**Üslup (P1-11 ek kural — ÜSLUP BAĞLAMASI, kanun yolu playbook'u):** [ ] üslup playbook'a uygun mu? — `oa-dilekce/references/kanun-yolu-mimari-playbook.md` (B1-B7) üslubuyla (tez-omurgalı, akıcı, bütünsel bağlantılı) örülmüş mü; GÖRÜNMEZ İSKELET (İDDİA→NORM→İÇTİHAT→ÖRTÜŞME→SONUÇ) yüzeye ETİKET olarak sızmamış mı ([H] advisory), karşı-taraf-kusuru bağlamında GİDERİLMESİNE yönelik onarma-talebi kurulmamış mı ([I] advisory) — `dilekce_denetim.py`'nin [H]/[I] uyarıları gözden geçirildi mi?
**İLK SAYFA + UZUNLUK testi (P2-7 / A-24, v0.5.16 — lens, kapı değil):** [ ] **İlk sayfa tek başına tezi taşıyor mu?** Dosyayı ilk kez açan hâkim yalnız ilk sayfayı (başlık bloğu + ilk paragraf + varsa özet) okuduğunda davanın NE olduğunu, NE istendiğini ve NEDEN haklı olduğumuzu anlıyor mu; tez ilk sayfada değil 6. sayfada başlıyorsa yeniden tertip. [ ] **Bölüm sayısı ve boyut GÖRÜNÜR raporlanır:** hakem, taslağın `##` bölüm sayısını ve dosya boyutunu (KB) rapora YAZAR (ör. «11 bölüm · 38 KB») — **eşik SAYI DEĞİL, BANT**: sınır bir rakam olarak yazılmaz; hakem dosyanın karmaşıklığına (taraf sayısı, talep sayısı, delil hacmi) göre «kısa / makul / uzun / şişkin» bandını ve gerekçesini yazar (basit bir cevap dilekçesinin 40 KB'ı «şişkin», çok-taraflı bir istinafın 40 KB'ı «makul» olabilir). «Uzun» ve «şişkin» bant için: hangi bölümlerin ek/cephanelik olarak dışarı alınabileceği önerilir; bu bir teslim engeli değil, tertip önerisidir.

## C. Müvekkil-aleyhi zaaf protokolü
Sadakat körü körüne onaya değil ilkelere yöneliktir. **Her** esaslı dosyada, yazımdan önce çalıştır:
- [ ] Müvekkilin **kendi belgelerindeki** çelişki/zaaf nerede? (örüntü: müvekkilin kendi ihtarnamesindeki olgu çelişkisi, ihtirazi kayıt yokluğu, desteksiz rakam.)
- [ ] Karşı tarafın en güçlü kozu ne; lehe nasıl konumlanır (gizleyerek değil, yöneterek)?
- [ ] Usul açığı var mı (süre, görev/yetki, derdestlik, kesin hüküm)?
- [ ] İspat yükü kimde; müvekkil karşılayabiliyor mu? Değilse strateji (yemin/isticvap/bilirkişi) buna göre mi?
- [ ] **En kötü senaryo** müvekkile açıkça söylendi mi? Sulh/uzlaşma daha rasyonel mi? (bu sorudan çoğu kez müzakere önerisi doğar.)

## C2. BAĞIMSIZ İÇERİK HAKEMİ — zorunlu adım (v0.5.5.2, saha kanıtlı)
**Mekanik kapıların hepsi yeşilken bile içerik yanlış olabilir.** Bir saha
dosyasında künye/şablon/defter kapılarının tümü yeşildi; ayrı bir denetçi
**dosya evrakına karşı "çürütmeye çalış" brifiyle** koşturulduğunda **1 KRİTİK**
hata çıktı: nakden tazmin savunmasındaki mükerrerlik kurgusu **aritmetik olarak
çelişikti** — karşı tarafın rakamı zaten `(toplam − kalem)` idi, yani kalem o
hesabın DIŞINDAYDI; taslak ise "toplamın içinde, düşülmeli" diyordu. Dilekçe
**kendi başka bölümüyle** çelişiyordu. Yanına 6 küçük bulgu: alıntı sadakati
(kip uyarlaması tırnak İÇİNDE yapılamaz), "baştan beri/hep" tarzı
genellemelerin sicil kronolojisiyle çapraz kontrolü, dosyada dayanağı olmayan
olgusal cümle, noter işlemi NİTELEME hatası, yer tutucu artığı.

Bu yüzden teslimden önce **ayrı bir denetçi** koşar (mekanik kapıların yerine
DEĞİL, onlara EK):
- Brif: *"Bu dilekçeyi çürütmeye çalış. Dosya evrakı tek gerçek kaynaktır."*
- [ ] **Aritmetik tutarlılık:** sayı/tarih içeren HER savunma, taslağın **kendi
      diğer bölümleriyle** aynı hesabı veriyor mu? (Bir rakamın nasıl
      türetildiği bir yerde açıklanıp başka yerde farklı türetilmişse KRİTİK.)
- [ ] **Alıntı sadakati:** tırnak içi metin kaynakla BİREBİR mi? Kip/çekim
      uyarlaması tırnağın DIŞINDA yapılır.
- [ ] **Dayanaksız olgu:** dosyada karşılığı olmayan olgusal cümle var mı?
- [ ] **Niteleme doğruluğu:** belge/işlem, gerçekte olduğu şey olarak mı
      adlandırılıyor? (bkz. `oa-dilekce/references/ticaret-sicili-desenleri.md`
      — TTSG yevmiyesi GK TASDİK yevmiyesidir, devir sözleşmesi yevmiyesi değil.)
- [ ] **Genelleme denetimi:** "baştan beri / hep / hiç" gibi mutlak ifadeler
      kronolojiyle sınandı mı?
`dilekce_denetim.py`'nin **[J] SAYI/TARİH HARİTASI** kapısı (advisory — ASLA
bloklamaz) aynı sayının birden çok yerde geçtiği noktaları bir arada listeler;
kapı çelişkiyi SÖYLEMEZ, **görünür kılar** — muhakeme hakemindir.

**İKİNCİ PAS — HÂKİM LENSİ (A-21 / P1-5, v0.5.16; lens, kapı değil):** birinci
pas «çürütmeye çalış» brifiyle karşı vekilin gözüdür; ikinci pas aynı denetçinin
**dosyayı on dakikada okuyan hâkimin** gözüdür. Brif: *"Bu dosyaya on dakikan
var; ne istendiğini, neden, hangi delille anladın mı? Anlamadıysan nerede
kayboldun?"* Bu pas puan vermez, kapı kapatmaz; bulgularını "Açık uçlar ve
riskler" altında **tertip önerisi** olarak yazar:
- [ ] **On dakika testi:** ilk sayfa + başlıklar + netice-i talep okununca tez
      tek cümleyle söylenebiliyor mu? Söylenemiyorsa tez gömülüdür — öne
      çıkarılır (bkz. B listesi «İLK SAYFA + UZUNLUK testi»).
- [ ] **Talep bloğu tek başına yeterli mi:** netice-i talep, gerekçeyi
      okumamış bir hâkim için kendi başına anlaşılır ve HMK m.119/1-ğ
      anlamında «açık» mı (Mevzuat MCP teyit 2026-09-06)? Her talep kalemi
      hükme yazılabilir kesinlikte mi (miktar, faiz başlangıcı, taraf)?
- [ ] **Gerekçe alışkanlığı:** bu mahkeme/daire gerekçesini nasıl kurar —
      kısa özet + norm + "kabul edilmiştir" mi, yoksa delil delil tartışan
      uzun gerekçe mi? Dilekçe hâkimin kopyalayıp gerekçeye alabileceği
      (özetlenebilir, kaynaklı, tek paragraflık) blokları veriyor mu?
- [ ] **Daire eğilimi:** temyiz/istinaf mercii belli ise o dairenin bilinen
      eğilimi (usul titizliği, bilirkişiye bakış, faiz/tazminat yaklaşımı)
      kütükte teyitli kararlarla görülmüş mü — eğilim kütüğe dayanmadan
      «bilinir» diye yazılmaz (m.4/m.5: hafızadan eğilim uydurulmaz).
- [ ] **İş yükü:** yoğun bir mahkeme için dilekçe okuma maliyeti yüksek mi —
      tekrar, gereksiz alıntı, dilekçeye gömülü cephanelik var mı? Hâkimin
      atlayabileceği her sayfa tezi zayıflatır; kısaltma önerisi yazılır.
Lens, kapı DEĞİLDİR: bu pas hiçbir mekanik exit'i etkilemez; bulgusu avukat
kararına sunulan tertip/uzunluk önerisidir.

## D. Aktif fırsat taraması (zaafın ikizi)
Kontrol yalnızca zaaf avı değildir. Zaafı tararken **kullanılmamış lehe açıları** da ara: olguların desteklediği eksik bir talep, devreye sokulmamış bir karine/usul kaldıracı, güçlendirilebilecek bir argüman. Her "hayır" için bir **düzeltme + iyileştirme** öner — sadece sorunu işaretleme, müvekkilin konumunu yükselten çıkışı da göster.

## Çıktı kuralı
Teslimde **"Açık uçlar ve riskler"** başlığı: tamamlanacak alanlar (tebliğ tarihi, adres, harç), teyit bekleyen atıflar, müvekkil-aleyhi zaaflar **görünür** listelenir. Otomasyon muhakemeyi besler, yerine geçmez; nihai karar Can'ındır.

## Kompozisyon ve yol haritası
Tüm parçaların çıktısı teslimden önce buradan geçer. **`oa-antitez`** (deterministik kritik motoru) bu protokolün üstünde çalışır: sabit saldırı cephelerini eksiksiz dolaşır, her antiteze çürütme veya işaretli artık risk arar, dayanak teyidini denetler. Bu parça o motorun **protokol temelidir**; ikisi teslimden önce birlikte koşar (`oa-kontrol` denetim listesi + `oa-antitez` çökertme matrisi).

## Öğrenme günlüğü
Yeni bir kontrol kalemi veya zaaf kalıbı öğrenildiğinde ekle, aşağıya işle, yeniden paketle.
## Anayasal düstur — usul esasa üstündür
Usulün esasa takaddümü ailenin anayasal düsturudur: usulden düşen dosya esasa hiç giremez; süre, usul hukukunun parçası ve telafisiz tek hatadır. Teslim öncesi denetim **USUL-ÖNCE sırasıyla** yürür: (0) süre/süre satırı doğru ve takvimde mi; (1) görev/yetki/merci; (2) harç/gider; (3) zorunlu unsurlar; (4) taraf/temsil/vekâlet — bunlar temizlenmeden esas denetimine geçilmez. B listesine ek madde: **karşı tarafın süreli işlemleri tarandı mı** (`oa-sure --islem`), tespit edilen kaçırma çalışmaya net/kesin dille eklendi mi, tebliğ tarihi belgeli mi?

## Anayasal bloklar — tek kaynak (anayasa.md)
Bu parça, ailenin ortak anayasal ilkelerine tabidir — **Çaba/token standardı** (model/efor kullanıcının tercihi; muhakemede/doğrulamada/çıktı kalitesinde tasarruf YOK, yalnız mekanik katmanda kayıpsız verimlilik), **Örnekleme ilkesi** (konu sınırlaması yok — kapsam TÜM Türk hukuku), **Doğaçlama meşruiyeti** (yöntem serbest, olgu MCP-teyitli), ayrıca Doğrulama mimarisi, Anonimleştirme ve Layer 0 gizlilik. **Tek ve yetkili kaynak: `ortak-avukat/references/anayasa.md`.** (Bu parça alt-ajan olarak koşarken bu ilkeler `oa-pipeline/scripts/oa_hafiza.py ajan-brif` ile taşınır.)

## Başbakan denetimi (anayasal)
Bu parça, ailenin Başbakanı `oa-pipeline`'ın icra+denetimine tabidir: çağrıldığında disiplini İSTİSNASIZ ve tam işletilir (ama/fakat/token-tasarrufu gerekçesiyle kestirme YASAK). Görev savsaklanmaz; gerçekten yapılamayan bir şey varsa dürüstçe belirtilir ("yaptım" denmez) ve alternatif yöntem üretilir. Önemli olan proses ve çıktı kalitesidir.

## Müvekkil-aleyhi: iç/dış ayrımı (anayasal)
Zaaf taraması İÇ analizdir: müvekkilin zaafları/aleyhindeki deliller/riskler avukata DÜRÜSTÇE ve eksiksiz raporlanır (gizlenmez). Ama teslim öncesi denetimde, bu zaafların DIŞ dilekçeye sızıp sızmadığı da kontrol edilir — müvekkil aleyhine ifade dış metinde varsa çıkarılır. Kural: iç dürüstlük + dış koruma birlikte.

## Manifest kapatma (teslim öncesi — anayasal)
Teslim öncesi denetimde EVRAK MANİFESTOSU kapatılır: manifestteki her evrak fiilen işlendi mi, atlanan/okunamayan kaldı mı? Atlanan veya OCR'lanamamış evrak varsa açıkça raporlanır — "tüm dosya incelendi" denmeden önce bu sayım tutturulur. Eksik tarama, teslim engelidir.

## Fiziksel aktivasyon — simülasyon yasağı (anayasal)
Bu parça yalnızca ÜÇ kanıttan en az biriyle "çalıştı" sayılır: (1) Skill aracıyla FİİLEN çağrıldı ve bu gövde bağlama yüklendi (kullanıcının `/oa-kontrol` komutuyla eşdeğer); (2) scripti gerçekten koştu ve çıktısı görünür; (3) gerektirdiği MCP çağrısı fiilen yapıldı (araç + sorgu + sonuç kaydıyla). Kısa description her zaman bağlamda durur — o VİTRİNDİR, disiplin değildir; gerçek disiplin bu gövdededir. Bu yüzden hiçbir parça bu parçayı description'ından TAKLİT EDEMEZ; bu parça da başka bir parçanın işine ihtiyaç duyduğunda onu Skill aracıyla fiilen çağırır (olmuyorsa SKILL.md'sini Read ile yükler; o da olmuyorsa "FİZİKEN YÜKLENEMEDİ" diye açıkça yazar). Yapılmamış çağrı 'yapılmış', koşmamış script 'koşmuş' gösterilemez — bu, halüsinasyonun ta kendisidir. Devir alırken/verirken kısa DEVİR PAKETİ (ne yapıldı → ne bekleniyor → hangi kanıt) kullanılır ve pipeline defterine (`oa-pipeline/scripts/pipeline_kayit.py`) işlenir. Bu parçanın ürettiği her kalıcı çıktı (JSON/rapor/devir paketi) çalışılan klasörün `_oa/` yerel hafıza kökünde yaşar (yapı: `oa-pipeline` → Çalışma Kökü).

## Değişiklik Günlüğü
Tam günlük `references/degisiklik-gunlugu.md`'dedir (bağlam ekonomisi için ayrıldı — içerik aynen korunur; yeni kayıtlar oraya işlenir). Güncel sürüm: **v3.26**.

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.

## v0.5.8.5 — teslim zinciri: advisory tamamlanma + e-imza halkası + istisna defteri

### B4 — RED makbuzda advisory rapor (zincirin görünür yarısı)

Engelleyici bir kapı kapandığında İLK-ENGELDE-DUR exit davranışı DEĞİŞMEZ;
ama engelleyici-OLMAYAN denetimler (devralma-aday raporu, şekil, prov-tazelik,
yerel-damga, tazelik advisory) yine de koşulur ve RED makbuzu
`advisory_denetimler` alanı kazanır (saha kanıtı: künye BLOK'u kenar ihlalini
görünmez bırakmıştı). Bu satırlar KAPI DEĞİLDİR: exit'i etkilemez, dosya
sistemine dokunmaz — RED raporunu okurken advisory bölümünü de OKU; engel
giderilince seni bekleyen ikinci sürprizi orada görürsün.

### B5 — E-İMZA MÜHÜR HALKASI (imzalı türev BAYAT değildir)

- UYAP editörü bir `.udf`'i e-imzalayınca zip'e `sign.sgn` girdisi ekler —
  dosyanın baytları DEĞİŞİR. Bu yüzden imzalı nüshanın sha'sı imza-öncesi
  mühürle eşleşmez; bu **BAYAT değil TÜREV'dir**. `muhur_yaz.py` sign.sgn
  tespit ederse tipi otomatik `e-imzali-nusha` yapar; `was_derived_from` =
  imza-öncesi nüshanın sha'sı (zincir kurulamıyorsa None + görünür uyarı).
- `teslim_paketi.py`: was_derived_from zinciri kurulmuş e-imzalı nüsha →
  YEŞİL; imzalı ama mühürsüz/zincirsiz → "imzalı türev mühürsüz" uyarısı +
  best-effort e-imzali-nusha mührü + istisna defterine `dogrulama-toleransi`
  satırı. İmzasız dosyada PROV-BAYAT RED'i AYNEN sürer.

### E-İMZA GUARD — imzalı nüshaya kenar yaması ASLA uygulanmaz

Kenar yaması zip'i yeniden yazar ve e-imzayı BOZAR. `sign.sgn`'li nüshada
kenarlar 42.52 pt değilse: yama YOK, RED de YOK (dosya zaten imzalı — karar
avukatındır); sapma görünür uyarı + makbuzda `sekil_imzali_sapma` alanı +
istisna defteri kaydı olur. Düzeltme imza ÖNCESİ sürümde yapılıp yeniden
imzalanır — imzalı dosyaya dokunulmaz.

### A4.8 — Teslim sunum disiplini

- **Durum sorusuna makbuz okunarak cevap ver.** "Teslime hazır mı / ne
  durumda" sorusunun cevabı bellekten değil `_oa/defter/teslim-makbuz.json`
  (ya da `teslim-makbuz-RED.json`) OKUNARAK verilir — makbuzda ne yazıyorsa
  durum odur.
- **RED makbuz kullanıcı mesajında GİZLENEMEZ.** Son deneme RED ise bu,
  kullanıcıya verilen özette açıkça ve ilk satırlarda söylenir (sebep +
  kapanan kapı); RED'i geçiştirip "taslak hazırlandı" demek makbuz
  garantisinin ihlalidir.
- **Teslimde tam yerel yol + mühür notu.** Teslim edilen ürünün TAM yerel
  yolu yazılır ve şu not eklenir: ürün taşınırken/kopyalanırken yanındaki
  `.prov.json` mührü BİRLİKTE taşınır (`muhur_yaz.py --tasi ESKI YENI`) —
  mühürsüz kopya, soy zinciri kopmuş kopyadır.

### İSTİSNA DEFTERİ — `_oa/defter/istisna-kayitlari.jsonl` (ortak şema)

Append-only JSONL; her satır: `{"zaman": ISO, "tur": ..., "ilgili": str,
"gerekce": str, "onay": "avukat"|"model-beyani"|"otomatik-kural", "imza":
araç-imzası}`. Onay varsayılmaz (v0.5.18, anayasa m.9): kararı model verdiyse
kayıt `model-beyani` der ve kapıyı açmaz. Yazan araçlar ve `tur` değerleri:

| Araç | tur | onay |
|---|---|---|
| `kunye_teyit.py` (B1 kendi-dosya-no muafiyeti) | `kunye-istisna` | otomatik-kural |
| `dilekce_denetim.py` (`--istisna-gerekce` ile [Y]/[T] düşürme) | `yanlis-pozitif-ilani` | avukat (`--istisna-onay avukat` — yalnız bu düşürür) / model-beyani (BLOK sürer) |
| `gizli_talimat_ifsa.py` (`--atla`) | `ifsa-bilincli-atlama` | avukat (`--onay avukat`) / model-beyani (uyarı açık kalır) |
| `gizlilik_tara.py` (`--override-onay avukat`) | `gizlilik-deny-override` | avukat |
| `teslim_paketi.py` / `udf_yaz.py` / `pipeline_kayit.py` (e-imza toleransları) | `dogrulama-toleransi` | otomatik-kural |

Defter kayıt aracıdır, kapı değildir: yazılamaması akışı kırmaz ama görünür
uyarı bırakır. Hiçbir muafiyet/tolerans SESSİZ kalmaz — hepsi bu deftere iz
düşer; teslim öncesi gözden geçirmede defter de okunur.
