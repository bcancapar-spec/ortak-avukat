---
name: oa-vakia
description: >-
  Ortak Avukat sisteminin VAKIA/DELİL YÖNETİM parçası. Bir dosyanın olgu ve delil
  tarafını disipline eder: olayların kronolojisini kurar, her iddiayı dayandığı
  delile eşler, ispat boşluklarını ve hiçbir iddiaya bağlanmamış (yetim) delilleri
  yakalar, dosyayı tasnif eder. "Olayları sıralayalım", "kronoloji çıkar", "hangi
  delil neyi ispatlıyor", "ispat yükü", "dosyayı düzenle/tasnif et", "elimizde ne var"
  → kullanıcı açıkça istemese bile bir dosya analiz edilirken veya dilekçe öncesi
  tetikle. Hukukta güçlü olan sistemin olgu/delil yarısını tamamlar. Deterministik
  motor (bundled script) kronoloji + iddia↔delil matrisini ve boşluk denetimini üretir.
  Bağımsız çalışır; `oa-interview` (olgu toplama), `oa-dilekce` (vakıa anlatımı/deliller),
  `oa-antitez` (ispat/delil cephesi) ile takım oynar.
---

# oa-vakia — Vakıa ve Delil Yönetimi

Sök-tak parça. Gerçek davada işin yarısı olgu ve delildir; sistem hukukta güçlü, burada bu yarıyı disipline eder. Görevi: **kronoloji kur · iddiayı delile eşle · ispat boşluğunu ve yetim delili yakala · dosyayı tasnif et.**

## Deterministik motor
Script hukuki değerlendirme yapmaz; **sıralar, eşler, boşluk/yetim tespit eder.** İspatın yeterliliğine ve delilin caizliğine muhakeme + `oa-antitez` (ispat/delil cephesi) karar verir.

```bash
python scripts/vakia_matris.py --iskelet > _oa/cikti/04-vakia.json  # iddia+olay şablonu (STDOUT = saf JSON)
python scripts/vakia_matris.py --dogrula _oa/cikti/04-vakia.json   # kronoloji + matris + boşluk
```
`--iskelet` **yalnız JSON'u stdout'a** basar; banner/açıklamalar stderr'e gider (v0.5.14 — yukarıdaki yönlendirme önceden ayrıştırılamaz bir dosya üretiyordu). Girdi JSON'unun kökü sözlük değilse script traceback yerine tek satırlık hata verip exit 1 döner.
Çıktı: **(1) Kronoloji** (tarihe göre sıralı; tarihsizler ayrı işaretli), **(2) İddia↔delil matrisi** (her iddiayı destekleyen olaylar), **(3) İspat boşlukları** (belgeli/somut delili olmayan iddialar — ispat yükü riski), **(4) Yetim deliller** (hiçbir iddiaya bağlanmamış olgular) ve geçersiz referans/ispat-durumu denetimi.

