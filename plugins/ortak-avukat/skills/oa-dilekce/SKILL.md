---
name: oa-dilekce
description: >-
  Ortak Avukat sisteminin DİLEKÇE/SÖZLEŞME YAZIM parçası. Türk hukukunda dava,
  cevap, istinaf, temyiz dilekçesi; icra dilekçeleri (takip talebi, ödeme emrine
  ve kambiyo itirazı, şikâyet, haciz/satış, ihalenin feshi, itirazın iptali ve
  kaldırılması, menfi tespit, istihkak, icra ceza); idari dava ve YD talebi; ceza
  istinafı; AYM bireysel başvuru; yemin teklif dilekçesi;
  idari kanal başvuru dilekçesi; sözleşme tahriri (boşanma protokolü, adi ortaklık);
  hukuki mütalaa yazımında DEVREYE GİR. Her tip için zorunlu unsurları ve sık atlanan
  alanları (tebliğ tarihi, ihtirazi kayıt, harç, ihlal eksenleri) playbook olarak
  uygula. Kullanıcı bir dilekçe/sözleşme/mütalaa istediğinde — tip adını anmasa bile —
  tetikle. Bağımsız çalışır; `oa-sure` (süre satırı), `oa-ictihat` (teyitli atıf) ve
  `oa-kontrol` (teslim öncesi denetim) ile takım oynar.
---

# oa-dilekce — Dilekçe ve Sözleşme Playbook'ları

Sök-tak parça. Her tip için **zorunlu unsurlar** (eksikse usulden ret/iade) ve **sık atlanan alanlar** (en çok hata yapılan yer). Madde numaraları başlangıç çıpasıdır; usul kuralı kullanım anında `oa-ictihat` üzerinden teyit edilir. **Bu, zincirin son/çıktı aşamasıdır:** interview → alan → içtihat → antitez halkalarının ürünü burada belgeye dönüşür.

## Yazar sistemi ve lafzı — esas kural
Bu parça `ortak-avukat` ailesinin yazım çıktısıdır ve ailenin tasarımcısı **Av. Bayram Can Çapar**'ın dilekçe sistemine bağlıdır. **Çapar tarafından yazılan/yazılacak dilekçelerde onun kendi sistemine ve lafzına (üslup, dizilim, ifade tarzı, başlıklandırma, terim tercihi) uymak ESAS kuraldır** — jenerik bir şablon dayatılmaz, mevcut üslubu korunur ve sürdürülür. Eldeki bir Çapar dilekçesi örnek/şablon olarak verildiğinde: önce onun yapısal düzeni ve lafzı çıkarılır, sonra yeni dilekçe **o lafza sadık** üretilir. Aşağıdaki ortak omurga ve tip playbook'ları bu lafzın *üzerine oturduğu iskelettir* — onun yerini almaz; çatışma hâlinde Çapar'ın yerleşik üslubu önceliklidir (zorunlu usul unsurları hariç — onlar her hâlde bulunur). Bu kural anonimleştirme anayasasının istisnasıdır: Çapar sistemin tasarımcısıdır ve söz konusu olan müvekkil/dava izi değil, tasarımcının kendi yazım metodudur.

**ŞAPKALI HARF YOK (Çapar lafzı — avukat talimatı, 2026-10-09):** dilekçede şapkalı harf kullanılmaz: **â yerine a, î yerine i** (büyük harfte Â → A, Î → İ) — hâkim → hakim, kâtip → katip, resmî → resmi, manevî → manevi, hukukî → hukuki. **Birebir alıntı muaftır:** karar, mevzuat ya da evraktan yapılan birebir alıntı aynen kalır; alıntıyı değiştirmek tahriftir. û (mahkûm) bu talimatın kapsamında değildir. Mekanik göz: `dilekce_denetim.py` **[Ş]** (uyarı — ASLA bloklamaz; CLI ve hızlı kip) avukatın kendi metninde kalan şapkalı sözcüğü önerilen yazımla gösterir; düzeltmeyi yazar yapar.

**AÇILI TIRNAK YOK (Çapar lafzı — avukat talimatı, 2026-12-08):** « » işaretleri dilekçede hiçbir yerde kullanılmaz. Alıntı **düz çift tırnakla (")** verilir; alıntının içindeki tırnak **tek tırnak (')** olur — kaynakta « » ya da kıvrık tırnak geçse bile. **Alıntı içi muaf değildir** (şapka kuralının tersi): işaret alıntının sözü değil sarmalayıcısıdır, tek tırnağa çevirmek sözü değiştirmez (`alinti_sadakat.py` tırnak türevlerini tek sayar). Alıntıyı kuran `alinti_kur.py` bu biçimde üretir. Mekanik göz: `dilekce_denetim.py` **[Q]** — uyarı değil **BLOK** (çıkış 1; teslim paketi geçmez, `--istisna-onay avukat` bu kapıyı açmaz; CLI ve hızlı kip). İç iz (HTML yorumu, makine kaynakça bloğu) mahkemeye gitmediği için taranmaz.

**BÜRO YAZIM ŞEKLİ (avukat talimatı, 2026-11-24):** lafzın dosya ölçeğindeki kuruluşu — bölümlerin sırası, tez cümlesi biçiminde başlık, emsalin düzyazıda açılışı (künye → birebir alıntı → "Bu karara göre" → "Anılan uyuşmazlıkta" → "Dosyamızda"), eklerin ve teslim klasörünün düzeni — ve her dosyada sorulacak hazır çözüm fikirleri (kısa hamle kartları, çözüm fikirleri cetveli): `references/buro-yazim-sekli.md`. Yazımdan önce okunur; kartlar soru taşır, cevabı o dosyanın evrakı ve teyitli kaynak verir. Tırnak içindeki her alıntı teslimden önce kaynağıyla karşılaştırılır: `python ../oa-kontrol/scripts/alinti_sadakat.py --taslak <taslak> --kok <dava kökü>` (çıkış 1: alıntı kaynakta birebir yok; çıkış 3: denetlenemedi — ikisi de avukata bildirilir, "temiz" sayılmaz). Alıntı metni elle yazılmaz: `python ../oa-kontrol/scripts/alinti_kur.py --cikar --kaynak <döküm> --bas "…" --son "…"` pasajı kaynaktan kurar (toplu yol: taslağa `{{ALINTI kaynak="…" bas="…" son="…"}}` işareti, sonra `--yerlestir`). Uzun olay örgüsünde, her satırı delile bağlı kronoloji çizelgesi ek olarak sunulabilir: `python ../oa-vakia/scripts/kronoloji_cizelge.py --vakia <vakia.json> --cikti <ek.md>`.

## Ortak omurga (her dilekçede)
Doğru merci + hitap → taraflar (ad/unvan, TCKN/VKN, adres, vekil + baro/sicil) → esas no → konu → açıklamalar (vakıa → illiyet → norm/içtihat) → hukuki sebepler → deliller → **netice-i talep** → tarih + imza + sıfat. Talep gerekçeyle birebir örtüşür; her iddia bir delile bağlanır.

## GİRİŞ ve rütbelendirme — kanun yolu mimarisi (kısa çapa)
Kanun yolu dilekçelerinde (istinaf/temyiz/itiraz tipi) GİRİŞ bölümü **olay
özeti değildir**: karşı/aleyhe kararı dayandığı taşıyıcı dayanakların
TAMAMINA indirger (karar kaç ayrı sütuna dayanıyorsa o kadar — sayı sınırı
yok, hiçbir sütun dışarıda bırakılmaz) ve her
dayanak için yıkım silahını önden ilan eder; ancak karşı kararın gerekçesi
**gerçekten muhakeme edilmişse** yazılabilir (muhakeme edilmemiş kararı
"indirgiyormuş gibi" özetlemek halüsinasyondur). Bölüm mimarisinde her
sebep **rütbelendirilir** (asıl neden / destekleyici) ve sıra usul → esas →
ölçülülük/belirlilik → gerekçe eksikliğidir (bkz. aşağıdaki "Anayasal
düstur"); SONUÇ/İSTEM numaralı ve önceliklidir. Tam mimari (B1 künye, B2
GİRİŞ, B3 argüman-yüklü vakıa, B5 5-turlu çökertme protokolü, B6 bölüm
mimarisi/rütbelendirme, B7 yardımcı desenler): `references/kanun-yolu-mimari-playbook.md`.

## Çıplak künye yasağı — yalnız MUHAKEME EDİLMİŞ içtihat girer (kritik, fail-closed)
Dilekçeye giren her içtihat, önce İçtihat Muhakeme Zinciri'nden geçmiş
olmalıdır: `oa-ictihat` künyeyi CEK eder → `oa-kiyas`/`oa-kontrol` MUHAKEME
eder ve `_oa/cikti/NN-ictihat-muhakeme.md` kaydını üretir (alan şeması:
`oa-kiyas/references/ictihat-muhakeme-sablonu.md`). Dilekçeye **yalnız**:
- DAMGA `LEHE` **veya** `ALEYHE-AYIRT` (AYIRT-ETME alanı dolu) olan,
- muhakeme kaydı KUNYE/KAYNAK-IZI/İLGİLİ-KISIM/DAVAYA-BAĞ (R4 — eski adı "İLLİYET") alanları tam olan

kararlar girer. **Çıplak künye** (yalnız daire+esas+karar, muhakeme kaydı
olmadan veya kaydı `NOTR`/damgasız olan) dilekçeye **YASAKTIR** — bu,
"muhakeme edilmemiş" demektir (fail-closed: damga yoksa/`NOTR` ise geçerli
sayılmaz). `ALEYHE` (ayırt edilmemiş) damgalı karar dilekçeye **hiçbir
zaman girmez**; iç analizde (muhakeme kaydı + `oa-antitez` cephaneliği)
işlenmesi **ZORUNLU**dur ama dış çıktıya yazılmaz — dış çıktı daima müvekkil
LEHİNEdir. Esaslı bir sonuç Yargıtay/BAM atfı içermiyorsa muhakeme "zayıf"
sayılır; bu açık uç olarak `oa-kontrol` çıktısında görünür kalır.

**DAVADAN GELEN ATIFLAR DA ZİNCİRE TABİDİR (v0.5.7.5 — kullanıcı kuralı).**
Dilekçede tartışılan bir yargı kararının kaynağı KİM olursa olsun — bizim
araştırmamız, KARŞI TARAFIN dilekçesi, GEREKÇELİ KARAR ya da bilirkişi
raporu — aynı zincir işler: karar `oa-ictihat`'tan fiilen ÇEKİLİR, teyit
edilir, damgalanır ve **erişim linki dilekçede künyenin yanında parantez
içinde verilir** (5-adım/1 + [G4] kapısı; link yalnız teyit anındaki
`**KAYNAK-URL:**` kaydından gelir — davadan gelen atıf için de uydurma
bağlantı yazılamaz, kayıt yoksa parantez açılmaz). İkili kazanç: (a) mahkeme,
tartışılan HER kararın kaynağına tek tıkla ulaşır; (b) karşı tarafın künyesi
körlemesine devralınmaz — çekilen tam metin künyeyle ya da karşı tarafın
alıntısıyla ÖRTÜŞMÜYORSA (yanlış künye, çarpıtılmış pasaj, bağlamından
koparılmış cümle) bu, dilekçede AÇIKÇA ileri sürülür: karşı atfın çürümesi
başlı başına savunma kozudur. Karşı tarafın dayandığı karar salt-ALEYHE
çıkarsa m.6 aynen uygulanır: karar zaten karşı tarafça İLERİ SÜRÜLMÜŞ
olduğundan cephanelik istisnası devrededir — ayırt etme/çürütme dilekçede
yapılır, kaçınılmaz.

## İçtihat kullanımı — 5 adım (İçtihat Muhakeme Zinciri'nin düzyazı izdüşümü)
Uyuşmazlığa uygun içtihat bulunduğunda (her zaman `oa-ictihat` üzerinden teyitli **ve yukarıdaki çıplak künye yasağı uyarınca muhakeme edilmiş**), dilekçede beş adım sırayla yürür (tam mimari — örüntüler + a fortiori/sınırlama tekniği: `references/kanun-yolu-mimari-playbook.md` B4):
1. **Tam künye + KAYNAK BAĞLANTISI:** merci + daire + esas no + karar no + tarih
   eksiksiz yazılır; hemen ardından **parantez içinde kararın resmî kaynak
   bağlantısı** verilir — ör. *Yargıtay 17. HD, 17.01.2013, 2012/2516 E.,
   2013/224 K. (https://…)*. Bağlantı **yalnız** muhakeme kaydındaki
   `**KAYNAK-URL:**` alanından gelir (teyit anında `oa_hafiza.py teyit
   --kaynak-url …` ile kaydedilmiştir). **Kayıtlı URL yoksa parantez HİÇ
   AÇILMAZ** — yazım aşamasında bağlantı üretilmez, tahmin edilmez,
   hatırlanmaz. Uydurma bağlantı çıplak künyeden DAHA KÖTÜDÜR: çıplak künye
   "teyit edilmedi" der, sahte bağlantı "teyit edildi" der. **[G4] mekanik
   kapı (v0.5.7):** bu kural artık `ictihat_muhakeme_denetim.py`'de denetlenir
   — künye yanında kütükte izi olmayan bağlantı TESLİM ENGELİDİR; kayıtlı
   bağlantının dilekçeye işlenmemesi görünür UYARIDIR (kullanıcı kuralı:
   karardan bahsedilince linki de dilekçede olmalı).
2. **İlgili kısmın aynen (birebir blok-)alıntısı:** kararın yalnızca uyuşmazlıkla **ilgili pasajı** (gerekçenin ilgili yeri) **birebir** alıntılanır — tüm karar değil, davayla bağlantılı kısım. Alıntı, MCP'den çekilen **karar metninden** (muhakeme kaydının İLGİLİ-KISIM alanı) gelir; **hafızadan/yeniden kurarak alıntı yapılmaz** (atıf denetimi → `oa-kontrol` A). **OCR kontrolü:** metin OCR/markdown dönüşümünden geldiği için bozuk olabilir; alıntıda kusur sezilirse **çalışmada "OCR şüphesi" diye bildir** ve kanonik kaynakla teyit et (`oa-ictihat`) — OCR hatasını "birebir" diye dilekçeye taşıma.
3. **Damıtma cümlesi:** alıntıdan hemen sonra, kararın koyduğu kuralı **soyutlayan** tek/birkaç cümle yazılır ("Bu karar ... hâllerde ... ortaya koymaktadır") — alıntıyı tekrar etmez, kuralı çıkarır.
4. **Somut tatbik:** damıtılan kural dosyanın olgu desenine **eşlenir** — olgular arasındaki benzerlik açıkça kurulur, mümkünse **a fortiori** ("emsaldeki olguda dahi kabul edilmişken, dosyamızdaki daha güçlü olguda evleviyetle kabul edilmelidir").
5. **Gerekirse sınırlama/ayırt şerhi:** **yalnız kendi lehe dayanağının** zayıf yönü, karşı taraf söylemeden önce dar biçimde sınırlanır (ALEYHE-AYIRT damgasının dilekçe-yüzü). **Sunum disiplini sınırı:** yalnız DUYULMUŞ (karşı tarafın fiilen dayandığı/kararda fiilen değerlendirilmiş) aleyhe içtihat ayırt edilir; duyulmamış aleyhe içtihat preemptive çürütülmez, `oa-antitez` cephaneliğinde dahili kalır (aşağıdaki "Sunum disiplini" ile aynı kök).

Çıplak alıntı (damıtma/tatbik açıklaması olmadan bırakılan alıntı) kabul edilmez; içtihat ancak davaya **uygulanarak** değer üretir.

## GÖRÜNMEZ İSKELET — paragrafın iç mantığı (P1-11 ek kural)
İDDİA→NORM→İÇTİHAT→ÖRTÜŞME→SONUÇ zinciri paragrafın **İÇ MANTIĞI**dır, yüzey
metnine **ETİKET olarak sızmaz** (saha dersi: canlı testte model iskeleti
görünür kalıba çevirdi — paragraf başlarına "İddiamız:", "Norm:", "Somut
örtüşme:" yazdı — akıcılık bozuldu, kullanıcı düzeltme istedi). Paragraflar
**geçiş cümleleriyle** anlam bütünlüğünde örülür; iskelet okurun
**hissettiği ama görmediği** bir mimaridir — tıpkı bir binanın taşıyıcı
kolonlarının sıvanın altında kalması gibi. `dilekce_denetim.py`'nin **[H]
GÖRÜNMEZ İSKELET TARAMASI** kapısı (advisory — ASLA bloklamaz) bu kalıp-
açılışları satır başında arar ve bulursa bir akıcılık uyarısı basar; bu
hukuki içerik denetimi DEĞİLDİR, yalnız biçim sinyalidir.

## ÜSLUP BAĞLAMASI — yazım disiplini kanun yolu playbook'una zorunlu bağlı
Bu parçanın yazım disiplini `references/kanun-yolu-mimari-playbook.md`
(B1-B7, anonim bir temyiz dilekçesinden damıtık) üslubuna **ZORUNLU referansla bağlıdır:**
dilekçe o playbook'un yazım konseptiyle — **tez-omurgalı, akıcı, bütünsel
bağlantılı** — yazılır; yukarıdaki GÖRÜNMEZ İSKELET kuralı bunun ayrılmaz
parçasıdır (etiketli-parça değil, örülü-bütün). Teslim öncesi kontrol
listesine ek madde: **"üslup playbook'a uygun mu?"** — bkz. aşağıdaki
"Teslim öncesi MEKANİK KAPILAR" listesi ve `oa-kontrol/SKILL.md` B listesi
("Teslim öncesi kontrol (pre-filing)").

## KUSUR→SONUÇ→TALEP ASİMETRİSİ (P1-11 ek kural — taraf-bilinçli)
Karşı tarafın kusuru **TESPİT** edilir, doğurduğu **SONUÇ** yazılır, ama
**GİDERİLMESİNE yönelik ara karar talebi KURULMAZ.** (Ör. davalıysak: dava
şartı eksikliği tespit edilir + ret talebi KURULUR; "tamamlanması için süre
verilsin" talebi KURULMAZ — rakibin davasını onarmasına yardım etmek
müvekkil-aleyhi talep inşasıdır.) Bu, Anayasa m.6'nın (müvekkil-aleyhi dış
çıktı yasağı) **taktik yüzüdür** ve **taraf-bilinçlidir** — davacıysak ve
karşı taraf (davalı) kusurluysa aynı asimetri simetrik biçimde işler.
`dilekce_denetim.py`'nin **[I] KUSUR→SONUÇ→TALEP ASİMETRİSİ TARAMASI** kapısı
(advisory — ASLA bloklamaz) karşı-taraf-kusuru bağlamında "süre verilsin/
tamamlan-/gideril-" kalıplarını arar ve bulursa bir uyarı basar.

## AVUKAT REVİZESİNDEN DAMITILAN YEDİ KURAL (saha vakası — v0.5.5.2)
Modelin ürettiği taslak ile avukatın imzaladığı nüsha karşılaştırıldı (147↔147
paragraf, 52.086→51.618 karakter). Avukat metni **kısaltırken iki esaslı vakıa
EKLEDİ** — yani çıkarılanlar hacim, eklenenler isabetti. Damıtılan kurallar:

1. **TESPİT ≠ İTİRAZ — dilekçe usulî işlemdir.** Taslak ihtiyati haczi
   *anlatıyordu*; avukat "**Bu ihtiyati haciz kararına da itiraz ediyoruz**"
   cümlesini ekledi. Aleyhe bir işlemi betimlemek ona itiraz etmek DEĞİLDİR:
   korunmak istenen her hak için AÇIK BEYAN kurulur.
2. **Terditli SAVUNMA kurulur, terditli TALEP kurulmaz.** Avukat bir yandan
   "davayı kabul etmemekle birlikte" kaydını EKLEDİ, öte yandan netice-i
   talepteki "aksi kanaatte sorumluluğun … sınırlı tutulmasına" fıkrasını
   SİLDİ. Sınır nettir: esasa ilişkin savunma ihtiyaten kurulabilir, ama
   mahkemeden **kendi yenilgini varsayan bir ara çözüm İSTENMEZ** — bu, hâkime
   hazır bir orta yol sunmaktır. (Kusur→Sonuç→Talep asimetrisinin kendi-taraf
   yüzü.)
3. **Savunulmayan usulî noktayı savunma.** Avukat, cevabın süresinde olduğunu
   ispatlayan koca bir "SÜRE" bölümünü tümüyle SİLDİ. Kimsenin itiraz etmediği
   bir usulî durumu savunmak, olmayan bir tartışmayı açar.
4. **"Sunacağız" değil, VAKIA kur ve sicile bağla.** Taslak "banka kayıtlarını
   delil listemizde bildirmiş olup süresi içinde sunacaktır" diyordu; avukat
   bunu karşılıklı devrin kendisiyle (aynı günler, ardışık yevmiye numaraları,
   TTSG tarih/sayı) değiştirdi. Vaat savunmayı erteler; **sicile bağlı olgu
   derhâl hüküm doğurur.**
5. **Künye gövdede tekrarlanmaz.** Gövdede OLGU, delil listesinde KÜNYE:
   avukat metne serpilmiş noter yevmiye künyelerini toplayıp gövdeden çıkardı,
   delil listesini "celbi: ilgili noterliklerden" biçiminde sadeleştirdi.
6. **İspat yükü AÇIKÇA tahsis edilir.** "Ticaret siciline işlenen resmi
   belgenin aksine olan **ispat yükü davacıdadır. Bu ispat yükü
   sağlanamamıştır.**" — taslak bunu ima ediyordu; hukukî sonuç ima edilmez,
   kurulur.
7. **Bölüm tek cümlelik net sonuçla kapanır.** "Özetle davalı müvekkilimizin
   tasarrufun iptaline konu olacak hiçbir işlemi yoktur." Uzun tahlilin
   sonucunu okurun çıkarmasına bırakma. (Bu, M8 SONUÇ ANATOMİSİ modülünün
   saha kanıtıdır.)

## SAHA DERSLERİ — ceza saha testi (v0.5.18; Çırak dersleri 2, 4, 5)
1. **Tanıkla sabit olan, müvekkilin beyanından ayrı yazılır (ders 2).** "… tanık beyanıyla sabittir" ile "müvekkilin beyanıdır" cümleleri karışmaz. Tanığın söylemediği şey tanığa söyletilmez. Kaynak: `oa-vakia`nın iki sütunlu tanık çıkarımı.
2. **Elektronik tebligatta iki tarih yazılır (ders 4).** Süre satırı şu iki tarihi birlikte yazar:
   - kararın elektronik adrese ulaştığı tarih;
   - tebliğin yapılmış sayıldığı tarih, yani ulaşmayı izleyen beşinci günün sonu (Teb.K. m.7/a, 4. fıkra; resmî metin `mevzuat_getir` teyidi 2026-10-12).

   Ardından "başvurumuz süresindedir" cümlesi gelir. Sahada künye satırı ulaşma gününü "tebliğ tarihi" diye yazmıştı. Hesap `oa-sure`nin e-tebligat protokolüyle yapılır; güvenli taraf erken son gündür.
3. **İstinafta harç ve gider avansı satırı yazılır (ders 5).** İstinaf dilekçesi verilirken başvuru harçları ve tebliğ giderleri dahil tüm giderler ödenir. Eksiklik sonradan anlaşılırsa mahkeme bir haftalık kesin süre verir. Süresinde tamamlanmazsa başvurunun yapılmamış sayılmasına karar verir (HMK m.344/1; resmî metin teyidi 2026-10-12). Strateji notundaki harç ve gider satırı dilekçeye ve ek listesine taşınır. Ödeme durumu teslim notunda avukata ayrı satırla bildirilir.

## NETİCE-İ TALEP PLAYBOOK'U (v0.5.16 — P0-4/A-22; mekanik göz: `dilekce_denetim.py` [P])
Talep bloğu, dilekçenin HÜKME dönüşen tek parçasıdır: hâkim istenmeyeni
veremez (taleple bağlılık). Gerekçe ne kadar güçlü olursa olsun eksik kalem
hükme girmez. Aşağıdaki diziliş ve kalemler her para/edim talebinde
denetlenir; madde çıpaları **Mevzuat MCP teyit 2026-09-06** damgalıdır
(aksi yazılmadıkça).

1. **Diziliş — asıl önce, fer'i sonra, numaralı.** (1) asıl talep (hükmün
   konusu: tahsil/tespit/iptal/iade …), (2) fer'i talepler bu sırayla: faiz →
   fazlaya ilişkin haklar → yargılama gideri + vekâlet ücreti → tedbir/geçici
   koruma. Her kalem AYRI numaralı satırdır; iki talebi tek cümleye gömmek
   hâkime eksik yazdırır (B6 numaralı SONUÇ/İSTEM kuralıyla aynı kök).
2. **Meşru terdit ↔ kendini yenen terdit.** Terditli dava HMK m.111'de
   meşrudur: davacı, aynı davalıya karşı birden fazla talebini **aslilik-
   ferîlik** ilişkisi kurarak ileri sürebilir; talepler arasında hukuki veya
   ekonomik bağlantı şarttır ve mahkeme asli talebi **esastan reddetmedikçe**
   ferî talebi inceleyemez (m.111/1-2 — Mevzuat MCP teyit 2026-09-06). Meşru
   terdit, **seçimlik/alternatif hukuki nitelendirme**dir: "öncelikle X
   sebebiyle, olmadığı takdirde Y sebebiyle aynı sonuca" (aynı menfaat, iki
   dayanak). **Kendini yenen terdit** ise mahkemeden kendi yenilgini varsayan
   bir ara çözüm istemektir ("aksi kanaatte sorumluluğun … ile sınırlı
   tutulmasına") — yukarıdaki YEDİ KURAL'ın 2. kuralı: **terditli SAVUNMA
   kurulur, terditli TALEP kurulmaz**; davalı tarafta esasa ilişkin savunma
   "kabul anlamına gelmemek kaydıyla" ihtiyaten kurulabilir ama hâkime hazır
   orta yol sunan talep yazılmaz (m.6 taktik yüzü).
3. **Faiz — TÜRÜ ve BAŞLANGICI açıkça yazılır.** Türü ya da başlangıcı
   yazılmayan faiz talebi mahkemeyi yorumla baş başa bırakır (taleple
   bağlılık — istenmeyen tür/başlangıç hükme giremez; bunun içtihattaki
   sonuçları bu turda teyit edilmedi, `oa-ictihat`). Çıpalar (3095 s.K. — Mevzuat MCP teyit
   2026-09-06): **m.1 kanuni faiz** *(Değişik 16/7/2026-7589/10)* — TBK/TTK'ya
   göre faiz ödenmesi gereken hâllerde, sözleşmeyle miktar belirlenmemişse
   TCMB'nin önceki yılın 31 Aralık günü kısa vadeli kredi işlemlerinde
   uyguladığı **reeskont oranının yüzde sekseni** (30 Haziran'da beş puan+
   fark varsa yılın ikinci yarısında 30 Haziran oranının %80'i); **m.2
   temerrüt faizi** — sözleşmeyle aksi kararlaştırılmadıkça m.1 oranı;
   **ticari işlerde** TCMB kısa vadeli **avans** faiz oranı daha yüksekse
   sözleşme olmasa bile o oran istenebilir; sözleşmede temerrüt faizi yoksa ve
   akdi faiz bu oranların üstündeyse temerrüt faizi akdi faizden az olamaz.
   Faiz türü seçimi (kanuni / avans / akdi) avukat kararıdır; [P] kapısı
   yalnız yokluğunu söyler. **Başlangıç:** temerrüt tarihi — TBK m.117
   (Mevzuat MCP teyit 2026-09-06): muaccel borcun borçlusu alacaklının
   **ihtarıyla** temerrüde düşer; ifa günü birlikte belirlenmiş/usulüne uygun
   bildirimle belirlenmişse o günün geçmesiyle; **haksız fiilde fiil tarihi**,
   sebepsiz zenginleşmede zenginleşme tarihi (iyiniyetli zenginleşende
   bildirim şart). Belgeli ihtar/temerrüt yoksa başlangıç dava tarihinden
   istenir (dava dilekçesinin temerrüt hükmü doğurup doğurmadığı içtihat
   meselesidir — bu turda teyit edilmedi; `oa-ictihat`). Kalıp: "… TL'nin
   [temerrüt tarihi gg.aa.yyyy / dava tarihinden] itibaren işleyecek [avans /
   kanuni] faiziyle birlikte davalıdan tahsiline".
4. **Fazlaya ilişkin haklar saklı — kısmi dava kalıbı.** HMK m.109/1: talep
   konusu bölünebilirse bir kısmı dava edilebilir; **m.109/3**: dava açılırken
   kalan kısımdan açıkça feragat edilmedikçe kısmi dava kalan kısımdan feragat
   anlamına gelmez (Mevzuat MCP teyit 2026-09-06) — yine de "fazlaya ilişkin
   haklarımız saklı kalmak kaydıyla şimdilik … TL" kaydı sahada standarttır
   ([P] bunu arar). **m.109/4 (Ek 16/7/2026-7589/20):** alacağın bir kısmının
   dava edildiği hâllerde talep konusu, **aynı davada bir defaya mahsus** olmak
   üzere iddianın genişletilmesi yasağına tabi olmaksızın **tahkikatın sona
   ermesine kadar artırılabilir**; zamanaşımı artırılan kısım bakımından da
   **dava tarihinden** itibaren kesilmiş sayılır. **HMK m.107 belirsiz alacak
   davası MÜLGA (16/7/2026-7589/19)**; 7589 s.K. yürürlük m.26/1-c: bu
   maddeler yayımı tarihinde yürürlükte (RG 31.07.2026 — sayı bu turda teyit edilmedi); **7589
   geçici m.1/10:** mülga m.107, kaldırılma tarihinden **önce açılan davalar**
   bakımından uygulanmaya devam olunur (derdest davalar — Mevzuat MCP teyit
   2026-09-06). Yeni davada "belirsiz alacak" kalıbı KURULMAZ; kısmi dava +
   m.109/4 bir defalık artırım kullanılır (artırım dilekçesi tahkikat
   bitmeden — `oa-sure`).
5. **Yargılama gideri + vekâlet ücreti — ayrı kalem.** HMK m.323/1-ğ: vekille
   takip edilen davalarda kanun gereğince takdir olunacak vekâlet ücreti
   yargılama giderindendir; m.326/1: yargılama giderleri aleyhine hüküm verilen
   taraftan alınır, /2: kısmen haklılıkta haklılık oranına göre paylaştırılır
   (Mevzuat MCP teyit 2026-09-06). Yargılama giderlerine mahkemece RE'SEN
   hükmedilir (m.332/1 — Mevzuat MCP teyit 2026-09-07); istem yokluğu kalemi
   hükümden düşürmez, açık istem sahada standarttır — [P] uyarısı bu
   ayrımı taşır. Kalıp: "yargılama giderleri ile vekâlet
   ücretinin davalıya yükletilmesine". Tarifeye göre ücret tutarı YAZILMAZ
   (AAÜT sayısal verisi bu parçada teyit edilmez — uydurma yasak, m.4).
6. **Tedbir talebi.** HMK m.389/1: mevcut durumdaki değişme nedeniyle hakkın
   elde edilmesinin önemli ölçüde zorlaşacağı/imkânsızlaşacağı veya gecikme
   sebebiyle sakınca/ciddi zarar endişesi hâlinde uyuşmazlık konusu hakkında
   ihtiyati tedbir (Mevzuat MCP teyit 2026-09-06). Tedbir netice-i talepte
   ayrı ve ÖNCELİKLİ satırdır ("öncelikle … üzerine ihtiyati tedbir konulmasına")
   ve gerekçesi açıklamalarda ayrı başlıkla kurulur; teminat/itiraz usulü
   maddeleri bu turda teyit edilmedi (`oa-usul` + Mevzuat MCP).
7. **Mekanik göz — [P] NETİCE-İ TALEP (advisory, ASLA bloklamaz):**
   `dilekce_denetim.py` (CLI + `hizli_denetim`) talep bloğunu (NETİCE-İ TALEP
   / SONUÇ VE İSTEM / NETİCE VE TALEP / TALEP başlığından metnin sonuna) bulur;
   para ifadesi varken faiz türü VE başlangıcı, 'kısmi dava/belirsiz alacak/
   şimdilik' varken 'fazlaya ilişkin', 'yargılama gideri/vekâlet ücreti'
   yokluğunu uyarır; blok yoksa "bulunamadı" der (yalnız CLI — hızlı kip yarım
   taslakta susar). Script hukuki yorum yapmaz; hangi kalemin isabetli olduğu
   avukat kararıdır.

## İÇTİHAT PORTFÖYÜ — gövde vs kütük ayrımı (M6, Paket D — v0.5.5)
Muhakeme edilmiş (LEHE/ALEYHE-AYIRT) kararların SAYISI arttıkça hepsini gövdeye
5 adımla işlemek dilekçeyi ŞİŞİRİR ve en güçlü argümanı gürültüye gömer.
**v0.3.20 FINAL-MAX deseni:** gövdeye yalnız **en güçlü 3-5 karar** girer;
kalan tüm muhakeme edilmiş kararlar `_oa/cikti/03-ictihat-muhakeme.md`
kütüğünde **yedek** olarak durur (dış çıktıya İŞLENMEZ ama kaybolmaz —
gerekirse cevaba-cevap/istinaf aşamasında oradan çekilir). Güç sıralaması
(en güçlüden başlanır, gövdeye bu sırayla 3-5 tanesi girer):
1. **HGK/İBK > Daire kararı** — Hukuk/Ceza Genel Kurulu veya İçtihadı Birleştirme Kararı, tek daire kararından her zaman daha bağlayıcı/ağırlıklıdır.
2. **Yeni > Eski** — aynı ağırlıktaki kararlar arasında güncel tarihli olan (içtihat değişikliği/güncellenme riskine karşı) tercih edilir.
3. **İhtisas dairesi** — uyuşmazlığın gerçek ihtisas dairesinden gelen karar (bkz. `oa-alan` HSK iş bölümü tespiti), dolaylı/genel bir daireden gelene tercih edilir.
Bu sıralama bir hukuki isabet hükmü DEĞİLDİR (avukat muhakemesi son sözdür) —
yalnız "hangi 3-5'i gövdeye, kalanı kütüğe" seçimini disipline eden bir
heuristiktir; `oa-kontrol`'ün G1-G3 kapıları hâlâ HER karara (gövdedeki
VEYA kütükteki) aynen uygulanır.

## Playbook'lar

**Dava dilekçesi** — Zorunlu (HMK m.119): mahkeme; taraflar+TCKN; vekil; konu ve **değer/miktar** (harç/görev/kesinlik); vakıalar (sıra no); deliller (vakıayla eşli); hukuki sebepler; talep; imza. Sık atlanan: dava değeri, delil-vakıa eşlemesi, yetki/görev. (v0.5.18: dava değeri ayrı kalem olarak aranır — `dava` tipinde istişari uyarı, malvarlığı icra davalarında zorunlu unsur; HMK m.119/2 yaptırımı (b, c, ç, ğ, h bentlerinde bir haftalık kesin süre) değer bendini kapsamaz — resmî metin, mevzuat.gov.tr, 2026-10-05.) **DAVA ŞARTI ÖN-KONTROLÜ (yazımdan önce):** uyuşmazlık zorunlu arabuluculuk/başvuru kapsamındaysa (iş; ticari alacak TTK m.5/A; kira, komşuluk, kat mülkiyeti vb. — kapsam mevzuat teyitli) **son tutanak dosyada mı** ve ek olarak sunuluyor mu? Yoksa dilekçe yazılsa bile dava usulden reddedilir; tutanak tarihi ayrıca `oa-sure`'a verilir (tutanağa bağlı dava pencereleri). Harç ve gider avansı kalemi de aynı ön-kontrolde teyit edilir.

**Cevap dilekçesi** — Zorunlu (HMK m.129): savunma; karşı vakıalar; deliller; **ilk itirazlar** (süresinde sürülmezse düşer); talep. Süre kural olarak iki hafta. İstihkak (İİK m.97/a): **mülkiyet karinesi** ekseni (istihkak savunmasının taşıyıcı eksenlerinden). Sık atlanan: ilk itirazların süresinde sürülmesi; inkâr edilmeyen vakıanın ikrar sayılması.

**İstinaf dilekçesi** — Zorunlu (HMK m.342 vd.): ilk derece künyesi; **somut, gerekçeli istinaf sebepleri**; talep. Süre iki hafta (m.345); harç/gider tam (m.344). Sık atlanan: her sebebin ilk derece dosyasındaki **somut dayanağa** bağlanması; katılma/cevap süreleri (m.347-348). (örüntü: işçilik istinafında hukuka aykırı delil m.189/2 + toplu iş sözleşmesinin dosyaya celbedilmemesi — çok gerekçeli istinafta her sebep ayrı sütun.)

**Temyiz dilekçesi** — Zorunlu: BAM künyesi; **hukuka aykırılık** sebepleri; talep. Süre iki hafta (m.361); temyiz edilebilirlik (parasal sınır/kategori) önce kontrol. Maddi vakıa değil, hukuka aykırılık ekseninde yaz.

**AYM bireysel başvuru** — Zorunlu (6216 m.47/3): kimlik-adres; ihlal edilen hak; **dayanılan Anayasa hükümleri**; ihlal gerekçeleri; **başvuru yolları tüketme aşamaları**; tüketme/öğrenme tarihi; zarar; deliller + karar aslı/örneği + harç belgesi; vekilse **vekâletname** (m.47/4). Süre 30 gün (m.47/5 → `oa-sure`). İhlal eksenleri: gerekçeli karar hakkı, silahların eşitliği/sürpriz karar yasağı, mülkiyet, özel hayat/meslek hayatı; her eksen AYM-teyitli kararla. Sık atlanan: tam tüketme; kişisel/güncel/doğrudan etkilenme (m.46); süre başlangıcı (en sık açık uç: tebliğ/öğrenme tarihi).

**Tasarrufun iptali — davalı cevabı (takas/ivaz kalıbı)** — Davalı borçludan
mal/pay devralmış ve karşılığında kendi malvarlığından bir şey vermişse:
karşı-yönlü devri **sicilden** kur (TTSG tarih/sayı/sayfa/ilan no) → aleniyeti
**TTK m.36/3** ile karşı tarafa bağla → iptale tabi tasarrufun **aktifi azaltan**
işlem olduğu ve bunun **dava şartı** sayıldığı ilkesini kur → karşılığın nakit
değil **sicile tescilli, hacze açık** malvarlığı olduğunu vurgula → bölümü tek
cümleyle kapat. Ayrıntı, güvenli künye formülü, TTSG'nin noter-künyesi olarak
okunması ve **kalıbın dürüst sınırı** (birebir emsal bulunamadı; kalıp norm
üzerinde durur): `references/ticaret-sicili-desenleri.md`. **Kritik niteleme:**
TTSG'deki yevmiye, genel kurul kararının TASDİK yevmiyesidir — pay devir
sözleşmesinin yevmiyesi DEĞİLDİR.

**Yemin teklif dilekçesi + metni** — Dayanak HMK m.225 vd.; iade m.228. Vakıa **kesin, tek tek, net** formüle edilir. Yalnızca kesin delil bulunmayan, çekişmeli, yeminle ispatı caiz vakıada; yeminin iadesi ihtimali müvekkile anlatılır. (bono uyuşmazlığı örüntüsü: teklif dilekçesi + yemin metni + m.228 birlikte hazırlanır.)

**İdari kanal başvuru (çocuk teslimi/kişisel ilişki)** — Dayanak 5395 ÇKK + 7343 + Yönetmelik; **Adli Destek ve Mağdur Hizmetleri Müdürlüğü** kanalı (eski İİK m.25 vd. mülga). Asil bizzat ise birinci tekil şahıs; mahkeme kararı onaylı sureti; varsa 6284 kararı; iletişim bilgisi zorunlu. Sık atlanan: asil/vekil diline göre imza bloğu; adres/telefon; teslim süresi/yeri.

**Sözleşme tahriri** — *(NOT: kapsamlı sözleşme işi artık ayrı parça `oa-sozlesme`'dedir — tahrir/inceleme/revize/müzakere, kloz kapsam denetimi scriptiyle; bu playbook basit/hızlı protokoller ve aile-hukuku protokolleri için kalır.)* Boşanma protokolü: velayet + **kişisel ilişki takvimi** (tatil/bayram/yaz), nafaka, mal rejimi/**katılma alacağı**, adres bildirimi, uluslararası seyahat izni. Adi ortaklık/ticari: edim dengesi, fesih/tasfiye, paylı mülkiyet, mahsuplaşma, defter/kasa, yetki. Sık atlanan: ifa yeri/zamanı, temerrüt/cezai şart, ihtirazi kayıt, fesih usulü.

**Hukuki mütalaa** — Yapı: sorun → maddi vakıa → norm (teyitli) → içtihat (teyitli) → **karşı tez + zaaflar** → sonuç/strateji + açık uçlar. Sık atlanan: müvekkil-aleyhi zaafın açıkça raporlanması; sulh/uzlaşma alternatifi; kesin tavsiye dayatması değil karar-malzemesi.

**İcra dilekçe ailesi (v0.5.18 aday)** — Yazımdan önce icra dosyası beş katmanda okunur: takip yolu (senetten değil **takip talebinden ve ödeme/icra emri örneğinden**) → tebliğ → kesinleşme → aşama → süre haritası (`oa-sure`). **Yol ve merci ayrımı müvekkil kaybını önleyen asıl ayrımdır:** ilamsızda ödeme emrine itiraz icra dairesine, tebliğden yedi gün, süresinde itiraz takibi durdurur (İİK m.62/1, m.66/1); kambiyoda itiraz/şikâyet icra mahkemesine, beş gün, itiraz satış dışında takibi DURDURMAZ; mahkeme geçici durdurmaya karar **verebilir** (m.168/1-3, 4, 5; m.169, 169/a-2, 170/2) ama istem **risk kararıdır** — takip durdurulup itiraz reddedilirse borçlu tazminata (m.169/a-6), imza itirazında ayrıca para cezasına (m.170/3) mahkûm edilir. Kısmi itirazda cihet ve miktar, imza reddi ayrıca ve açıkça, borçlunun yurt içi adresi zorunludur (m.62'nin ilgili fıkraları — mülga fıkra notu yüzünden fıkralar konusuyla anılır); kambiyoda borcun kısmen kabulü re'sen vasıf denetimini kapatır (m.170/a-3). Kesin kaldırma (m.68, altı ay, nitelikli belge) ile itirazın iptali (m.67, bir yıl, genel mahkeme) ayrıdır; inkâr ve kötü niyet tazminatına **talep üzerine** hükmedilir (kapı istemi yoksa uyarır, bloklamaz). Kapı süre İFADESİNİ değil süre başlangıcının **TARİHİNİ** olayın yanında arar (imza tarihi tebliğ tarihini örtmez; usulsüz tebliğde öğrenme tarihi — Tebligat K. m.32; "tebliğ edilmemiştir" beyanı tarih unsurunu kaldırır). Haciz ihbarnamesine itirazda üçüncü kişinin dürüst borç beyanı BLOK değil uyarıdır (hakikate aykırı itiraz: m.89/4, m.338/1). Kapı tipleri: `takip-talebi`, `odeme-emrine-itiraz`, `kambiyo-itiraz`, `gecikmis-itiraz`, `itirazin-kaldirilmasi`, `itirazin-iptali`, `menfi-tespit`, `haciz-talebi`, `satis-talebi`, `haciz-ihbarnamesi-itiraz`, `kiymet-takdiri-sikayet`, `ihalenin-feshi`, `icra-sikayet`, `istihkak-davasi`, `icra-ceza-sikayet`, `icra-usul`; taraf sıfatları `alacakli`, `borclu`, `ucuncu-kisi` (menfi tespitte borçlu DAVACI konumunda taranır). Tip cetveli, zorunlu unsurlar, süre bağlantıları ve resmî metin künyeleri: `references/icra-dilekce-ailesi.md` (fikir kaynağı dış skill kütüphanesi 3-1…3-9 — metin/kod alınmadı; her madde resmî metinden — mevzuat.gov.tr — 2026-10-05'te okundu).

**İdari dava, YD talebi, ceza istinafı + Y-06 kapı sıkılaştırması (v0.5.18 aday)** — `idari-dava` (İYUK m.3/2: taraflar + adres + TCKN, konu + sebep + deliller, işlemin yazılı bildirim tarihi, tam yargıda miktar, vergide nevi/yıl/ihbarname; m.3/3 ekler), `yd-talebi` (İYUK m.27/2'nin iki koşulu AYRI AYRI: telafisi güç/imkânsız zarar + açık hukuka aykırılık; m.27/6 teminatsız YD istemi; m.27/10 aynı sebeple ikinci istem yasağı; m.27/7 itiraz yedi gün), `ceza-istinaf` (CMK m.273/1: hükmü veren mahkemeye, gerekçeli hükmün tebliğinden iki hafta). Bileşik unsurlarda her parça ayrı aranır (istinafta HMK m.342/2-ç tebliğ tarihi, temyizde m.364/2-d, AYM'de 6216 m.47/3 hak + Anayasa hükmü ve kimlik + adres). **Dürüst sınır:** eski `dava` tipinde dava değeri (HMK m.119/1-d) ve taraf adres/TCKN'si bloklayıcı değil, [A] altında görünür uyarıdır (mevcut kilit testler) — yeni malvarlığı tiplerinde dava değeri zorunlu unsurdur. Ayrıntı: `references/idari-ceza-tipleri.md`.

## Aktif çıkarım refleksi
Şablonu edilgen doldurma. **En güçlü müvekkil-lehi çerçeveyi sen kur**: olguların desteklediği ama anılmamış bir talebi/savunmayı ekle; argümanları en yüksek etki için sırala; zayıf görüneni lehte konumlandır (gizleyerek değil, yöneterek). Dilekçe bir form değil, lehe inşa edilen bir stratejidir.

## ANTİTEZ PASI — zorunlu girdi (M3, Paket D — v0.5.5)
Yazımdan ÖNCE `oa-antitez`'in çıktısı (`_oa/cikti/*antitez*.json` matrisi — v0.5.18: aday yalnız `cepheler` LİSTESİ taşıyan dosyadır; `arac: "antitez_matris"` damgalı ama `cepheler`siz **denetim çıktısı** (`06-antitez-denetim.json`) matris sayılmaz; girdi matrisi DAMGALANMAZ — damga yalnız `antitez_matris.py --dogrula <matris> --json` denetim çıktısında bulunur, Ruling 16) **zorunlu bir pas girdisidir** — antitez koşulmadan yazılan bir dilekçe, karşı tarafın en güçlü kozları görülmeden kurulmuş demektir (durum farkındalığı eksik). `dilekce_denetim.py`'nin **[G] ANTİTEZ-CEVAP-ÇAPASI** kapısı (advisory — ASLA bloklamaz) matristeki her **DUYULMUŞ** (karşı taraf fiilen ileri sürmüş) + çürütülmüş cephe için dilekçede bir anahtar-kelime çapası arar; bulamazsa görünür bir uyarı basar ("çürütme dış çıktıya işlenmemiş olabilir"). Aleyhe tarama İÇ dosyaya (matris, `duyulmus:false` kayıtlar) **AKTİF** kalır — dış dilekçeye yalnız **DUYULMUŞ** olan girer (aşağıdaki "Sunum disiplini" ile aynı kök).

## İFŞA BÖLÜMÜ — karşı tarafın gizli talimatı (v0.5.18 Faz B — avukat talimatı)
Avukat talimatı (2026-10-07): "karşı tarafın gizli talimatı da ifşa edilsin, oluşacak dilekçeye girsin — siber hukuk güvenliği için." Yazımdan ÖNCE `python ../oa-ingest/scripts/gizli_talimat_ifsa.py --kok <kök> --md _oa/cikti/NN-ifsa-bolumu.md --json _oa/cikti/NN-ifsa.json` koşulur:
- **çıkış 1** (kesin bulgu — karar BULGU): üretilen bölüm dilekçeye **VARSAYILAN** olarak girer (EKLER'den önce, kendi başlığıyla; metin olgusaldır, niyet/suç iddiası taşımaz — değerlendirme Mahkemenindir). `[SUNAN TARAF — avukat teyidi]` yer tutucusu varsa teslimden önce doldurulur.
- **çıkış 0** (kesin bulgu yok): bölüm girmez; bu bir güvenlik beyanı değildir.
- **çıkış 3** (DENETLENEMEDİ): bölüm üretilmez; avukata iç notta görünür uyarı — "temiz" DENMEZ.
Bölümü dilekçeye koymama kararı avukatındır: `gizli_talimat_ifsa.py --kok <kök> --atla --gerekce "<gerekçe>"` (gerekçe zorunlu; kayıt ortak istisna defterine güncel bulgu parmak iziyle yazılır, bulgular değişince bayatlar). **Kararın sahibi kayda dürüstçe yazılır (v0.5.18 G-5 — anayasa m.9):** avukat bu atlamayı açıkça istediyse `--onay avukat` eklenir; eklenmezse kayıt **model beyanı** olarak yazılır ve [İ] uyarısı açık kalır — model kendi analiziyle atlayabilir ama avukat onayı uyduramaz. `dilekce_denetim.py` **[İ] İFŞA** satırı (advisory — ASLA bloklamaz) bölüm yoksa, bayatsa ya da BULGU yokken bölüm varsa (yanlış ifşa riski) görünür uyarı basar; teslim makbuzu `ifsa_durumu` alanını taşır. UYARI/DENETLENEMEZ düzeyindeki şüphe dilekçeye GİRMEZ (Ruling 10 — yanlış suçlama müvekkile zarar verir, anayasa m.6).

## Sunum disiplini — sunulmamış antiteze değinme
Sunulan dilekçede, karşı tarafın **henüz ileri sürmediği** bir savunmaya/iddiaya karşı preemptive çürütme **yazma** — kendi zayıf noktanı işaret etmek ve karşı tarafı silahlandırmaktır. Dilekçeyi dosyada/karar gerekçesinde fiilen **var olana** göre kur (dava dilekçesi kendi tezini; cevap karşı tarafın ileri sürdüğünü; istinaf/temyiz kararın gerekçesini karşılar). Hipotetik antiteze hazırlık `oa-antitez` cephaneliğinde **dahili** durur; karşı taraf ileri sürünce devreye girer. (Not: olguların desteklediği kendi olumlu talebini eklemek bundan farklıdır ve teşvik edilir.)

## Kompozisyon ve çıktı
Süre satırı için `oa-sure`; her atıf `oa-ictihat`'tan teyitli; alan tespiti `oa-alan`.

**Çıktı formatı — UDF VARSAYILAN (kurucu kural):** Kullanıcı/Fable kararı: **aksi açıkça talep edilmedikçe (ör. "md olarak ver", "docx istiyorum") dilekçe çıktısı UDF formatında üretilir.** md taslak her hâlde ARA ÜRÜNdür (UDF ondan türetilir), teslim edilen NİHAİ çıktı UDF'dir.

**ALTIN KURAL — UDF ELLE YAZILMAZ (GÖREV D, B5 + 372 dersi 10-D — bağlayıcı):** UDF, yalnız `udf-cli`'nin üretebildiği/okuyabildiği opak bir UYAP biçimidir; içyapısı hakkında varsayımda bulunulmaz, zip/`content.xml` elle kurulmaz, `.udf` elle düzenlenmez, ve **`md2udf` ASLA kullanılmaz — daima `html2udf`**. Ayrıntılı operasyonel referans: `references/uyap-belge-formatlari.md` (`udf-cli` geliştiricisinin `udf_tiff_pdf_guide` rehberinin ailedeki klonu — güncel sürüm için daima o dosyaya/rehbere bakılır). Saha kanıtı (372 sahası A/B ölçümü, KRİTİK): elle kurulan `content.xml`'li UDF'ler **UYAP editöründe açılmadı** (7 dosya karantina); A/B testi re-zip'i ve kenar yamasını AKLADI — suçlu `content.xml`'in kendisidir. Bu yüzden **`--yerel-motor` EMEKLİDİR: artık HATA verir.** Geçerli tek üretim yolu html2udf hattıdır; bilinçli risk için `--yerel-motor-riskli` vardır (resmî okuyucu doğrulaması zorunlu denenir; OK gelmezse çıktının yanına `<ad>.DOGRULANMADI` işaret dosyası düşer — o dosya silinmeden UDF yüklenmez).

**UDF hattı kesintisi (udf-cli servisi düştüğünde iş sürekliliği — B-6/P2-12):** `references/udf-hatti-kesinti-plani.md` (PDF ile `udf_html2pdf.py`, UYAP editörüne yapıştırma yolu, `teslim_paketi --udf-yok` bilinçli atlama, pin seçenekleri — avukat kararı).

Akış: taslak metin (md) → `python scripts/udf_yaz.py --girdi taslak.md --cikti dilekce.udf` — bu komut md'yi UDF-HTML'e çevirir (`md_udf_html.py`) ve rehberin ZORUNLU kıldığı gerçek yazıcıyı (`npx -y udf-cli@0.5.6 html2udf`, ağ+oturum ister) çağırır; opsiyonel `--pdf dilekce.pdf` ile aynı ara HTML'den A4 PDF de üretir (`udf_html2pdf.py`, ağsız — UDF üretimi başarısız olsa BİLE denenir). **npx/udf-cli bulunamazsa veya oturum gerekiyorsa script FAIL-CLOSED çıkar: hiçbir `.udf` yazılmaz, exit != 0, stderr'de net talimat** (`npx -y udf-cli@0.5.6 login` insan varsa; başsız ortamda `issue_cli_login_code` MCP aracı) — eski elle-zip yoluna SESSİZCE düşülmez. **SÜRÜM SABİTİ (v0.5.18, kullanıcı kararı 2026-10-05):** udf-cli sürümü `scripts/udf_yaz.py` içindeki tek sabitten (`UDF_CLI_SURUM = "0.5.6"`) gelir; bütün çağrılar ve talimatlar bu sürümü kullanır, sabitlenmemiş en son sürüm KULLANILMAZ — yeni bir upstream yayını denetimsiz biçimde teslim zincirine giremez. Hazır .docx/.pdf dönüştürücüsü de aynı biçimde sabittir (`DOCX2UDF_SURUM = "1.0.6"`; npm kaydında lisans ve kaynak depo alanı YOKTUR — denetlenebilirliği düşüktür, yükseltmede ayrıca temkin). Üretim makbuzu (`udf-uretim-makbuz.jsonl`) kullanılan üretici paketi `uretici_paket` alanına yazar. **Yükseltme yöntemi:** sürüm yalnız AVUKAT ONAYIYLA, yeni sürümün yayım notları okunarak ve UDF testleri geçerek değişir; aynı değişiklikte bu dosyadaki ve `references/` altındaki komut örnekleri güncellenir (test, belgelerdeki sürümün sabitle aynı olmasını kilitler) ve değişiklik günlüğüne eski → yeni sürüm ile gerekçe yazılır. Ardından aşağıdaki **UDF GEÇERLİLİK KAPISI**. Yalnız kullanıcı açıkça md/docx istediğinde bu akış atlanır; hazır bir `.docx`/`.pdf` varsa `docx2udf` (login-gated) kullanılabilir (bkz. referans §5).

**LAYER 0 ÇAĞRI YERİNDE (v0.5.18 saha testi — anayasa m.10):** udf-cli ve docx2udf dış araçtır; `udf_yaz.py` içeriği onlara göndermeden ÖNCE gizlilik süzgecini kendisi koşar (teslim (c) ile aynı ölçüt: strict; DENY ya da ASK → gönderilmez; süzgeç yüklenemezse de gönderilmez). Taranan, dışarı FİİLEN giden metindir: üretilen UDF-HTML (B-20 gereği iç kaynakça bloğu oraya girmez). Kapanırsa `.udf` üretilmez (çıkış 6), yerel PDF önizlemesi yine denenir ve yol gösterilir: **UDF yerelde UYAP Doküman Editörü'nde üretilir.** Avukat o sürümün dış araca gitmesini isterse ONAYLI YOL vardır (avukat kararı 2026-12-01; 2026-10-05 tarihli "onay yok" kararının yerine): komut `--dis-gonderim-onayi` ile koşulur (`teslim_paketi.py` ya da `udf_yaz.py`). **Onayı sohbette SORMA** — araç öncesi kanca izin penceresini açar; avukat dosya adını, özetini ve bulgu sınıflarını görerek izin verir ya da reddeder. İzin o sürümün özetine bağlıdır (yeni sürüm = yeni onay), tek kullanımlıktır ve 10 dakika geçerlidir; istisna kaydını, makbuzu ve mührü betik yazar. Bayrak tek başına onay DEĞİLDİR (izin kaydı yoksa betik göndermez). Dış gönderim, makbuz, mühür ve istisna işlevlerini doğrudan çağırmak ya da udf-cli'yi elle koşmak kancada REDDEDİLİR (ilk canlı testte model tam bunu yaptı; dilekçenin üç sürümü onaysız genişletmeyle dışarı gitti). Resmî okuyucu (udf2md) da aynı kurala tabidir: kişisel veri taşıyan UDF doğrulama için dışarı gönderilmez, bacak görünür biçimde "YAPILAMADI" der. Saha dersi: teslim `--udf-yok` ile alındıktan sonra UDF bu betik doğrudan çağrılarak üretilmiş, kimlik numaralı metin süzgeçsiz dışarı gitmişti.

**TESLİM tanımı tekildir (P1-11 — bağlayıcı doktrin):** bir taslak ancak
`oa-kontrol/scripts/teslim_paketi.py` **exit 0 + `_oa/defter/teslim-makbuz.json`**
üretiminden geçtiyse TESLİM EDİLMİŞ sayılır — başka hiçbir işaret (dosya adı,
sözel beyan, "hazır" demek) TESLİM'i belgelemez. **`TESLİM`/`FINAL` adı**
(ör. `08-dilekce-TESLIM.md`) makbuz kapısını tetikleyen hızlı ad-deseni
sinyalidir (`pipeline_kayit.py`'nin ad-bağımsız uyarısı da her hâlükârda
çalışır) — **FINAL adını yalnız gerçekten son sürüme sakla**; ara taslaklara
bu adı erken vermek makbuz kapısını yanlış zamanda tetikler.

**ÇIKTI ŞEMASI — 40-UYAP (v0.5.9):** yeşil makbuz kesildiğinde `teslim_paketi.py` dava kökünde muhatap-nötr dış-çıktı dizini **`40-UYAP/`** kurar — teslim ürününün kopyası (UDF + varsa aynı kök-adlı PDF/DOCX; asıl `_oa/cikti`de kalır, tek-nüsha ilkesi) ve `_damga` alanlı `teslim-makbuz-KOPYA.json` oradadır. **Avukat UYAP'a YÜKLERKEN `40-UYAP/`taki kopyayı kullanır**; `00-TESLIM.md` teslim notuna `40-UYAP/` yolu satırı yazılır. Advisory'dir: kopya hatası teslimi kırmaz, makbuz RED iken üretilmez. Doktrin: `oa-kontrol/references/cikti-semasi.md`.

**Teslim öncesi MEKANİK KAPILAR (R2 — tek ölçüt `teslim_paketi.py` exit 0; aşağıdaki alt kapılar bu tek script'in içinde sabit sırada koşar, elle sayılmaz):**
1. **UDF GEÇERLİLİK KAPISI** (UDF çıktısı üretildiyse zorunlu) — `python scripts/udf_yaz.py --dogrula dilekce.udf` (yazmadan var olan dosyayı denetler) **veya** `python scripts/dilekce_denetim.py <taslak.md> --tip ... --taraf ... --udf dilekce.udf` (aşağıdaki [A]-[D] ile birlikte tek çağrıda [E] olarak çalışır). Denetlenen: zip açılır mı, `content.xml` var mı, XML iyi biçimli mi, **offset taşıyan TÜM elemanlar** (yalnız `<content>` değil — gerçek çıktıda `<tab/>` de offset taşır) CDATA metnini UTF-16 code-unit biriminde **boşluksuz ve örtüşmesiz döşüyor** mu, ve **5. bacak: RESMİ OKUYUCU TANIĞI** — dosya, onu ÜRETEN aracın kendi okuyucusuyla (`npx -y udf-cli@0.5.6 udf2md` — sabitlenmiş sürüm) geri okunabiliyor mu. Beşinci bacağın gerekçesi: ilk dördü dosyayı BİZİM ayrıştırıcımızın varsayımına göre sınar; sahada bizi yakan hata sınıfı ise tam olarak "bizim round-trip'imizi geçen ama UYAP'ın açmadığı dosya"ydı — kendi varsayımıyla kendini doğrulamak kanıt değildir. Ağ/oturum yoksa bu bacak **YAPILAMADI** der (görünür; "doğrulandı" SAYILMAZ) ve bloklamaz — ortam koşuludur, dosyanın kusuru değil. Script yalnız **"geçerli/geçersiz UDF"** der — **"iyi dilekçe" demez** (sahte kesinlik yok); GEÇERSİZ ise exit 1.
2. `python scripts/dilekce_denetim.py <taslak.md> --tip <dava|cevap|istinaf|temyiz|aym_bireysel|yemin|idari-kanal> --taraf <davaci|davali|sanik|katilan|mudahil|musteki>` — tip başına zorunlu unsur + "avukata yakışan tertip-düzen" + OCR-teyit şerhi + **MÜVEKKİL-ALEYHİ İFADE TARAMASI** (anayasal tek katı sınır: davalıda kabul/ikrar, davacıda kendi iddiasını çökerten ifade → exit 1 ile durdurur). **`--tip istinaf|temyiz` iken (M3-2):** [B] TERTİP-DÜZEN kapısı, `kanun-yolu-mimari-playbook.md`'nin B1/B2/B4/B6 mekanik izdüşümünü de denetler — künye blok alan seti (kanun yoluna konu kararın kimliği/sonucu + dayanak norm), TEBLİĞ TARİHİ'nin AYRI SATIRDA olması, GİRİŞ bölümünün varlığı, SONUÇ/İSTEM'in numaralı olması, her içtihat blok-alıntısının ardından açıklama paragrafı bulunması — yalnız VAR/YOK (uyarı, bloklamaz). `--ictihat-muhakeme` ile birlikte `--tip` değeri [F] kapısına da geçer: G1 "emsal içtihat yok" uyarısı yalnız "esaslı" tiplerde (dava/cevap/istinaf/temyiz/aym_bireysel) basılır, `yemin`/`idari-kanal` gibi hafif tiplerde [BİLGİ]'ye düşer (R6).
   **v0.5.18 (aday):** `--tip` icra ailesini (`takip-talebi` … `icra-usul`), `idari-dava`, `yd-talebi` ve `ceza-istinaf`'ı; `--taraf` `alacakli|borclu|ucuncu-kisi`'yi tanır. Aynı çağrı [A] altında tipe özel İSTİŞARİ uyarılar (faizsiz takip, "varsa" TCKN/VKN, imza/kira akdi reddi, inkâr/kötü niyet tazminatı ve tedbir istemi, kambiyoda risk notlu geçici durdurma, üçüncü kişinin dürüst borç beyanı, yanlış merci, istinafta karar tarihi, teminat — exit koduna dokunmaz) ve **[S] SÜRE BAĞLANTISI** bölümü basar: tipin bağlı olduğu madde + `oa-sure` kural kimliği çalışma anında aranır, yoksa "TEYİT BEKLİYOR" yazar; süre HESAPLAMAZ, bloklamaz. Teslim zinciri de bu üç icra sıfatını tanır (oa-kontrol v0.5.18): `teslim_paketi.py --taraf alacakli|borclu|ucuncu-kisi` değeri (a) kapısına AYNEN geçer — alacaklıyı `davaci`, borçluyu `davali` diye geçirmeyin; icraya özgü müvekkil-aleyhi kalıplar yalnız doğru sıfatla taranır. [D] taramasında çekimli olumlu ikrar kalıpları (`(?#kesin)` — "itirazımızdan vazgeçiyoruz", "borcun tamamını kabul ediyoruz") ±70 olumsuzlama penceresinden muaftır; ortaç ve olumsuz çekim bu kalıplara girmez.
3. `python ../oa-kontrol/scripts/kunye_teyit.py <taslak.md>` — her içtihat/mevzuat atfının teyit kütüğünde izi var mı (teyitsiz atıf → exit 1).
4. `oa-kontrol` A (atıf) + B (usul+esas) listeleri — B listesine eklenen **"üslup playbook'a uygun mu?"** maddesi dahil (aşağıya bkz.).

Aynı `dilekce_denetim.py` çağrısı (madde 2) üç ADVISORY kapıyı da (ASLA
bloklamaz, exit koduna dokunmaz) tek raporda basar: **[H] GÖRÜNMEZ İSKELET
TARAMASI** (yukarıdaki "GÖRÜNMEZ İSKELET" kuralı), **[I] KUSUR→SONUÇ→TALEP
ASİMETRİSİ TARAMASI** (yukarıdaki "KUSUR→SONUÇ→TALEP ASİMETRİSİ" kuralı) ve
**[P] NETİCE-İ TALEP** (yukarıdaki "NETİCE-İ TALEP PLAYBOOK'U" — v0.5.16).
Teslim öncesi son avukat gözünde bu iki uyarı da — **üslup playbook'a uygun
mu?** sorusuyla birlikte — okunur; bloklamadıkları için elle görülmezlerse
sessizce geçilebilirler.

## Öğrenme günlüğü
Yeni bir tip/zorunlu unsur/sık-atlanan alan öğrenildiğinde ilgili playbook'a ekle, aşağıya işle, yeniden paketle.
## Anayasal düstur — usul esasa üstündür
Usulün esasa takaddümü ailenin anayasal düsturudur: usulden düşen dosya esasa hiç giremez; süre, usul hukukunun parçası ve telafisiz tek hatadır. Dilekçede **usul katmanı esastan önce kurulur ve denetlenir**: doğru merci (görev/yetki), süre satırı, harç, zorunlu unsurlar (m.119/129/342...), taraf/temsil — usulden dönen dilekçe esası hiç anlatamaz. Karşı tarafın süre kaçırması tespitliyse (`oa-sure --islem`, belgeli tebliğle) **süre/usul itirazı paragrafı dilekçenin EN BAŞINA** yazılır ve netice-i talep 'ÖNCELİKLE usulden (süre yönünden) reddi' ile açılır; esas savunma 'kabul anlamına gelmemek kaydıyla' onu izler.

## Anayasal bloklar — tek kaynak (anayasa.md)
Bu parça, ailenin ortak anayasal ilkelerine tabidir — **Çaba/token standardı** (model/efor kullanıcının tercihi; muhakemede/doğrulamada/çıktı kalitesinde tasarruf YOK, yalnız mekanik katmanda kayıpsız verimlilik), **Örnekleme ilkesi** (konu sınırlaması yok — kapsam TÜM Türk hukuku), **Doğaçlama meşruiyeti** (yöntem serbest, olgu MCP-teyitli), ayrıca Doğrulama mimarisi, Anonimleştirme ve Layer 0 gizlilik. **Tek ve yetkili kaynak: `ortak-avukat/references/anayasa.md`.** (Bu parça alt-ajan olarak koşarken bu ilkeler `oa-pipeline/scripts/oa_hafiza.py ajan-brif` ile taşınır.)

## Başbakan denetimi (anayasal)
Bu parça, ailenin Başbakanı `oa-pipeline`'ın icra+denetimine tabidir: çağrıldığında disiplini İSTİSNASIZ ve tam işletilir (ama/fakat/token-tasarrufu gerekçesiyle kestirme YASAK). Görev savsaklanmaz; gerçekten yapılamayan bir şey varsa dürüstçe belirtilir ("yaptım" denmez) ve alternatif yöntem üretilir. Önemli olan proses ve çıktı kalitesidir.

## Müvekkil-aleyhi dış çıktı yasağı (anayasal)
Teslim edilen dilekçe/sözleşme DIŞ çıktıdır: müvekkili zayıflatan, gereksiz ikrar içeren, karşı tarafa koz veren ifade ÜRETİLMEZ; metin daima müvekkil lehine kurgulanır. Zaaf varsa iç analizde (avukata) dürüstçe bildirilir ama dış belgeye yazılmaz — saklamak değil, karşı tarafın eline vermemek. (Zorunlu usul unsurları ve mahkemeye karşı dürüstlük hariç tutulamaz.)

## Fiziksel aktivasyon — simülasyon yasağı (anayasal)
Bu parça yalnızca ÜÇ kanıttan en az biriyle "çalıştı" sayılır: (1) Skill aracıyla FİİLEN çağrıldı ve bu gövde bağlama yüklendi (kullanıcının `/oa-dilekce` komutuyla eşdeğer); (2) scripti gerçekten koştu ve çıktısı görünür; (3) gerektirdiği MCP çağrısı fiilen yapıldı (araç + sorgu + sonuç kaydıyla). Kısa description her zaman bağlamda durur — o VİTRİNDİR, disiplin değildir; gerçek disiplin bu gövdededir. Bu yüzden hiçbir parça bu parçayı description'ından TAKLİT EDEMEZ; bu parça da başka bir parçanın işine ihtiyaç duyduğunda onu Skill aracıyla fiilen çağırır (olmuyorsa SKILL.md'sini Read ile yükler; o da olmuyorsa "FİZİKEN YÜKLENEMEDİ" diye açıkça yazar). Yapılmamış çağrı 'yapılmış', koşmamış script 'koşmuş' gösterilemez — bu, halüsinasyonun ta kendisidir. Devir alırken/verirken kısa DEVİR PAKETİ (ne yapıldı → ne bekleniyor → hangi kanıt) kullanılır ve pipeline defterine (`oa-pipeline/scripts/pipeline_kayit.py`) işlenir. Bu parçanın ürettiği her kalıcı çıktı (JSON/rapor/devir paketi) çalışılan klasörün `_oa/` yerel hafıza kökünde yaşar (yapı: `oa-pipeline` → Çalışma Kökü).

## Değişiklik Günlüğü
Tam günlük `references/degisiklik-gunlugu.md`'dedir (bağlam ekonomisi için ayrıldı — içerik aynen korunur; yeni kayıtlar oraya işlenir). Güncel sürüm: **v3.26**.

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.

## v0.5.8.1 — KOMPAKT-KAPANIŞ KURALI (447 provası dersleri; pipeline ŞART DEĞİL)

Bu parça bir teslim ürünü (dilekçe/mütalaa — md/html/pdf/udf) ürettiği AN,
pipeline hattı kurulu olmasa bile şu beşli ZORUNLUDUR:

1. **Link:** her künyenin YANINA kütükteki `KAYNAK-URL` erişim linki yazılır —
   linksiz künye EKSİK atıftır ([G4]; kural v0.5.7.5'ten beri yürürlükte).
2. **m.6 CEPHANELİK:** karşı tarafın MUHTEMEL savunmalarının analizi ve
   cevapları DİLEKÇEYE YAZILMAZ — yalnız `_oa/cikti/06-antitez-cephanelik.md`
   iç dosyasına yazılır (farkındalık içindir; dilekçede kurulması savunma
   hattını karşı tarafa HEDİYE etmek ve zayıf noktayı İFŞA etmektir).
   Bilinçli ön-karşılama (praeoccupatio) yalnız avukat onayıyla kalır.
   Mekanik gözü: `dilekce_denetim.py` [K] taraması (advisory).
3. **KAYNAK-BLOĞU:** ürünün İLK satırları `<!-- kaynaklar: yol@sha8 · ... -->`
   `<!-- besledigi: ... -->` `<!-- uretim: <zaman> · <parça> -->` (graft
   deseni; `tazelik_denetim.py` bunu okur — bayatlama görünür olur). Bloğu
   ELLE KURMA: satırı `oa-kontrol/scripts/kaynak_blogu.py --girdiler <yol...>`
   üretir — sha'yı model değil script hesaplar; @sha8'siz blok tazelik
   denetimini fiilen işlevsiz bırakır (saha bulgusu, v0.5.8.4).
4. **MÜHÜR:** üretimden hemen sonra
   `oa-kontrol/scripts/muhur_yaz.py --kok . --urun <yol> --girdi <girdiler>`
   koşulur (ürün başına `.prov.json` doğum belgesi; UYAP öncesi `--dogrula`).
5. **DENETİM:** `oa-dilekce/scripts/dilekce_denetim.py <taslak> --kok .`
   (içinde [F] içtihat-muhakeme + [G4]/[G5] + [K] m.6 taraması birleşiktir)
   koşulmadan hiçbir ürün avukata "hazır" diye sunulamaz.

### Şekil standardı v2 (v0.5.8.3 — kompakt-kapanış beşlisine ek biçim kuralları)

- **Link biçimi:** dilekçedeki her karar/emsal erişim linki PARANTEZ içinde ve
  gövdeden 1 punto küçük (11 pt) yazılır — md'de düz `(https://...)` yazmak
  yeter, `md_udf_html` 11 pt stile kendisi çeker.
- **Satır aralığı 1,5** ve **dört kenar 1,5 cm (42.52 pt)** — Resmî Yazışma
  Yönetmeliği (No. 2646) m.7/m.8'e uyarlanmış üretim standardı; UDF hattı
  bunu otomatik uygular (`udf_yaz` kenar yaması), elle müdahale gerekmez.

### UDF hattı v0.5.8.4 (372 A/B hükmü — yerel motor emekli + makbuz)

- **Yerel motor EMEKLİ:** `--yerel-motor` artık HATA verir (372: elle kurulan
  `content.xml` UYAP'ta açılmıyor — ders 10-D). Bilinçli risk yolu
  `--yerel-motor-riskli`dir: resmî okuyucu (`udf2md`) doğrulaması denenir,
  OK gelmezse çıktının yanına `<ad>.DOGRULANMADI` işaret dosyası bırakılır —
  işaretli dosya UYAP'a YÜKLENMEZ, işareti görsel teyit sonrası avukat siler.
- **Elle-üretim imzası:** `udf_dogrula` artık styles bloğunda
  `name="hvl-default"` STİL TANIMI yoksa dosyayı GEÇERSİZ sayar (açılmayan
  elle üretimlerin ayırt edici imzası; açılan gerçek üretici çıktısında tanım VAR).
- **Üretim makbuzu:** her `.udf` üretimi (`html2udf` veya riskli yol), dava
  klasöründe defter varsa `_oa/defter/udf-uretim-makbuz.jsonl`'e tek satır iz
  düşer (motor, sha256, doğrulama durumu) — makbuz kayıt aracıdır, kapı değildir.
- **Biçim birliği (`md_udf_html`):** tüm link puntoları 11pt'de birleşti
  (markdown-link ve düz parantezli link aynı stil); başlıklar ve tablo hücreleri
  de 1,5 satır aralığı taşır; liste maddeleri hayalet boş paragraf üretmez
  (`<li>` içine blok `<p>` değil, stillenmiş satır-içi metin yazılır).

## v0.5.8.5 — A1 TRİYAJ + 346 sahası desen kapıları

### A1 TRİYAJ — [G6] teslim engeli (kullanıcı direktifi)

> **ÇEKİRDEK (aynen):** "Müvekkil aleyhine HİÇBİR yargı kararı dilekçeye
> giremez. MCP'den çekilen TÜM kararlar İSTİSNASIZ baştan sona (TAM METİN)
> okunur. LEHE ise dilekçeye; ALEYHE ise CEPHANELİĞE (strateji/farkındalık);
> NÖTR kütükte kalır."

Dilekçedeki HER künye için üç şart ([G6], `ictihat_muhakeme_denetim.py` —
TESLİM ENGELİ): (1) kütükte TAM-METİN sınıfı döküm (`teyit --dokum-sinifi
tam-metin` ile yazılır; sınıfsız/eski satır `ilgili-kisim` sayılır ve
BLOKLAR), (2) muhakeme kaydının şablon alanları dolu, (3) `DAMGA=LEHE`.
**NOTR artık BLOK'tur** (eskiden uyarıydı — sözleşme değişimi). ALEYHE-AYIRT
yalnız DAR İSTİSNAYLA geçer: kütükte `DUYULMUS=EVET` (karşı taraf FİİLEN
ileri sürmüş) VE dilekçede ayırt/çürütme bağlamında anılıyor — destek atfı
olarak asla. **Arama sonucu parçasından alıntı YASAKTIR** — alıntı daima
GETİR dökümünün tam metninden gelir. Ters yön: kütükte ALEYHE damgalı karar
cephanelik ürününde (`06-antitez*`; ≤v0.5.15: `07-antitez*`) anılmıyorsa [G6] "FARKINDALIK KAYBI"
uyarısı basar (advisory) — kararı `oa-antitez` cephaneliğine işlet.

### [Y]/[M]/[N]/[T] — dilekce_denetim.py desen kapıları

- **[Y] HAVADA-KALAN ALINTI (BLOK):** önce SINIFLA, sonra uygula — akış-bağlı
  alıntıya (cümle tırnaktan sonra gramerce sürüyor: "… şeklinde", "…
  ifadesiyle") DOKUNMA; kural körlemesine uygulanırsa metin bozulur (346
  dersi). BLOK yalnız iki sınıfa: (b) `...` ile kesilip kapanış kalıbı
  (denilmiştir/şeklindedir/ifade edilmiştir/belirtilmiştir/vurgulanmıştır)
  taşımadan paragraf biten alıntı, (c) paragraf sonunda kapanmayan tırnak.
  Kesik alıntı YA akışa bağlanır YA "denilmiştir" kalıbıyla kapanır;
  akış-içine kalıp EKLENMEZ. Alıntı-dışı serbest `...` yalnız uyarıdır;
  `>` blok-alıntı satırları taranmaz.
- **[M] MADDE NUMARASI SÜREKLİLİĞİ (uyarı — ASLA bloklamaz):** numaralı
  dizilerde atlama ve mükerrerlik görünür kılınır (346: ekleme sırasında 1-5
  ve 28-31 blokları mükerrer doğmuştu). Bölüm başlığından sonra 1'den
  başlamak meşrudur, uyarı üretmez.
- **[N] ÇIPLAK KISALTMA (uyarı — ASLA bloklamaz):** 2+ büyük harfli kısaltma
  ilk geçişte açılır ("Açılım (KISALTMA)"); birebir alıntı içi MUAF (alıntı
  metnine müdahale edilemez), yaygın hukuki kısaltmalar beyaz listesi (HMK,
  TTK, TBK, TMK, CMK, İYUK, AYM, BAM… — örneklemdir) uyarı üretmez.
  **v0.5.16 (H2):** başlık bloğundaki TARAF/ROL etiketleri (SANIK, ŞÜPHELİ,
  HÜKÜMLÜ, MAĞDUR, MÜŞTEKİ, KATILAN, MÜDAHİL, DAVACI, DAVALI, ALACAKLI,
  BORÇLU, VEKİLİ/VEKİL, MÜVEKKİL, TANIK, İDARE, DAVA, KARAR, ESAS, MADDE —
  örneklem) kısaltma DEĞİLDİR, [N] üretmez.
- **[F] HAFİF KİP (v0.5.16 — K3, yalnız `hizli_denetim`/inline zincir):** tam
  [F] kapısı ayrı süreçte ve teslimde yetkili kalır; taslak yazılırken koşan
  hızlı kip, künyeleri `kunye_ortak` ile çıkarıp `_oa/teyit/kunye-teyit.md`
  kütüğündeki SON DAMGA'yı okur: ALEYHE → "m.6 teslim engeli adayı", NÖTR →
  "dilekçeye giremez", kütükte izi yok → "çıplak künye adayı"; LEHE/ALEYHE-
  AYIRT sessiz. Kütük/kardeş modül yoksa GÖRÜNÜR bilgi satırı. [F] satırları
  inline bulgu listesinin EN BAŞINDA gelir (hook ilk 5'i gösterir).
- **[T] MAKBUZSUZ "TESLİME HAZIR" (BLOK):** taslakta ya da `_oa/` belgelerinde
  "TESLİME HAZIR" ibaresi geçiyor ama `_oa/defter/teslim-makbuz.json`
  (exit_kodu=0) yok/geçersizse "makbuzsuz hazır-beyanı" ihlali — R2: tek
  ölçüt `teslim_paketi.py` exit 0 + makbuzdur; sözle/ibareyle "hazır" İLAN
  EDİLEMEZ (üretildi ≠ teslime hazır).
- **`--istisna-gerekce "<metin>" --istisna-onay avukat` (avukat onaylı
  düşürme):** [Y]/[T] BLOK bulgularını görünür UYARIYA düşürür ve gerekçeyi
  `_oa/defter/istisna-kayitlari.jsonl`'a (ortak şema, append-only,
  `tur=yanlis-pozitif-ilani`, `onay=avukat`) yazar — kapı muhakemeyi
  ENGELLEMEZ, kaydını tutarak yol verir; sessiz opt-out yok. **`--istisna-onay
  avukat` YALNIZ avukat ilanı açıkça onayladığında verilir** (anayasa m.9).
  Onaysız ilan (varsayılan `model-beyani`) kayda geçer ama BLOK sürer: kapıyı
  model kendi beyanıyla açamaz (v0.5.18, G-5 kardeşi).

### A4.3 — Bilirkişi raporuna itiraz playbook'u (varsayılan tarama)

Bilirkişi raporuna itiraz yazarken şu dört ekseni VARSAYILAN olarak tara —
kullanıcı istemese bile her rapor-itirazında denetle, tutan ekseni kur:

1. **Taleple bağlılık (HMK m.25/26):** bilirkişi/mahkeme, tarafların talep
   sonucundan fazlasına veya başka bir şeye hükmedecek veri üretmiş mi?
   Rapor, talep edilmeyen bir kalemi hesaplamışsa bu itirazın ilk eksenidir.
2. **İddia/savunmayı genişletme yasağı (HMK m.141):** rapora dayanılarak
   dile getirilen yeni vakıa/kalem, teati aşaması kapandıktan sonra
   genişletme oluşturuyor mu? Karşı tarafın rapora yazdırdığı yeni iddia
   bu yasağa vurulur.
3. **Basiretli tacir ölçüsü (TTK m.18/2):** tacir taraflar arasında rapor,
   müvekkil aleyhine "bilmiyordu/öngöremezdi" varsayımı kurmuşsa basiret
   ölçüsüyle çapraz denetle — ölçü iki yönlü işler, karşı tacirin basireti
   de sorgulanır.
4. **İspat yükü tahsisi:** raporun her aleyhe bulgusu için "bu vakıanın
   ispat yükü kimdeydi, yük sahibi karşıladı mı" sorusu AÇIKÇA kurulur —
   ispat yükünü ters çeviren rapor bulgusu itirazın taşıyıcı eksenidir.

### A4.5 — Soru ≠ talimat (onay kapısı)

Avukatın SORUSU ("şunu da ekleyebilir miyiz?", "X iddiası girer mi?") bir
YAZIM TALİMATI değildir. Soruya cevap ver (hukuki değerlendirme + öneri);
taslağa işlemek için AÇIK ONAY bekle ("ekle", "yaz", "işle" gibi net
talimat). Soru üzerine taslağı sessizce değiştirmek, avukatın karar hakkını
gasp eder — değişiklik ancak onaydan sonra ve onay kapsamıyla sınırlı
yapılır.

### A4.6 — Teknik itirazda adım-adım fiziksel illiyet anlatımı

Teknik/mekanik bir sürece dayanan itirazda (makine arızası, inşaat hatası,
trafik mekaniği, üretim süreci) hukuki sonucu adlandırmadan ÖNCE fiziksel
zinciri ADIM ADIM anlat: her adım tek cümle, her cümle bir önceki adımın
fiziksel sonucu ("kama gevşedi → mil boşluk yaptı → rulman ısındı → …").
Okur (hâkim/bilirkişi) zinciri kendi gözünde kurmadan "illiyet vardır/
yoktur" sonucuna İNANMAZ; soyut niteleme ancak zincir kurulduktan sonra
gelir. Bu, `oa-illiyet` grafının dilekçe-yüzüdür: grafta ne varsa anlatı o
sırayla akar, grafta olmayan adım anlatıya girmez.