## İş akışı
1. **Olguları topla** (`oa-interview` çıktısından) ve iddiaları belirle.
2. Her olayı `{tarih, olgu, belge, destekler:[iddia], ispat_durumu}` olarak gir; `--dogrula` ile kronoloji + matrisi üret.
3. **İspat boşluklarını kapat:** delilsiz iddia için ya delil bul ya stratejiyi değiştir (yemin/isticvap/bilirkişi → `oa-dilekce`). Boşluk kapanmazsa **açık uç** olarak müvekkile raporla.
4. **Yetim delilleri** değerlendir: ya bir iddiaya bağla ya da neden tutulduğunu not et (gereksizse çıkar).
5. **Dosya tasnifi:** belgeleri kronoloji + iddia eşlemesine göre etiketle; UYAP arşivi/indirici çıktıları bu yapıya göre dizilebilir (Can'ın arşiv yol haritası ile birleşir).

## UNSUR ŞABLONLARI — dava-türü bağlantısı (M4, Paket D — v0.5.5)
`oa-alan` dava türünü tespit ettiğinde, `oa-alan/references/unsur-sablonlari/`
altındaki asgari sette (tasarrufun-iptali.md, ise-iade.md, itirazin-iptali.md,
kidem-ihbar.md — **unsur | norm | delil-türü | yük** dört sütunlu) örtüşen bir
şablon varsa açılır: her **unsur** doğrudan `vakia_matris.py`nin `iddialar[]`
dizisine bir `id` (U1, U2, …) olarak taşınır, unsur metni iddia metni olur.
Delilsiz kalan bir unsur `--dogrula ... --json <yol>` ile `ispat_bosluklari`na
düşer ve `_oa/DURUM.md`de **🔴 kırmızı** görünür (P0-8 renderer'ın ayrı alanı —
bkz. `pipeline_kayit.py::_vakia_delilsiz_unsur_uyarisi`). Şablondaki norm
atıfları başlangıç ÇIPASIDIR; kullanım anında Mevzuat MCP'den teyit edilir.

## İSPAT ONTOLOJİSİ (v0.5.16 — A-13 / P0-1: «yeşil matris, dinlenmeyen delil»)
Eski küme `tanik` ve `karine`yi tek başına "belgeli destek" sayıyordu; bu bir **kategori hatasıydı** — matris yeşil görünürken dinlenemeyecek bir tanığa ya da yalnız yükü kaydıran bir karineye yaslanan iddia dilekçeye "delilli" giriyordu. Dört ayrım (madde metinleri **Mevzuat MCP teyit 2026-09-06**, HMK 6100):

1. **Vakıa iddiası ≠ hukuki iddia.** `iddialar[].tur ∈ {vakia, hukuki}` (yoksa `vakia` + `[BİLGİ]`). Vakıa iddiası delille ispatlanır; **hukuki iddia** (nitelendirme: "sözleşme eser sözleşmesidir", "fiil haksız fiildir") delille ispatlanmaz → script delil aramaz, **ispat boşluğu üretmez**, satıra `tur: hukuki — bilirkişi delil değildir (HMK m.266 sınırı …)` notu düşer. **Bilirkişi sınırı:** HMK m.266 — çözümü hukuk dışında özel/teknik bilgi gerektiren hâllerde bilirkişiye başvurulur; *hâkimlik mesleğinin gerektirdiği hukuki bilgiyle çözümlenebilecek konularda bilirkişiye başvurulamaz* (Mevzuat MCP teyit 2026-09-06). Bu yüzden `bilirkisi` desteği hukuki iddiada **sayılmaz**; vakıa iddiasında dolu `belge` ile TAM'dır.
2. **Tanık şartlı delildir.** Senetle ispat zorunluluğu (HMK m.200 — parasal sınırı aşan hukuki işlemler senetle ispat olunur; karşı tarafın açık muvafakatiyle tanık dinlenebilir), senede karşı tanıkla ispat yasağı (m.201), delil başlangıcı (m.202) ve senetle ispat zorunluluğunun istisnaları (m.203: yakın akrabalar arası işlemler, teamül, senet alınmasında imkânsızlık, irade bozukluğu/aşırı yararlanma, üçüncü kişinin muvazaa iddiası, senedin kaybı) — hepsi Mevzuat MCP teyit 2026-09-06. **m.200'ün parasal sınırı yıllık güncellenir; buraya sayı yazılmaz, kullanım anında teyit edilir (çıpa).** Olay kaydında `caizlik ∈ {caiz, sinirli, caiz_degil, bilinmiyor}` (yoksa `bilinmiyor` — fail-closed): `caiz` → dolu `belge` ile TAM; `sinirli`/`bilinmiyor` → yalnız **kısmi** destek, iddia `ispat_bosluklari`na düşer ve satırda `tanık caizliği belirsiz — senetle ispat kuralı/delil başlangıcı denetlenmeli (HMK m.200-203)` notu + `tanik_caizlik_belirsiz: true` görünür; `caiz_degil` → destek hiç sayılmaz. **Caizliği script değil, model HMK m.200-203 denetimiyle belirler ve etiketi yazar** — script yalnız etiketi uygular.
3. **Karine ispat etmez, ispat yükünü kaydırır.** HMK m.190/1: ispat yükü, iddia edilen vakıaya bağlanan hukuki sonuçtan lehine hak çıkaran taraftadır; m.190/2: kanuni karineye dayanan taraf yalnız **karinenin temelini oluşturan vakıayı** ispatla yükümlüdür, karşı taraf aksini ispat edebilir (Mevzuat MCP teyit 2026-09-06). `karine` etiketi ayrı sınıftır (`ISPAT_YUK_KAYDIRIR`): belgeli SAYILMAZ, satır `yuk_kaydiran: true` alır, özette `yük kaydıran karine: N`. Yalnız karineyle desteklenen vakıa iddiası boşluktadır — kapatılacak şey karinenin **temel vakıasının** delilidir.
4. **Sınıflar (kapalı beyaz liste, v0.5.16):** `ISPAT_TAM = {belgeli, ikrar, yemin, bilirkisi(yalnız vakıa iddiası)}` → dolu `belge` ile iddiayı **belgeli destekli** yapar · `ISPAT_KISMI = {beyan, tanik(caiz değil/belirsiz)}` → `kismi_destek`, tek başına belgeli yapmaz · `ISPAT_YUK_KAYDIRIR = {karine}` · boşluk sinyali `ispatsiz`. `ISPAT` kümesinin adı, rolü ve 8 üyesi değişmedi (iskelet basımı + `GEÇERSİZ ispat_durumu` denetimi).

**Görünür etki (istenen):** bugüne kadar yeşil olan bazı matrisler kırmızıya döner — yalnız tanık/karine dayanaklı vakıa iddiaları `ispat_bosluklari`na düşer ve `_oa/DURUM.md`de 🔴 görünür. Eski girdi (tur/caizlik alanı yok) çökmeden çalışır; varsayımlar `--- BİLGİ (varsayılanlar) ---` bloğunda açıkça yazılır.

**JSON şeması (v0.5.16):** matris satırı `{iddia_id, metin, tur, destekler, belgeli, kismi_destek, yuk_kaydiran, tanik_caizlik_belirsiz}`; `ozet` `hukuki_iddia` ve `yuk_kaydiran_karine` ile genişledi; üst-düzey anahtar kümesi ve exit sözleşmesi (`dogrula` içinde `sys.exit` yok — sağlık sinyali çıktı/JSON'dan okunur) **değişmedi**. `saglikli`: hukuki iddia boşluk değildir; tanık-tek-delil vakıa iddiası boşluktur; kapalı küme dışı `tur` değeri `vakia` sayılır ama BİÇİMSİZ KAYIT bloğuna düşer (`saglikli=false`).

**v0.5.18 — kaynak beyanı, atomik yazım, olay kimliği (zincir onarımı; Fable tutarlılık raporu 2026-10-07 B-1/B-4/B-3):** `--json` çıktısının üst düzeyine iki alan eklendi — `kaynaklar: [{"rol": "girdi"|"kunye", "yol": <_oa'ya göre POSIX göreli yol>, "sha8": <sha256[:8]>}]` ((rol, yol) sıralı) ve `kaynaklar_notu` (not yoksa `null`). Beyan, denetimin HANGİ girdi baytlarından üretildiğini söyler: ingest yeniden koşup `00-kunye.json` ya da matris girdisi değişince `oa-kontrol/tazelik_denetim` bu sha8 farkından "bayat halka"yı DURUM.md'de ve teslim makbuzunda görünür kılar (zincirleme tepki; teslimi DURDURMAZ — karar avukatın). Girdi bir `_oa` ağacında değilse (masaüstündeki taslak) `kaynaklar: []` + `kaynaklar_notu: "_oa dışı girdi — tazelik denetimi dışı"` — "denetim dışı" demektir, "temiz" DEĞİL. `girdi` alanı geriye uyum için komut satırındaki yolun yankısı olarak kalır. JSON aynı dizinde geçici dosya + `os.replace` ile ATOMİK yazılır: yarım dosya hiçbir anda görünmez, kesintide eski denetim korunur. `olaylar[].id` (opsiyonel, benzersiz dize) şema hatası değildir; `oa-kiyas` küçük önermesindeki `vakia_id` ve `capraz_denetim` kimlik eşlemesi buna bağlanır; mükerrer kimlik `[BİLGİ]` satırıyla görünür (saglikli'ye girmez). Üst-düzey anahtar kümesi bu iki alanla BİLİNÇLİ genişletildi (K1 ileri koruması kilidi yeni kümeyle sürer). **İkinci not biçimi (kısmi başarısızlık):** bir kaynak okunamazsa `kaynaklar_notu` = `"<rol> kaynak beyanına alınamadı (<İstisna>)"` ve `kaynaklar` boş OLMAYABİLİR (örn. yalnız `kunye`; gerçekçi tek yol illiyet çökme kaydı) — tüketici `kaynaklar_notu` doluysa notu AYNEN basar, etiketlemez ("denetim dışı" demez). **Windows kilidi:** hedef başka süreçte açıkken `os.replace` `PermissionError` verirse 3 kısa yeniden deneme (toplam <300 ms), sonra istisna aynen fırlar — eski dosya durur, geçici silinir.

Kategori listesi **kapalı beyaz listedir** (v0.5.14): listede olmayan bir etiket (ör. `"video"`) yazılırsa olay iddiayı belgeli SAYMAZ ve `GEÇERSİZ ispat_durumu` bloğunda görünür. Önceden hesap negatif listeye dayanıyordu (`!= "ispatsiz"`) ve geçersiz etiketli dolu bir belge iddiayı sessizce "belgeli" yapıyordu.

`beyan` **daima ifade/sorgu tutanağı `belge`si ile yazılır** — belgesiz `beyan` olayı, `oa-pipeline/scripts/capraz_denetim.py`'nin `BELGESIZ_MESRU` kümesinde (`karine · ikrar · yemin`) yer almadığı için `OLGU_EVRAKSIZ` kopukluğu sayılır ve o script exit 1 verir. Bu küme v0.5.14'te **bilinçli olarak değiştirilmemiştir** (kapı bir kütük/olgu disiplini kapısıdır; beyanın belgesiz kalması meşru değildir).

## ÖZNE EŞLEŞTİRME — yazım varyantı taraması (v0.5.8.4, advisory; v0.5.18 kural seti)
Matris girdisine tarafları `taraflar` listesine (düz ad ya da `{"ad": ..., "tur":
"gercek_kisi|tuzel_kisi|kamu"}`), her olayın failini opsiyonel `ozne` alanına yaz —
`vakia_matris.py --dogrula` bu adları `scripts/ozne_eslestirici.py` kural setinden
geçirir ve çıktıya `ozne_eslestirme` bölümünü (karar, skor, kural, gerekçe) ekler.
**v0.5.18 (kullanıcı kararı 2026-10-05 — yanlış birleştirme fazladan sorudan daha
kötüdür; eski tüm-dize Jaro-Winkler iki ayrı kişiyi BAGLA'yabiliyordu):**
**BAGLA** (aynı öznenin yazım varyantı sayılır) yalnız YAZIM eşdeğerliğinde verilir:
harfler aynı, fark yalnız büyük-küçük harf, ASCII yazımı ("ISMAIL GUNES" = "İsmail
Güneş"), boşluk ("Ayşegül" = "Ayşe Gül"), kurum eki kısaltması ("Ltd. Şti." =
"Limited Şirketi") ya da soyadı belli sıra ("YILMAZ Mehmet" / "Yılmaz, Mehmet" =
"Mehmet Yılmaz"). Sayısal yakınlık ve OCR jokeri tek başına BAGLA ettirmez (kardeş
adları "Serkan/Serhan" yüksek skor alır; "Ha.an" Hasan da olabilir Hakan da).
**AVUKATA-SOR:** iki yazım da Türkçe harfli ve harfleri farklıysa ("Gülşen/Gülsen"),
birleşik biçim yalnız harf katlamasıyla aynıysa ("Can Kaya/Çankaya"), soyadı belli
olmayan sıra farkında ("Şahin Yıldız/Yıldız Şahin"), ad parçalarının en zayıf
eşleşmesi ≥0,80 ise (Kaya/Kara, Demir/Demirci), parça sayısı farklıysa (ikinci ad,
çift soyad "Kaya-Demir", şirket eki), baş harf ("M. Yılmaz", "M.Yılmaz"), OCR jokeri
("Y.lmaz") ya da OCR harf karışıklığı (rn↔m, l↔i) varsa, aynı unvanda şirket türü
farklıysa ("A.Ş." / "Ltd. Şti."). `tur` iki tarafta da yazılı ve farklıysa **BAGLA
asla** (alan yoksa davranış değişmez); türsüz bir yazım farklı türden kayıtlara
bağlanıyorsa (kişi mi şirket mi?) onun bağları da SOR olur — koruma dolaylı yoldan
delinemez; tanınmayan `tur` değeri ("davacı" gibi usul rolü) görünür uyarıyla yok
sayılır. Skor bilgi amaçlıdır; karar kuraldan çıkar. Bilinen bedel: OCR bozulması
("Y.lmaz", "Yılrnaz") ve "Ahmed/Ahmet" gibi yazım farkları soru olarak gelir.
Davranış değişikliği: aynı soyadlı farklı ön adlar ("Osman Balcı / Orhan Balcı")
eskiden SOR idi, artık ayrı özne (sessiz) — yazım varyantı değildir. Amaç kayıpsızlıktır: "öznenin tüm
beyanları" sorgusu yazım varyantı yüzünden kayıt kaçırmasın. **AVUKATA-SOR
görüldüğünde model KENDİ KARAR VERMEZ — iki yazımın aynı kişi olup olmadığını
avukata sorar ve cevabı gelene dek kayıtları birleştirmez.** Tarama `saglikli`
hesabına girmez (advisory); varyant yoksa sessizdir.

## DELİL TEDARİK PLANI ve TANIK SORU PLANI (v0.5.18 adayı; dış skill kütüphanesi 16-4/16-3 fikri, OA yöntemiyle)
Matris ispat boşluğunu BULUR; bu iki kapı boşluğun nasıl kapatılacağını ve tanığın
nasıl dinletileceğini disipline eder. İkisi de `vakia_matris.py --dogrula …
--json _oa/cikti/04-vakia-denetim.json` çıktısını okur, dosya yazmaz (JSON stdout'a),
hukuki karar vermez; madde metinleri resmî metinden (mevzuat.gov.tr) `mevzuat_getir` ile okundu
(teyit 2026-10-05).
- **Delil tedarik planı — `python scripts/delil_plani.py --matris
  _oa/cikti/04-vakia-denetim.json --iskelet`** her ispat boşluğu için doldurulacak
  satır iskeletini basar; doldurulan plan `--plan _oa/cikti/04-delil-plani.json`
  ile denetlenir. Kural: **ispat boşluğu bir tedarik satırına bağlanmadan
  kapanmaz.** Satır kaynak · yöntem · kim (`MUVEKKIL|AVUKAT|MAHKEME|KURUM|KARSI_TARAF`)
  · aciliyet (`KAYBOLUYOR|SURELI|NORMAL`) · son gün (tarih ya da `BELIRLENEMEDI` →
  `oa-sure`) · dayanak (madde ya da `TEYIDE MUHTAC`) · durum taşır; "sair deliller",
  "bilahare bildirilecek", "ilgili yerlerden" boş hücre sayılır. İspat yükü karşı
  taraftaysa tedarik planlanmaz (HMK m.190/1 — gereksiz delil karşı tarafa veri
  verir). Kaybolabilir delil (kamera, log…) aynı gün ele alınır: hemen tespit
  edilmezse kaybolacak ya da ileri sürülmesi önemli ölçüde zorlaşacaksa delil
  tespitinde hukuki yarar var sayılır (HMK m.400/2). Avans kesin süreye bağlıdır;
  yatırılmazsa delilden vazgeçilmiş sayılır (HMK m.324). Süresinden sonra delil
  ancak izinle gösterilir (HMK m.145). Çıkış: 0 TAM · 1 EKSİK · 2 girdi hatası.
- **Tanık soru planı — `python scripts/tanik_plani.py --matris
  _oa/cikti/04-vakia-denetim.json --plan _oa/cikti/04-tanik-soru-plani.json`.**
  Kural: **VAKIASIZ SORU YOKTUR** — her soru matristeki bir iddia kimliğine bağlanır
  (`ispat_yonu`: `ispat|curutme|guvenilirlik`); **TANIĞIN CEVABI YAZILMAZ** — cevap
  ya da ifade taslağı alanı veya "şöyle söyleyin" türü yönlendirme planı GEÇERSİZ
  kılar (TCK m.272 yalan tanıklık; m.277 görülmekte olan davada tanığı hukuka
  aykırı etkilemeye teşebbüs). HMK'da listede gösterilmeyen kimse tanık olarak
  dinlenemez ve ikinci liste verilemez (m.240/2; hazır bulundurma, m.243/1, avukat
  takdiridir); vekil tanığa doğrudan soru yöneltebilir (HMK m.152; ceza
  yargılamasında CMK m.201); karşı tanıkta güvenilirlik ekseni HMK m.255; istinabede
  tanığın hangi hususlardan dinleneceğini hâkim belirler (m.259/4); tanık dinlenirken
  yazılı not kullanamaz (m.261/2). Hukuki iddiaya ya da tanık caizliği belirsiz
  vakıaya yöneltilen soru uyarı alır (İSPAT ONTOLOJİSİ). Çıkış: 0 GEÇERLİ ·
  1 GEÇERSİZ · 2 girdi hatası.
- **İki plan da DAHİLİDİR** (antitez cephaneliği gibi): markdown sürümü
  `⚠ DAHİLİ — DOSYAYA EKLENMEZ / UYAP'A YÜKLENMEZ` filigranıyla başlar; soru planı
  tanığa verilmez, tanıkla cevap provası yapılmaz.

## SAHA DERSLERİ — akıbet, tanığın sükûtu, karşı örnek, iç çelişki (v0.5.18 ceza saha testi)
Ceza saha testinde dilekçe olgu uydurmadı ama seçici anlattı. Çırak'ın bu parçaya düşen dört dersi:
1. **Akıbet olgunun parçasıdır (ders 1; m.4).** Lehe gösterilen her karar ve evrakın akıbeti aranır. Aynı dosya numarasıyla daha geç tarihli bir evrak varsa (kaldırma, bozma, düzeltme, ek karar, itiraz kararı), olgu kronolojiye akıbetiyle girer: kesinleşti, kaldırıldı ya da derdest. Sahada lehe gösterilen bir kararın üst mahkemece kaldırıldığı yazılmamıştı. Mekanik bayrak v0.5.19 adayıdır; o gelene kadar tarama elle yapılır ve kronolojide görünür kalır.
2. **Tanık iki sütunla çıkarılır (ders 2).** Her tanık beyanı "ne dedi / ne demedi" diye iki sütunla yazılır. İddia matrisinde tanıkla sabit kısım ile yalnız müvekkil beyanına dayanan kısım ayrı satırdır. Tanığın söylemediği şey tanığa söyletilmez (`oa-dilekce`).
3. **Mutlak ifadeye karşı örnek aranır (ders 3).** "Hiç / tek / hiçbiri / asla" diye kurulan her iddia için evrakta karşı örnek aranır. Fotoğraf, ekran görüntüsü ve taranmış tutanak gibi görsel evrak da buna dahildir. Karşı örnek varsa iddia daraltılır; yoksa "karşı örnek bulunmadı (taranan: …)" diye kayda geçer.
4. **Aynı kaynağın iç çelişkisi iki yönlü not edilir (ders 8).** Örneğin gerekçeli kararda "örnekler alındı", aynı dosyadaki bir dilekçede "hiç alınmadı" yazıyorsa çelişki kronolojide iki satırla görünür: hangi taraf hangi cümleyi kullanabilir. Dilekçe çelişkiyi karşılar (`oa-antitez`).

## Kronoloji çizelgesi ve ilişki cetveli — dış çıktı eki (2026-11-24)
Vakıa matrisi doğrulandıktan sonra, uzun olay örgüsü mahkemeye bir çizelgeyle sunulabilir:
`python scripts/kronoloji_cizelge.py --vakia <vakia.json> [--graf <graf.json>] [--cikti <ek.md>] [--svg <ek.svg>]`. Motor yeni olgu yazmaz; matristeki olayları tarih sırasına dizer ve iki süzgeçten geçirir. **Delil bağı (m.4):** çizelgeye yalnız tek başına ispat eden araçla (vakıa matrisinin ISPAT_TAM kümesi: belgeli, ikrar, yemin, bilirkişi) ya da CAİZ tanıkla desteklenen ve dayanağı yazılı olay girer; yalnız beyana, caizliği belirsiz tanığa ya da karineye dayanan, etiketi tanınmayan ya da dayanağı boş olan olay girmez, iç raporda adıyla sayılır ve çıkış 1 olur. Olgu ya da dayanak alanında iç not izi taşıyan olay da girmez. **Müvekkil lehi (m.6/a):** varsayılan çizelgeye yalnız vakıa dosyasında TANIMLI bir iddiamızı destekleyen olay girer; desteklemeyen olay ancak avukat kararıyla (`--tum-olaylar`) eklenir. **İlişki cetveli varsayılan olarak İÇ ANALİZDİR:** bir kenarın müvekkil lehine mi aleyhine mi olduğunu motor bilemez; cetvel iç rapora yazılır ve dış çıktıya ancak avukat kararıyla (`--iliski-dis-cikti`) alınır. O zaman da dayanağı `delil` düğümü olmayan kenar ve illiyeti kesen savunma (`kesme_flag`) taşıyan kenar alınmaz. Çıktı Markdown tablodur (UDF hattı tabloyu işler); iç rapor ayrı akıştadır ve eke karışmaz. Çizelge dış çıktıdır: ek olarak sunulmadan önce avukat okur. Motor ispatın yeterliliğine hüküm vermez.

## Aktif çıkarım refleksi
Kronolojiyi edilgen dizme. Sıralama sırasında **müvekkil lehine örüntü** ara: bir illiyet zinciri, bir karşı tarafın temerrüt anı, bir hak düşürücü sürenin başlangıcı, lehe bir karine doğuran olgu. Boşluğu yalnız işaretleme — **nasıl kapatılacağını** da öner.

## Kompozisyon
`oa-interview` olguyu toplar → **oa-vakia** sıralar/eşler → `oa-antitez` ispat/delil cephesini bu matrisle test eder → `oa-dilekce` vakıa anlatımını ve delil listesini buradan kurar (her iddia bir delile bağlı). Not (İçtihat Muhakeme Zinciri çapası): bu parçanın kurduğu olgu örüntüsü, `oa-kiyas`'ın MUHAKEME adımında her içtihat için yazdığı DAVAYA-BAĞ alanının (bkz. `oa-kiyas/references/ictihat-muhakeme-sablonu.md`) somut malzemesidir — DAMGA/G1-G3 mekanik kapıları `oa-kontrol`'dedir, bu parça yalnız girdisini besler.

## Öğrenme günlüğü
Yeni bir ispat aracı, tasnif kalıbı veya tekrar eden boşluk tipi öğrenildiğinde script/şablona ekle, aşağıya işle, yeniden paketle.
## Anayasal düstur — usul esasa üstündür
Usulün esasa takaddümü ailenin anayasal düsturudur: usulden düşen dosya esasa hiç giremez; süre, usul hukukunun parçası ve telafisiz tek hatadır. Kronoloji çıkarılırken **tarihli her usul işlemi** (tebliğ, dilekçe, itiraz, başvuru, kararın yüze okunması) ayrı işaretlenir ve süre-denetim adayı olarak `oa-sure`'ye beslenir — **karşı tarafın işlem tarihleri özellikle** (`--islem` denetimi). Tebliğ tarihlerinin BELGELİ olup olmadığı (şerh/mazbata/UYAP) delil matrisinde ayrı sütundur.

## Anayasal bloklar — tek kaynak (anayasa.md)
Bu parça, ailenin ortak anayasal ilkelerine tabidir — **Çaba/token standardı** (model/efor kullanıcının tercihi; muhakemede/doğrulamada/çıktı kalitesinde tasarruf YOK, yalnız mekanik katmanda kayıpsız verimlilik), **Örnekleme ilkesi** (konu sınırlaması yok — kapsam TÜM Türk hukuku), **Doğaçlama meşruiyeti** (yöntem serbest, olgu MCP-teyitli), ayrıca Doğrulama mimarisi, Anonimleştirme ve Layer 0 gizlilik. **Tek ve yetkili kaynak: `ortak-avukat/references/anayasa.md`.** (Bu parça alt-ajan olarak koşarken bu ilkeler `oa-pipeline/scripts/oa_hafiza.py ajan-brif` ile taşınır.)

## Başbakan denetimi (anayasal)
Bu parça, ailenin Başbakanı `oa-pipeline`'ın icra+denetimine tabidir: çağrıldığında disiplini İSTİSNASIZ ve tam işletilir (ama/fakat/token-tasarrufu gerekçesiyle kestirme YASAK). Görev savsaklanmaz; gerçekten yapılamayan bir şey varsa dürüstçe belirtilir ("yaptım" denmez) ve alternatif yöntem üretilir. Önemli olan proses ve çıktı kalitesidir.

## Evrak bütünlük denetimi (manifest — anayasal)
Büyük dosyalarda (UYAP 300-500+ sf) kronolojiden ÖNCE EVRAK MANİFESTOSU çıkarılır: klasördeki her dosya numaralı listelenir (ad, tür, sayfa, metin mi görüntü/TIFF mi, OCR durumu, tek satır içerik). İndirilen evrak adedi ile manifest adedi karşılaştırılır — eşleşmezse eksik adıyla raporlanır, analiz beklemeye alınır. Her olgu/kronoloji kaydı manifest'teki evraka #no ile bağlanır; hiçbir iddiaya bağlanmamış evrak "işlenmedi" işaretiyle görünür kalır. Görüntü/taranmış/TIFF evrak "okudum" diye varsayılamaz: OCR'dan geçirilir veya "okunamadı, manuel gerekli" denir. Amaç: kullanıcının eksik evrakı elle yakalamak zorunda kalmaması.

## Fiziksel aktivasyon — simülasyon yasağı (anayasal)
Bu parça yalnızca ÜÇ kanıttan en az biriyle "çalıştı" sayılır: (1) Skill aracıyla FİİLEN çağrıldı ve bu gövde bağlama yüklendi (kullanıcının `/oa-vakia` komutuyla eşdeğer); (2) scripti gerçekten koştu ve çıktısı görünür; (3) gerektirdiği MCP çağrısı fiilen yapıldı (araç + sorgu + sonuç kaydıyla). Kısa description her zaman bağlamda durur — o VİTRİNDİR, disiplin değildir; gerçek disiplin bu gövdededir. Bu yüzden hiçbir parça bu parçayı description'ından TAKLİT EDEMEZ; bu parça da başka bir parçanın işine ihtiyaç duyduğunda onu Skill aracıyla fiilen çağırır (olmuyorsa SKILL.md'sini Read ile yükler; o da olmuyorsa "FİZİKEN YÜKLENEMEDİ" diye açıkça yazar). Yapılmamış çağrı 'yapılmış', koşmamış script 'koşmuş' gösterilemez — bu, halüsinasyonun ta kendisidir. Devir alırken/verirken kısa DEVİR PAKETİ (ne yapıldı → ne bekleniyor → hangi kanıt) kullanılır ve pipeline defterine (`oa-pipeline/scripts/pipeline_kayit.py`) işlenir. Bu parçanın ürettiği her kalıcı çıktı (JSON/rapor/devir paketi) çalışılan klasörün `_oa/` yerel hafıza kökünde yaşar (yapı: `oa-pipeline` → Çalışma Kökü).

## Değişiklik Günlüğü
Tam günlük `references/degisiklik-gunlugu.md`'dedir (bağlam ekonomisi için ayrıldı — içerik aynen korunur; yeni kayıtlar oraya işlenir). Güncel sürüm: **v3.26**.

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.
