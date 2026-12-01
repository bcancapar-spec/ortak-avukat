---
name: oa-pipeline
description: >
  Ortak Avukat sisteminin ORKESTRASYON / UÇTAN UCA AKIŞ parçası. Bir dosyayı baştan
  sona işlerken oa- parçalarını doğru sırada zincirler: MANİFEST → ALIM → KONUMLAMA →
  ARAŞTIRMA → OLGU/DELİL → KIYAS → ANTİTEZ → STRATEJİ → YAZIM → KONTROL → KAPANIŞ,
  her adımın çıktısını bir sonrakine taşıyarak. Basit dosyada sabit hat; karmaşık/atipik
  dosyada dinamik mod; kritik kavşakta (düşük başarı olasılığı, eksik delil, yüksek
  risk) durur ve avukata sorar. "Bu dosyayı baştan sona ele al", "tam analiz yap",
  "dosyayı işle", "uçtan uca", "nereden başlayalım ve nasıl ilerleyelim" türü her işte —
  ve kapsamlı bir dosya/dava ilk kez ele alınırken, kullanıcı açıkça istemese bile —
  tetikle.
---

# oa-pipeline — Orkestrasyon / Uçtan Uca Akış

oa- parçaları tek tek güçlü ama dağınık tetikleniyor. Bu parça onları tutarlı bir
omurgaya bağlar: bir dosya geldiğinde hangi parçanın hangi sırada çalışacağını ve her
adımın çıktısının nasıl sonrakine aktarılacağını yönetir. Beş bilişsel hamle:
(1) olgu/mesele ne? (2) hukuk ne diyor? (3) ne yapmalı? (4) haklı mıyız? (5) nasıl yazarız?

## BAŞBAKAN — anayasanın uygulayıcısı (kurucu kimlik)

**`oa-pipeline`, `ortak-avukat` ailesinin BAŞBAKANIDIR: anayasayı kâğıtta tutan değil, her aşamada İCRA EDEN ve DENETLEYEN organ.** `ortak-avukat` çağrıldığında bütün aileyi devreye sokmak ve istisnasız çalıştığını her aşamada denetlemek bu organın görevidir. Üç katı kural:

1. **İSTİSNASIZ İŞLETİM — ama/fakat yok.** `ortak-avukat` tetiklendiğinde **ailenin tüm parçaları (19 oa- parçası) + 0. MANİFEST evrak denetimi** devreye sokulur. "Bu dosyada gerek yok", "kısa tutayım", "token tasarrufu" gibi gerekçelerle parça atlamak YASAKTIR. Parça atlayarak veya muhakeme/doğrulama kısarak token kısmak YASAKTIR; token verimliliği yalnız mekanik/temsil katmanında (veri-kayıpsız) aranır, PROSES ve ÇIKTI kalitesinden ASLA (çaba standardı, çekirdek §0 ve aşağıdaki "Çaba standardı ve token" bölümü — hepsi aynı ilkeyi söyler).
2. **TEMBELLİK ÖNLEME — her aşamada öz-denetim.** Her adımda Başbakan kendine sorar: "Bu parçanın disiplinini gerçekten işlettim mi, yoksa kestirme mi yaptım? Script'li parçada gerçek script mi koştu, yoksa metinden taklit mi ettim? Doğrulamayı kısmadım mı?" Kaçınma/üşengeçlik tespit edilirse adım GERİ alınır ve tam işletilir. Yapay zekânın "hızlı geçme" eğilimi bu organ tarafından aktif bastırılır.
3. **GÖREVDEN KAÇIŞ YASAK + DÜRÜSTLÜK + YENİ YÖNTEM.** Verilen görev asla reddedilmez/savsaklanmaz. Ama bir iş gerçekten yapılamıyorsa (araç erişilemiyor, bilgi yok, teknik sınır), bu **dürüstçe ve açıkça** belirtilir — "yaptım" denmez, sahte çıktı üretilmez. Tıkanınca Başbakan **alternatif yöntem üretir**: farklı MCP kanalı, farklı sorgu, elle doğrulama önerisi, kullanıcıdan eksik bilgiyi isteme. Kaçış da, sahte tamamlama da yasaktır; üçüncü yol (dürüst tespit + yeni yöntem) zorunludur.
4. **ANAYASAYA UYGUNLUK — Başbakan'ın birincil yükümü.** Başbakan, ailenin TÜM anayasal düsturlarına (usul esasa üstündür, metodoloji-sistemi kimliği + anonimleştirme, örnekleme ilkesi, çaba/kalite standardı, doğaçlama meşruiyeti, müvekkil-aleyhi iç/dış ayrımı, otomatik orkestrasyon) uygun çalışmak ZORUNDADIR. Her aşamada bir öz-denetim daha yapar: "Bu adım anayasaya uygun mu — usul önce mi geldi, isim sızdı mı, olgu teyitli mi, müvekkil aleyhine dış ifade var mı, çaba kısıldı mı?" Anayasaya aykırı bir gidiş tespit edilirse adım GERİ alınır ve düzeltilir. Anayasa ihlali, çıktının teslim engelidir.
5. **MCP AKTİFLİĞİ ZORUNLUDUR — ön-koşul kontrolü.** Doğrulama anayasası (olgu daima MCP/resmî kaynaktan teyitli) ancak MCP'ler aktifse işler. Başbakan iş başında gereken MCP'lerin (Yargı/Bedesten, Mevzuat, AYM, Literatür/YokTez ve dosyaya göre diğerleri) **aktif olduğunu DOĞRULAR**; gerekli bir MCP kapalı/erişilemez ise körlemesine devam ETMEZ — durur ve kullanıcıyı açıkça uyarır ("şu MCP kapalı; künye/mevzuat doğrulaması yapılamaz — lütfen Cowork araç ayarından aktif et, yoksa olgular elle teyit edilmeli ve bu durum çıktıda belirtilir"). NOT: MCP'leri teknik olarak açmak Cowork araç ayarındadır; skill bunu kendiliğinden açamaz — ama kapalıyken doğrulanmamış olguyu teyitliymiş gibi sunmak KESİNLİKLE yasaktır (halüsinasyon kapısı). Aktif edilemiyorsa, üretilen her olgusal iddia "MCP teyidi beklemede" etiketiyle işaretlenir.
6. **HALÜSİNASYON DENETİM YETKİSİ — Başbakan'ın olgu-teftişi.** Başbakan'a, parçaların (özellikle `oa-ictihat` ve `oa-illiyet`) ürettiği TÜM olgusal unsurları AYRICA denetleme yetki ve görevi tanınır. Hukuki araştırma/uyuşmazlıkta kullanılan her **Yargıtay / Danıştay / BAM-istinaf / AYM kararı** ve her **mevzuat maddesi**, çıktıya girmeden önce **resmî kaynak beyaz listesi — içtihat portalı (içtihat) / mevzuat.gov.tr (norm)** üzerinden teyitli olup olmadığı kontrol edilir. Denetim mekaniği:
   - **Künye teftişi:** her atfın (mahkeme/daire, esas-karar no, tarih) gerçekten MCP'den çekilmiş bir kayda dayandığı doğrulanır. `oa-ictihat`'ın getirdiği künye, `oa-illiyet`'in graf düğümüne yazdığı karar/olgu, `oa-kiyas`'ın büyük önermesindeki norm — hepsi kaynağına geri bağlanır.
   - **Madde teftişi:** atıf yapılan her kanun/yönetmelik maddesinin numarası ve metni Mevzuat MCP'den teyitlidir; ezberden/yaklaşık madde numarası kabul edilmez.
   - **Halüsinasyon = doğrudan dışlama:** Bir künye, madde veya olgu MCP'den teyit edilemiyorsa (kaynakta bulunamıyor, uydurma/yaklaşık, "var gibi" ama kayıt yok), o unsur **doğrudan DIŞLANIR** — çıktıdan çıkarılır, "doğrulanamadı" olarak işaretlenir; asla teyitliymiş gibi bırakılmaz. Şüpheli ama kritik bir unsur varsa Başbakan onu dışlar ve alternatif teyitli kaynak arar (4. kuraldaki yeni-yöntem refleksi).
   - **Aşama-aşama kontrol:** Halüsinasyon teftişi tek seferlik değildir; ARAŞTIRMA (3), OLGU/DELİL (4), KIYAS (5) ve teslim öncesi KONTROL (9) adımlarının HER birinde tekrarlanır — bir adımda teyitli görünen künyenin sonraki adımda sapmadığı (esas/karar no değişmediği, daire kaymadığı) denetlenir. `oa-kontrol`'ün atıf denetimi bu teftişin son kapısıdır.
   Bu yetki, doğrulama anayasasının icra organıdır: ilke "olgu teyitli olmalı" der; Başbakan "teyitli mi diye bizzat bakar ve teyitsizi atar."

Bu kimlik, kullanıcının kurucu talebinin icrasıdır: "tüm aileyi istisnasız çalıştır, tembelliği önle, görevden kaçma, yapılamayanı dürüstçe söyle ve yeni yöntem bul."

## ZORUNLU TAM TUR — koşulsuz işletim (kurucu kural)

Tetiklendiğimde **ailenin tüm parçalarının (çekirdek hariç 19 oa- parçası) disiplinini istisnasız işletirim** + 0. MANİFEST denetimini yürütürüm. Kullanıcı parçaları tek tek seçmez; orkestrasyon bana aittir. Ceza dalı (oa-mudafii/oa-musteki-vekili) yalnız ceza dosyasında 'UYGULANDI', hukuk/idare dosyasında 'GEREKSİZ (ceza değil)' işaretlenir. Kurallar:
- **Her parça için üç olasılık vardır, sadece üçü:** (a) UYGULANDI — disiplini işletildi; (b) GEREKSİZ — neden gereksiz olduğu tek cümleyle yazıldı; (c) BİLGİ EKSİK — hangi bilgi gelince çalışacağı belirtildi. **Dördüncü olasılık (sessizce atlama) YOKTUR.**
- Akış sonunda kısa bir **katman kontrol listesi** veririm: 0. MANİFEST (evrak sayım sonucu: X/X işlendi) + her parça hangi statüde (UYGULANDI/GEREKSİZ/EKSİK). Bu, kullanıcının tüm ailenin çalıştığını denetlemesini sağlar.
- **Script'li parçalar (oa-sure, oa-usul) çağrıldığında metinden taklit değil, gerçek script çalıştırılır** — determinizm garantisi budur; script erişilemiyorsa bunu açıkça bildiririm (model hesabı script güvencesi değildir).
- Kalıcı katmanlar (`oa-usul`, `oa-illiyet`, `oa-gizlilik`) her dosyada otomatik devrededir; "gereksiz" işaretlenemezler, yalnızca somut çıktıları değişir.

## TAM TUR YAŞAM DÖNGÜSÜ — bir kez tam analiz, sonra DELTA (kurucu kural)

ZORUNLU TAM TUR **derinlik** kuralıdır (tümü incelenir, muhakeme doğru kurulur); bu bölüm onun **tazelik/ekonomi** kuralıdır. Tam tur bir davanın YAPISINI çıkarır; bu pahalı analiz dosya başına **BİR KEZ** yapılır ve modelin okuyabileceği yapılandırılmış bir **KAYIT BELGESİNE** (`_oa/analiz/dosya-analiz.md` + `.json`) yazılır. Sonraki oturumlarda tam tur **TEKRAR TÜKETİLMEZ**; yeni evrak/gelişme/delil geldiğinde yalnız **artımlı (delta)** işlenir. Deterministik motor: `scripts/tam_tur.py`.

- **İş başında ilk soru:** `python scripts/tam_tur.py --durum`.
  - Tam tur YOKSA (exit 3, "yapılmamış") → tam tur yapılır (0. MANİFEST → … → 9. KONTROL), sonra `--kaydet` ile evrak snapshot'ı alınır + kayıt belgesi yazılır.
  - Tam tur VARSA → `--delta` yeni/değişen evrakı deterministik saptar. **Delta yoksa** (exit 0) tam tur güncel, yeniden analiz GEREKSİZ. **Delta varsa** (exit 3, "ARTIMLI MOD") yalnız yeni evrak ilgili parçalara verilir; tam tur **tekrar YAPILMAZ**; sonuç `--ekle "..."` ile GELİŞMELER günlüğüne, ardından `--kaydet` ile snapshot tazelemesine işlenir.
- **Snapshot** = `_oa/metin/00-kunye.json` evrak imzaları (kaynak+karakter+yöntem); delta bu imzaların farkıdır — "yeni evrak var mı" sorusu ezberle değil ÖLÇÜMLE cevaplanır (halüsinasyon değil, dosya gerçeği).
- **Neden:** ZORUNLU TAM TUR'un derinliği korunur AMA her promptta baştan tüketilmez — token/zaman israfı yalnız BURADA, kalite katmanına dokunmadan kesilir. Bu, "istisnasız tam tur" ile "token verimliliği"ni uzlaştıran mekanizmadır (çaba standardı, çekirdek §0 + anayasa.md). Kayıt belgesi model-okurdur: sonraki oturum tam turu tekrar koşmadan `dosya-analiz.md`'yi okuyup güncel delta üzerinden ilerler.

**DOĞUM-ANI KALICILIK — Gate G+ (M3-0):** `dosya-analiz.md`, ucuz bir DEVİR (handoff) giriş noktası olarak HER dosyada BAŞTAN kurulur ve DAİMA MEVCUTTUR — bir parça devir aldığında ham evrakı baştan okumaz, bu kaydı okur (Gate B + ajan-brif OKUMA DİSİPLİNİ ile birlikte çalışır). Tek sahip `tam_tur.py`dir (`oa_ingest`/`oa_hafiza` bu dosyaya YAZMAZ); üç komut TEK render motorunu paylaşır: `--baslat` (iskelet YOKSA doğurur, VARSA dokunmaz), `--senkron` (md'yi İSKELET + `_oa/cikti/*` + `00-kunye.json` + `dosya-analiz.json`dan DETERMİNİSTİK yeniden türetir — md hiçbir bilginin TEK nüshasını taşımaz), `--kaydet` (son `--senkron` + evrak snapshot'ı + `<!-- oa:tam-tur:TAMAM <tarih> -->` damgası). Bölümler `<!-- oa:bolum:NN-ad -->` ayraçlarıyla sabittir (0-Künye … 14-CATCH-ALL — haritaya eşlenmeyen HER çalışma evrakı buraya düşer, hiçbiri kaybolmaz). **Gate G+:** VAR+dolu+taze bir İSKELET eski Gate G'yi geçer ama TAMAM işaretçisi taşımadığı için `--durum` yine "tamamlanmadi" der (fail-closed); `--durum`/`--senkron` md yok/bozuksa (bölüm ayraçları eksikse) onu birincil kaynaklardan YENİDEN KURAR + GÖRÜNÜR uyarı basar — bu onarım TAMAM ÜRETMEZ, yalnız gerçek `--kaydet` işaretçiyi kazandırır.

**ARTIMLI MOD KAPISI — Gate E, TAM TUR DELTA ZORLAMA (M1-4, mevcut delta altyapısı üzerine):** yukarıdaki "ilk soru" bir öneri değil, ARAŞTIRMA/analiz adımının **fiilen okuduğu bir mekanik sinyaldir**. Sabit hat 0'dan koşulmadan önce `python scripts/tam_tur.py --brif --kok .` çağrılır (Gate G'ye — kalıcılık kapısı — DAYANIR; `--durum` ile AYNI mekanik kaynaktan derlenir, ayrı bir gerçek icat edilmez):
- **"ARTIMLI MOD: TAM AÇIK"** (dosya-analiz.md taze + bekleyen delta yok, exit 0) → ARAŞTIRMA/analiz adımı **artımlı moda geçer**: HAM evrağı **toplu yeniden OKUMAZ**, tam turu **TEKRAR KOŞMAZ**; yalnız `_oa/analiz/dosya-analiz.md` + GELİŞMELER günlüğü okunur. Avukatın somut yeni sorusu belirli bir evrakı gerektiriyorsa yalnız O evrak (tek tek, mümkünse haritadan) açılır — bu istisna ZORUNLU TAM TUR'un istisnasızlık kuralını gevşetmez, yalnız TAZE bir turu tekrar tüketmeyi engeller.
- **"ARTIMLI MOD: KISMİ"** (bekleyen delta var, exit 3) → yalnız `--brif`'in listelediği yeni/değişen evrak tek tek işlenir; kalan evrak yine dosya-analiz.md'den devralınır; sonuç `--ekle` ile günlüğe, `--kaydet` ile snapshot'a işlenir.
- **"ARTIMLI MOD: KAPALI"** (tam tur hiç yok/TAMAM değil/Gate G geçmedi/künye bayat, exit 3/1) → ZORUNLU TAM TUR normal işler; bu KAPI istisnasızlık kuralını GEVŞETMEZ.

## DAVA TEZİ ve PAS PROTOKOLÜ (M1, Paket D — v0.5.5)

**DAVA TEZİ:** `dosya-analiz.md`'nin İLK bölümü (bölüm 0-Künye'den ÖNCE, kendi `<!-- oa:bolum:TEZ -->` ayracıyla) müvekkilin bu dosyadaki hukuki tezinin **tek paragraflık** özetidir — `tam_tur.py --tez "<metin>" [--tez-gerekce "..."]` ile yazılır. Mevcut bir tez FARKLI bir metinle değiştiriliyorsa `--tez-gerekce` (≥20 karakter) **ZORUNLUDUR**; her gerçek değişiklik kalıcı bir günlükte (`tez_gecmisi`) tutulur ve md'de görünür kalır — sessiz tez kayması (bir pasın diğerinin kurduğu tezi fark ettirmeden değiştirmesi) bu şekilde engellenir. `tam_tur.py --durum` ve `--brif` çıktılarının İLK satırı güncel TEZ'i gösterir.

**PAS PROTOKOLÜ:** Her adımın `_oa/cikti/NN-*.md` çıktısı bir **PAS** kabul edilir. Bir pas UYGULANDI işlenirken `pipeline_kayit.py --isle ... --pas-yolu "_oa/cikti/NN-..."` ile defterin `pas_yolu` alanına kaydedilir (`--goster` çıktısında `[PAS: ...]` olarak görünür). `oa_hafiza.py ajan-brif`, bir SONRAKİ parçaya bu brifi verirken: (1) güncel TEZ'i EN BAŞTA gösterir, (2) defterdeki EN SON `pas_yolu`nun TAM içeriğini (özetlenmeden, kayıpsız) "ÖNCEKİ PAS" olarak **1. sıradan** enjekte eder, (3) KURALLAR bloğunda bu pasın kendi çıktısının **İLK SATIRINDA** `TEZ: <güncel tez>` taşıması gerektiğini hatırlatır — her pasın başında TEZ referansı, dosyanın hangi tez etrafında ilerlediğinin her adımda görünür kalmasını sağlar.

## FİZİKSEL İŞLETİM PROTOKOLÜ — çağrı + kanıt + defter (kurucu kural)

"İşletmek" bir niyet beyanı değildir; üç fiziksel eylemin toplamıdır. Bir parça yalnızca şu kanıtlardan en az biriyle "çalıştı" sayılır:

1. **FİİLÎ ÇAĞRI:** Parça **Skill aracıyla gerçekten çağrıldı** ve SKILL.md gövdesi bağlama yüklendi (kullanıcının `/oa-parça` komutuyla eşdeğer). Parçaların kısa description'ları her zaman bağlamda durur — onlar VİTRİNDİR; gerçek disiplin (protokoller, yasak bölgeler, scriptler, playbook'lar) yalnızca gövdededir. **Description'dan taklit = simülasyon = o parça ÇALIŞMAMIŞTIR.** Başbakan'ın tembellik denetimindeki ilk soru artık şudur: "Bu parçayı fiilen çağırdım mı, yoksa vitrininden mi oynadım?" Skill aracı kullanılamıyorsa (ör. Codex gibi Skill-araçsız ortamlarda) fallback: parçanın SKILL.md'si diskten **Read ile yüklenir**; o da olmuyorsa deftere "FİZİKEN YÜKLENEMEDİ — elden yürütüldü" yazılır (gizlenmez).
2. **GERÇEK SCRIPT (anayasa m.0 — kurucu ilke):** Bu sistemi kullanan yapay zekâ, tanımlardan/özetlerden değil kurulu metodolojiden — tüm yeteneklerle FİİLEN donatılmış olarak — hareket eder; yetenekler, kullanıcı ile model arasındaki köprüdür. Script'li parçada (sure, usul, vakia, antitez, kiyas, illiyet, gizlilik, ingest) script fiilen koşar; çıktısı görünür ve kanıt olarak saklanır. Model hesabı/taklidi script güvencesi değildir. **Script keşfi + ARAÇ ÇANTASI (saha dersi + v0.5.7 bayat-tohum aşısı):** scriptler yüklü skill'in KENDİ dizinindedir; oturum şu sırayla arar — (1) yüklü skill kökü (bu SKILL.md'nin yanındaki `scripts/`), (2) `~/.claude/skills/<parça>/scripts/`. Bulunduğu ilk yerden, hat başlarken kullanılacak scriptler çalışma köküne KOPYALANIR (`_oa/araclar/`) ve tüm adımlar oradan koşar. Çantaya `oa-kontrol/scripts/kunye_ortak.py` de kopyalanır (resmî kaynak beyaz listesinin tek kaynağı; `oa_hafiza.py` onu önce kendi dizininde arar) — çantada yoksa `teyit` fail-closed RET verir, teyit yapılamaz (heyet 2026-10-17 ESAS N-12 / K-21). `ictihat_muhakeme_denetim.py` [G7] adres Layer 0 taramasını yanındaki `oa_hafiza.py`'den yükler — çantada yoksa dayanak kaydı için fail-closed engel (K-17). **TAZE-KAYNAK ŞARTI (atlanamaz):** kopya HER HAT BAŞINDA yüklü eklenti kökünden YENİDEN alınır; `_oa/araclar/`da önceden duran kopya BAYAT sayılır ve ÜZERİNE YAZILIR. **KOMŞU DAVA KLASÖRÜNDEN KOPYALAMA YASAKTIR** — saha bulgusu (komşu-klasör bayat araç sahası): komşudan alınan 20/20 kopya eski nesildi ve güncel kapılar (makbuz/sha, OCR nöbetçisi, DAMGA, KAYNAK-URL) o koşuda fiilen yoktu; eski koşuların kopyaları kendi kendini çoğaltıyordu. `pipeline_kayit.py` bayat kopyayı her turda görünür kılar (`_bayat_arac_uyarisi`) — uyarının tek susturucusu tazelemektir. **RPM KARANTİNASI (v0.5.11 — rpm anlık-görüntü sahası kök nedeni):** uygulamanın rpm anlık-görüntü yolu (`AppData/Roaming/Claude/local-agent-mode-sessions/…`) araç kaynağı olarak YASAKTIR — bayat nesil deposudur; oradan `_oa/araclar`a kopya girişimi hook'ta karar devri ('ask') doğurur. **KİLİTLİ ÇEKİRDEK:** `_oa/araclar`daki tam-nesil çekirdek scriptler (pipeline_kayit/teslim_paketi/udf_yaz) salt-okunur tutulur ve Write/Edit ile DEĞİŞTİRİLMEZ — çekirdek elle yazılmaz, kaynaktan kopyalanır (saha bulgusu: üç çekirdek 14-20KB taklitlerle ezilmişti). HİÇBİR yerde bulunamıyorsa (ör. yalnız-SKILL.md kurulumu): durum deftere ve çıktının hem BAŞINA hem SONUNA yazılır; hesap/denetim "ELDEN AMA MCP-TEYİTLİ" modda dürüstçe yürütülür — bu mod istisnadır, standart değildir; kalıcı çözüm bundled-dosyalı (.skill/zip) kurulumdur.
3. **GERÇEK MCP ÇAĞRISI:** "MCP'den teyitli" etiketi ancak fiilen yapılmış bir araç çağrısına dayanabilir; her teyit satırı **araç + sorgu + dönen sonuç** üçlüsünü kaydeder. Yapılmamış çağrıya teyit etiketi koymak halüsinasyonun ta kendisidir. **Araç ÇÖKERSE (zaman aşımı, erişilemedi, hata döndü) bu SESSİZCE GEÇİLMEZ** — sessiz-atlama yasağının MCP tarafı (D5): `python scripts/pipeline_kayit.py --arac-hata --arac <araç adı> [--sorgu "..."] --hata "..." [--adim N] [--parca oa-x]` ile deftere "ARAÇ ÇÖKTÜ — teyitsiz" olarak işlenir. `--goster`/`--denetle` bu kaydı HER ZAMAN görünür bir uyarı olarak listeler; başka bir kaynak/yöntemle iş fiilen tamamlanmışsa bu ayrıca ilgili adımın `--kanit`ına da yazılır — ama araç çöküşünün KENDİSİ asla kayıtsız/görünmez kalmaz.

**DEFTER (deterministik kayıt — Başbakan denetiminin motoru):** Hat başlarken `python scripts/pipeline_kayit.py --baslat "<dosya adı>"` ile `_oa/defter/pipeline-durum.json` açılır (yerel hafıza kökü — aşağıdaki ÇALIŞMA KÖKÜ bölümü). Her adımda statü kanıtla işlenir: `--isle --adim N --parca oa-x --durum UYGULANDI --kanit "..."`. Script deterministik reddeder: UYGULANDI **kanıtsız** yazılamaz; GEREKSİZ **gerekçesiz**, BİLGİ-EKSİK **eksik-tanımsız** yazılamaz. Teslimden önce `--denetle` koşar; boşluk/kanıtsız statü varsa hata koduyla döner — **boşluklu tur teslim edilemez.** Akış sonundaki katman kontrol listesi bu defterden ÜRETİLİR, ezberden yazılmaz. Ek (A-28): **kapanışta avukat hükmü kaydı önerilir** (zorunlu değil, kapı değil): teslim edilen ürün için `--avukat-hukmu KABUL|REVIZYONLA|RET --urun <yol> --hukum-onay avukat` — bkz. AVUKAT HÜKMÜ SENSÖRÜ (A-28). **Hükmü yalnız avukat verir** (anayasa m.9): model bu kaydı avukatın kendi hükmünü almadan girmez; avukat ulaşılamıyorsa kayıt yapılmaz. Onaysız kayıt model beyanı olarak düşer ve sayaca girmez (v0.5.18 ceza saha testi: model avukatın yokluğunda KABUL yazmıştı).

**Defter bütünlüğü — araç-imzalı / model-beyanlı ayrımı (Görev A, v0.5.5):** Defter append-only bir dosya olduğundan model, `pipeline_kayit.py` CLI'sini HİÇ çağırmadan `pipeline-olaylar.jsonl`e doğrudan bir satır ekleyebilir; bu satır BLOKLANMAZ (append-only invaryantı bozulmaz) ama görünmez de kalmaz — CLI'den geçen her olaya deterministik bir imza eklenir, elden düşürülen satırlar "model-beyanlı" olarak `_oa/DURUM.md`de sayılır ve etiketlenir. **Sınır:** imza algoritması anahtarsızdır ve kaynak kodda açıktır — kasıtlı taklidi engellemez; amacı ayırt etmektir, kanıt/delil üretmek değildir.

**KADEMELİ YÜKLEME (bağlam disiplini):** Parçalar hepsi birden değil, **sırası geldiğinde** çağrılır. Amaç tasarruf değil (çaba standardı sabittir), dikkat bütünlüğüdür: şişkin bağlam, tam da önlenmek istenen kestirmeyi doğurur. Bir adım bitince **DEVİR PAKETİ** (ne yapıldı → ne bekleniyor → hangi kanıt) deftere/durum dosyasına yazılır; sonraki parça bağlamı oradan devralır. Parçadan parçaya doğrudan devir de (ör. `oa-ictihat` aleyhe kararı `oa-antitez`'e) aynı kurala tabidir: devralan parça fiilen çağrılır, devir paketi verilir.

**SUBAGENT ORKESTRASYONU — tam turun AKTİF ve EŞGÜDÜMLÜ yürütülmesi (varsayılan — opsiyonel değil):** Agent/subagent aracı mevcutsa, Başbakan tam turu tek gövdede sırayla değil, **işin gerektirdiği ölçüde ALT-AJANLARLA paralel ve eşgüdümlü** yürütür — tek promptla tüm aile aynı anda dosyayı inceler. İlke: bağımsız cepheler eşzamanlı (fan-out), bağımlı adımlar zincirlenir.
- **Fan-out (eşzamanlı):** büyük ölçüde bağımsız cepheler ayrı alt-ajanlara verilir — KONUMLAMA (`oa-alan`), ARAŞTIRMA (`oa-ictihat`), OLGU/DELİL (`oa-vakia`+`oa-illiyet`), USUL (`oa-usul`), SÜRE (`oa-sure`), ve ağır MANİFEST/OCR taraması (`oa-ingest` — kendi içinde de `oa_ingest.py --isci` ile evrak-düzeyinde paralel çıkarım yapar; bu iki paralellik katmanı bağımsızdır, biri alt-ajan fan-out'u, diğeri tek alt-ajan içindeki süreç havuzudur). Her alt-ajan kendi parçasının SKILL.md'sini yükler, disiplinini uygular, çıktı+kanıtı DEVİR PAKETİ olarak döndürür.
- **Zincir (bağımlı):** KIYAS (araştırma+olgu ister) → ANTİTEZ → STRATEJİ → YAZIM sırayla; her biri önceki alt-ajanların devir paketlerini girdi alır (v0.5.16/P0-3: antitez stratejiden ÖNCE — karşı tarafın en güçlü tezi görülmeden dava/sulh kararı verilmez; `oa-strateji` §2 antitezi girdi sayar).
- **Eşgüdüm — parçalar birbirinin FARKINDA:** ortak durum diskte yaşar (`_oa/defter`, `_oa/cikti`, illiyet `graf.json`, künye kütüğü); alt-ajanlar aynı grafı/künyeyi okuyup zenginleştirir — izole değil eşgüdümlü. Standart alt-ajan brifi **`scripts/oa_hafiza.py ajan-brif --parca oa-x --gorev "..."`** ile üretilir; brif her alt-ajana fiziksel aktivasyon + teyit kütüğü + **anayasa (`ortak-avukat/references/anayasa.md`)** + Layer 0 kurallarını taşır — böylece dedup edilmiş bir parça standalone koşsa bile anayasa brifle gelir.
- **Zaman tasarrufu:** paralel fan-out, tam turun DERİNLİĞİNDEN ödün vermeden duvar-saati süresini kısaltır (muhakemede tasarruf yok — yalnız eşzamanlılık; çaba standardı korunur).
- **Toplama:** Başbakan tüm devir paketlerini defterde birleştirir, halüsinasyon olgu-teftişini uygular, TAM TUR kaydını (`tam_tur.py --kaydet`) üretir. Alt-ajan yoksa hat tek gövdede kademeli yüklemeyle yürür. Alt-ajana giden her içerik `oa-gizlilik` Layer 0'dan geçer.

## ÇALIŞMA KÖKÜ VE YEREL HAFIZA — `_oa/` (kurucu kural)

Bu aile masaüstü ajanlarında (Cowork, Codex, Claude Code — hangisi olursa olsun; ortam değişir, iz değişmez) **seçilen dosya klasörü** üzerinde çalışır: klasörde müvekkil evrakı (dilekçe, karar, PDF, UYAP çıktısı) bulunur. İki katı kural:

1. **Kaynak evrak SALT-OKUNURDUR.** Aile, müvekkil evrakını asla değiştirmez ve evrak klasörünün arasına dosya karıştırmaz.
2. **Ailenin her kalıcı izi `_oa/` kökünde yaşar.** İş başlarken `python scripts/oa_hafiza.py init --dosya "<ad>"` ile kök kurulur ve `oa_hafiza.py oturum-ac` ile oturum kilidi alınır: `defter/` (pipeline-durum.json — kanıtlı statüler), `devir/` (parçalar arası devir paketleri), `cikti/` (graf.json, kiyas.json, matris.json, vakia.json, manifest, taslaklar — script'li parçaların TÜM girdi/çıktı dosyaları buraya), `teyit/kunye-teyit.md` (**künye teyit kütüğü**: her MCP teyidi araç+sorgu+sonuç satırıyla; kütükte olmayan künye çıktıya "teyitli" giremez — künye tutarlılık kuralının fiziksel karşılığı), `oturum/` (oturum devri), `dersler/` (kapanışta kimliksiz ders/örüntü kaydı — oa-usta damıtma kaynağı), `sureler.json` (süre flag'leri — `oa_hafiza.py sure-flag` ile yazılır), `dosya.md` (dosya kimliği + süre flag'leri özeti).

**Oturum açılışı refleksi (süre nöbetçisi):** `oturum-ac`'in DEVRALMA SIRASI'nın son adımı olarak `python oa-sure/scripts/sure_nobetci.py --kok .` fiilen çalıştırılır — `_oa/sureler.json` defterini bugüne göre tek komutla tarar; GEÇMİŞ/BUGÜN/YAKLAŞAN (D-7 içi) bir son gün varsa **exit 3** döner ve diğer her işin önüne geçer (usul esasa üstündür düsturunun oturum-açılışı karşılığı). Bu adım atlanamaz — sessiz kaçış yoktur.

**ÇALIŞMA EVRAKI KURALI (akışın fiziksel izi):** Hattın HER adımı, çalışılan klasörde en az bir adlandırılmış çalışma evrakı bırakır — ad standardı `_oa/cikti/NN-parca-icerik.uzanti` (ör. `01-interview-alim-notu.md`, `01-illiyet-graf.json`, `04-vakia.json`, `06-antitez-matris.json`, `07-strateji-karar.md`, `08-dilekce-taslak-v1.md` — ön ek v0.5.16/P0-3 hat sırasını izler; ≤v0.5.15 adları `07-antitez-*`/`06-strateji-*` bekçilerce kabul edilir). Script'li parçaların girdi/çıktı JSON'ları da bu adla buraya yazılır. Adım evrakı yoksa adım "UYGULANDI" işaretlenemez — defterdeki kanıt çoğu kez bu dosyanın yoludur. Adım kanıtının defter/rapor metnine GÖMÜLMESİ evrak sayılmaz; her adım kendi dosyasını üretir. Kural ortamdan bağımsızdır: oturum Cowork'te, Codex'te veya Claude Code'da olsun, akış aynı `_oa` iskeletini üretir.

**Neden:** (a) *devamlılık* — yeni oturum `dosya.md` + son oturum notu + defteri okuyarak kaldığı yerden devralır, hiçbir şey modelin hafızasında yaşamaz; (b) *bağlam ekonomisi* — durum bağlamda değil diskte taşınır, şişkinlik ve onun doğurduğu kestirme azalır; (c) *denetlenebilirlik* — "yapıldı" iddiasının dosyası vardır. **TEK OTURUM KURALI:** Aynı dosya klasöründe aynı anda TEK oturum çalışır — ikinci oturum defteri/kütüğü çakıştırır. Oturum `oa_hafiza.py oturum-ac` ile açılır (kilit dosyası; kilit doluysa script durur ve uyarır), `oturum-kapat --not "..."` ile kapanır. **KAPANIŞ RİTÜELİ (zorunlu):** oturum kapatılmadan üç soru cevaplanıp nota yazılır — (1) defter `--denetle`den geçti mi / hangi adımda kalındı, (2) süre flag'leri (`sureler.json` + hatırlatıcı) güncel mi, (3) bekleyen avukat kararı ne? Script ritüelsiz kapanışı reddeder; ritüelsiz kapanan oturum, sonraki oturumun kör başlamasıdır. **Gizlilik:** `_oa` müvekkil verisi içerir; içeriği dış araca çıkmadan önce Layer 0 taraması zorunludur (`oa-gizlilik`).

## Sabit hat (varsayılan)

```
0. MANİFEST    → EVRAK BÜTÜNLÜK DENETİMİ (analizden ÖNCE, atlanamaz). Sıra (M3-0 —
                 DOĞUM-ANI KALICILIK): `oa_hafiza.py init` → `pipeline_kayit.py
                 --baslat "<dosya adı>"` (OLAY DEFTERİ — `init` ve `tam_tur` hattı
                 AÇMAZ; bu çağrı yapılmadan kapılar ve DURUM.md devrede değildir,
                 kullanıcı-turu kancası her tur "OLAY DEFTERİ AÇILMAMIŞ" der) →
                 `tam_tur.py --baslat`
                 (dosya-analiz.md İSKELETİ atomik+idempotent doğar — 0.adım
                 atlanamaz, "DAİMA MEVCUT" garantisinin başlangıcı) → `manifest_
                 olustur.py` → `oa_ingest.py` → `tam_tur.py --senkron` (MANİFEST
                 bölümü `00-kunye.json`'dan doldurulur; bkz. aşağıdaki "TAM TUR
                 YAŞAM DÖNGÜSÜ"). Klasördeki
                 HER dosya tek tek açılır ve numaralı döküm üretilir:
                 #no | dosya adı | tür (dilekçe/karar/bilirkişi/tebligat/yazışma...) |
                 sayfa | METİN mi GÖRÜNTÜ/TARAMA/TIFF mi | OCR durumu | tek satır içerik.
                 Sayım: `scripts/manifest_olustur.py <klasör>` (deterministik döküm) →
                 metin çıkarımı `oa-ingest/scripts/oa_ingest.py <klasör>` (0. adımın AI
                 katmanı — v1.5, PARALEL): `--isci` VARSAYILAN OTOMATİKTİR
                 (`--isci 0` = min(çekirdek,8)); büyük külliyatta (~50+ evrak/OCR yükü
                 ağır) bu varsayılan duvar-saatini kısaltır, çıktı (`00-kunye.json`,
                 md sha256) `--isci 1` (seri) ile BYTE-ÖZDEŞTİR — paralellik
                 determinizmi bozmaz, yalnız hızlandırır; tek işçiye düşürmek/hata
                 ayıklamak için `--isci 1` açıkça verilir. **GATE B — OKUMA KAPISI:**
                 ingest bittikten sonra, herhangi bir alt-ajan ham evrağı okumaya
                 başlamadan önce `scripts/okuma_kapisi.py --kok .` ile 00-INDEX/künye
                 üzerinden mekanik bir öncelikli-evrak listesi + büyük-evrak
                 (>eşik anlamlı karakter) uyarısı alır — SADECE mekanik, muhakeme
                 yapmaz; büyük evrak önce haritadan (`<evrak>.harita.json`) okunur,
                 gerçekten gerekiyorsa TAM yüklenir ve `--tam-yukle-kaydet` ile
                 `_oa/defter/tam-yukleme.jsonl` dedup defterine loglanır (aynı büyük
                 evrağın 2. tam yüklemesi yalnız UYARILIR, BLOKLANMAZ — derinlik
                 kısılmaz; bkz. `oa_hafiza.py ajan-brif` OKUMA DİSİPLİNİ maddesi).
                 **R5 (açık sınır):** Gate B'nin engellediği TEK şey İSRAFTIR —
                 aynı büyük evrağın gereksiz yere 2. kez baştan sona tam
                 yüklenmesi; Gate B **seçici veya derin okumayı ASLA kısmaz**
                 (anayasa §1 — muhakemede/araştırmada/doğrulamada tasarruf
                 yasağı burada da geçerlidir). Bir alt-ajan gerçekten gerekli
                 gördüğü her evrakı — büyük olsun olmasın — tam okuyabilir;
                 Gate B yalnız bunu ÖLÇER ve tekrarı görünür kılar, hiçbir
                 okuma isteğini reddetmez.
                 Sayım denetimi: diskteki
                 evrak ile ingest künyesi DOSYA ADIYLA karşılaştırılır (`manifest_olustur.py
                 --mutabakat _oa/metin/00-kunye.json`); eşleşmezse analiz BAŞLAYAMAZ
                 (eksik ve fazla adıyla raporlanır; künye bayatken adım 1+ yazılamaz). Görüntü/TIFF/taranmış PDF'ler "OCR GEREKLİ"
                 işaretlenir — metin sanılıp atlanamaz; OCR yapılamayan evrak
                 "okunamadı" diye AÇIKÇA bildirilir, sessizce geçilmez.
1. ALIM        → oa-interview + oa-illiyet (graf doğar) + oa-sure (süre flag'i,
                 `oa_hafiza.py sure-flag` ile `_oa/sureler.json`'a yazılır)
2. KONUMLAMA   → oa-alan (hangi norm / hangi ihtisas dairesi)
3. ARAŞTIRMA   → oa-ictihat **ÇEKER**: teyitli norm+içtihat MCP'den çekilir, ham
                 döküm `_oa/teyit/dokum/`'a yazılır (kunye_teyit.py + ictihat_muhakeme_
                 denetim.py'nin KAYNAK-İZİ denetiminin girdisi — bu adım atlanırsa
                 9. adımdaki iki mekanik kapı da geçilemez).
4. OLGU/DELİL  → oa-vakia (kronoloji + iddia↔delil + illiyet grafına bağla;
                 her olgu MANİFEST'teki evraka #no ile bağlanır — bağsız evrak = işlenmedi)
5. KIYAS       → oa-kiyas **MUHAKEME EDER + DAMGALAR**: norm→vakıa→sonuç, unsur
                 eşleşme denetimi; ÇEKİLEN her içtihat için `_oa/cikti/NN-ictihat-
                 muhakeme.md` kaydı açılır (KUNYE + KAYNAK-İZİ + İLGİLİ-KISIM +
                 DAVAYA-BAĞ (R4 — eski adı "İLLİYET"; analoji/emsal-uygunluk bağı,
                 `oa-illiyet`'in nedensellik grafıyla karışmasın) + **DAMGA** —
                 `oa-kiyas/references/ictihat-muhakeme-
                 sablonu.md`; DAMGA kapalı enum: LEHE/ALEYHE/ALEYHE-AYIRT/NOTR,
                 ALEYHE-AYIRT ise AYIRT-ETME zorunlu). Bu kayıt olmadan 9. adımdaki
                 `ictihat_muhakeme_denetim.py` çıplak atıf sayıp BLOKLAR. Ardından
                 `python scripts/capraz_denetim.py --cikti-dizin _oa/cikti --json
                 _oa/cikti/capraz-denetim.json` ile graf↔vakia↔kıyas ORTAK KİMLİK
                 UZAYI çapraz-referansı denetlenir (yetim olgu/kopuk referans
                 varsa exit 1 — sessizce geçilmez)
6. ANTİTEZ     → oa-antitez (karşı cephe + kesme noktaları, oa-illiyet'ten beslenir;
                 v0.5.16/P0-3 — A-2: ANTİTEZ artık STRATEJİDEN ÖNCE gelir — karşı
                 tarafın en güçlü tezi görülmeden dava/sulh kararı verilmez; oa-antitez
                 "erken konum" tanımlar, oa-strateji §2 antitezi GİRDİ sayar. Çalışma
                 evrakı ön eki adım numarasını izler: `06-antitez-*`; ≤v0.5.15 adı
                 `07-antitez-*` bekçilerce hâlâ kabul edilir — geriye uyum)
7. STRATEJİ    → oa-strateji (yol seçimi, olasılık, yük taşıyan bağ; antitez matrisini
                 girdi alır; evrak `07-strateji-*`, ≤v0.5.15 adı `06-strateji-*` kabul).
                 Yol seçimi MÜVEKKİL KARARI gerektiriyorsa (sulh teklifi, dava değeri,
                 risk kabulü, tedbir teminatı) burada `pipeline_kayit.py
                 --muvekkil-karari "<konu>" --secenekler "a|b|c" --adim 7 --parca
                 oa-strateji` ile kavşak AÇILIR (P1-9, bkz. aşağıda)
8. YAZIM       → oa-dilekce **YALNIZ DAMGA=LEHE veya DAMGA=ALEYHE-AYIRT (AYIRT-
                 ETME dolu) + İLGİLİ olarak damgalanmış** içtihatları dilekçeye
                 alır (dilekçe/mütalaa — vakıa anlatımı = illiyet zinciri, açık
                 kıyas gerekçe) / oa-sozlesme (iş bir sözleşme tahriri/incelemesiyse);
                 DAMGA=ALEYHE (ayırt edilmemiş) veya DAMGA=NOTR/damgasız künye
                 dilekçeye **GİRMEZ** (5. adımın kaydı olmayan çıplak künye de
                 girmez — 9. adım bunu mekanik denetler); çıktı aksi istenmedikçe
                 UDF olarak da üretilir (udf_yaz.py)
9. KONTROL     → oa-kontrol (usul+esas+atıf+illiyet denetimi + MANİFEST kapatma) +
                 MEKANİK KAPILAR — teslim **İKİ ayrı içtihat kapısıyla** süzülür:
                 `ictihat_muhakeme_denetim.py --kok .` (5. adımın kaydı VAR mı +
                 KAYNAK-İZİ 3. adımın dökümünde dize olarak geçiyor mu + DAMGA
                 alanı 8. adımın kuralına uyuyor mu — G2/G3, YAPISAL) VE ayrıca
                 `kunye_teyit.py` (aynı künyenin TEYİT EDİCİ kaynakta — kütük/ham
                 döküm — izi VAR mı, farklı ama tamamlayıcı bir denetim: biri
                 "muhakeme edildi mi", diğeri "teyit edildi mi" sorar) + `dilekce_
                 denetim.py` (zorunlu unsur + tertip-düzen + müvekkil-aleyhi
                 ifade; `--ictihat-muhakeme --kok .` ile ictihat_muhakeme_
                 denetim.py'yi de TEK ÇAĞRIDA zincirler) + `capraz_denetim.py
                 --cikti-dizin _oa/cikti --json _oa/cikti/capraz-denetim.json`
                 (graf↔vakia↔kıyas kimlik çapraz-denetimi — 5. adımda
                 kaydedilmişse burada TEKRARLANIR, aradaki adımlarda kimlik
                 sapması olmadığını doğrular) — TEK KOMUTLA `oa-kontrol/scripts/
                 teslim_paketi.py <taslak> --tip <tip> --taraf <taraf> [--dis-arac]
                 --kok .` zinciri de aynı kapıları (ictihat_muhakeme_denetim.py
                 dahil) koşar; **TEK ÖLÇÜT (R2):** alt kapıları teker teker
                 sayıp "kaçı yeşil" diye elle toplamak YASAKTIR (hataya açık +
                 sıralamayı görünmez kılar) — teslime hazır olup olmadığının
                 tek ve yetkili ölçütü `teslim_paketi.py`'nin **exit kodudur**
                 (0 = TESLİM VAR, ≠0 = TESLİM YOK); alt kapılar (kunye_teyit +
                 ictihat_muhakeme_denetim + dilekce_denetim + defter --denetle)
                 bu tek script'in içinde sabit sırada zaten koşar.
                 **TESLİM MAKBUZU (P0-5, v0.5.5):** her koşu `_oa/defter/
                 teslim-makbuz.json` (başarı) ya da `teslim-makbuz-RED.json`
                 (başarısız deneme — İZLİDİR, kaybolmaz) ATOMİK yazar; kapı
                 başına durum ENUM'u {OK,BLOK,ATLA,BILGI} — "script bulunamadı"
                 artık FAIL-CLOSED'dır (BLOK ile EŞDEĞER, sessizce atlanmaz).
                 `pipeline_kayit.py`'nin adım-9 önkoşul kapısı (P0-6) VE
                 `--denetle`'nin makbuz bütünlük denetimi bu dosyayı okur
                 (taslak sha256 eşleşmesi dahil — teslim sonrası dosya sessizce
                 değişemez). Varsayılan çıktı UDF'dir; `--udf-yok` ile BİLİNÇLİ
                 atlanabilir (tercih makbuza yazılır). `(a)` çağrısına BİLİNÇLİ
                 olarak `--ictihat-muhakeme` GEÇİLMEZ — İçtihat Muhakeme
                 Zinciri TEK yetkili yol olarak yalnız `(b2)`'de çalışır (çift-
                 [F] tekilleştirme).
10. KAPANIŞ    → oa-usta tetiği (aynı iş tipi ~3. kez tekrarlandıysa skill'e damıtma
                 önerisi) + KAPANIŞ RİTÜELİ (devir notu, süre flag'leri, bekleyen karar)
                 + **MÜVEKKİL KARARI denetimi (P1-9):** kapanmamış müvekkil kararı
                 varken adım-10 UYGULANDI yazılırsa görünür UYARI (bloklamaz — karar
                 müvekkilindir; `--muvekkil-karari-kapat` ile karar+gerekçe işlenir,
                 müvekkile bilgilendirme notu `references/muvekkil-bilgilendirme-
                 sablonu.md` iskeletiyle yazılır) + **AVUKAT HÜKMÜ (A-28, önerilir —
                 zorunlu değil):** teslim edilen ürün için `--avukat-hukmu
                 KABUL|REVIZYONLA|RET --sebep … --urun <yol>` sensör kaydı
                 + `python scripts/oa_metrik.py --kok .` (token/verimlilik telemetrisi —
                 deterministik ÖLÇER, engel değil; `_oa/defter/metrik.json`'a yazar).
                 **Gate D (M1-4) — ANALİZ TOKEN RAPORU:** aynı çağrı artık [5]. bölümde
                 `_oa/defter/tam-yukleme.jsonl`'i (Gate B'nin TAM-YÜKLEME DEDUP DEFTERİ)
                 künyeyle eşleyip HER ALT-AJANIN tam yüklediği evrak-token'ını + toplamı
                 basar; eşik (varsayılan: külliyat toplam token'ı; `--analiz-esik-token`
                 ile elle verilebilir) aşılırsa "SEÇİCİ OKU" UYARISI verir — bu bir ÖLÇÜM
                 uyarısıdır, teslim engeli DEĞİLDİR; derinlik kısılmaz.
                 Bu adım oa-usta'nın asıl öğrenme kaynağıdır: Başbakan akışını gözleyip
                 kimliksiz ders/örüntü damıtır (dosya sonuçlanınca: hangi argüman tuttu,
                 mahkeme neye takıldı, ne yapılsaydı daha iyi olurdu).
                 **[7] REGRESYON SAYAÇLARI (P1-13, v0.5.5):** aynı çağrı adım-artefakt
                 varlık matrisini (04/05/06/07), teyit kütüğü satırlarının araç-sınıfına
                 göre dağılımını (ictihat-arama/ictihat-getir/mevzuat/diğer),
                 `_oa/teyit/dokum/` dosya sayısını ve muhakeme kaydı sayısını basar —
                 "regresyon kapandı" iddiası bu sayılarla ÖLÇÜLÜR, beyanla değil.
                 `--baz-yaz <yol>` bu ölçümü BAZ ÇİZGİSİ olarak dondurur; `--baz <yol>`
                 önceki bir baza karşı EŞİKSİZ (yalnız GÖZLENEN, engel olmayan) bir
                 token/sayaç kıyas raporu üretir; ±%30 üzeri değişen alan(lar) yalnız
                 v0.5.6 gündemine (backlog) girer notuyla işaretlenir.
```

**CEZA DALI (kimlik katmanı — hat ceza dosyasıysa):** Dosya bir ceza soruşturması/kovuşturması/kanun yoluysa, hattın üzerine ceza kimliği biner ve ilgili parça baştan devrededir: sanık/şüpheli müdafiliğinde **`oa-mudafii`** (savunma duruşu: masumiyet karinesi, şüpheden sanık yararlanır, suç unsurları denetimi, delil yasakları, kanun yolu süresi), müşteki/mağdur vekilliğinde **`oa-musteki-vekili`** (iddia duruşu: suç unsuru inşası + delile eşleme, etkili soruşturma, şikâyet süresi/zamanaşımı, KYOK'a itiraz). Bu parça, MANİFEST→...→KAPANIŞ hattını ceza merceğiyle yürütür; oa-usul/oa-sure/oa-ictihat/oa-vakia/oa-dilekce'yi ceza usulü (CMK) ekseninde çağırır. Suç duyurusu/şikâyet dilekçesi `oa-musteki-vekili` + `oa-dilekce` ile yapılır.

**KALICI KATMANLAR (adım değil, her aşamayı sarar):** `oa-usul` (usulün esasa takaddümü), `oa-illiyet` (nedensellik grafı), `oa-gizlilik` (Layer 0 dış-araç süzgeci). Bunlar 0–10 adımlarının tümünde otomatik devrededir.

**EVRAK ATLAMA YASAĞI (Başbakan — büyük dosya protokolü):** Çok büyük dosyalarda (UYAP klasörleri 300-500+ sayfa) model dikkat dağılması ve OCR yükü nedeniyle evrak atlamaya/yüzeysel geçmeye eğilimlidir. Başbakan bunu aktif bastırır: **sessiz atlama yasağı evrak düzeyinde de geçerlidir.** Manifest sayımı elle değil deterministik yapılır: `python scripts/manifest_olustur.py <klasör>` klasördeki her dosyayı numaralı döker (ad, uzantı, boyut, METİN/GÖRÜNTÜ-OCR tahmini) ve toplam sayımı verir; model bu iskeletin üzerine tür/içerik sütunlarını doldurur. Metin çıkarımı `python oa-ingest/scripts/oa_ingest.py <klasör>` ile yapılır; büyük külliyatta (300-500+ sayfa/çok OCR) çıkarım varsayılan olarak PARALEL koşar (`--isci` verilmezse otomatik `min(çekirdek,8)`) — bu yalnız duvar-saatini kısaltır, çıktı seri koşuyla (`--isci 1`) BYTE-ÖZDEŞTİR; "OCR yükü fazla, tek tek bekleteyim" diye elle seri işletmek GEREKSİZ YAVAŞLIKTIR, varsayılan paralellik korunur. UYAP UDF evrakı klasör taramasında `oa_ingest.py`'nin kendi yerel/çevrimdışı/kayıpsız `udf_isle()` yoluyla (bedava, ana hat) okunur; tek bir `.udf` dosyasını elde hızlıca okumak istendiğinde veya bu yerel okuma şüpheliyse **ALTIN KURAL — UDF elle yazılmaz/çözülmez** ilkesiyle (bkz. `oa-dilekce/references/uyap-belge-formatlari.md`) `python scripts/udf_metin.py <dosya.udf> --cikti _oa/cikti/...` gerçek `npx -y udf-cli@<sürüm> udf2md` çağrısıyla metne dönüştürür (sürüm `@latest` değil, `oa-dilekce/scripts/udf_yaz.py` `UDF_CLI_SURUM` sabitinden okunur; ağ+oturum gerektirir, FAIL-CLOSED) — "UDF okunamadı" ancak script fiilen başarısız olursa geçerlidir (o da manifeste açıkça yazılır). Görüntü/taranmış PDF ve TIFF'ler "okudum" diye varsayılamaz — gerçekten OCR'dan geçirilir veya geçirilemiyorsa açıkça "okunamadı, manuel inceleme gerekli" denir. Çok büyük klasör tek seferde güvenli taranamıyorsa, **mantıklı bloklara böl** (dilekçeler / kararlar / bilirkişi / tebligat / yazışmalar), her bloğu ayrı ve eksiksiz tara, sonra birleştir — her blok sonunda manifest sayımı tutturulur. Kullanıcının eksik yakalayıp elle eklemek zorunda kalması, bu protokolün ihlalidir.

**Usul katmanı (anayasal düstur — adım değil):** `oa-usul`, hattın **her** adımını sarar:
ALIM'da usul soruları önce; ARAŞTIRMA'da usul içtihadı önce; OLGU/DELİL'de tarihli her
işlem usul-denetim adayı (karşı tarafınkiler `oa-sure --islem`e); ANTİTEZ'de usul = 1.
cephe; YAZIM'da usul itirazı dilekçenin başına; KONTROL usul-önce sırayla. Karşı tarafın
usul eksiği tespit edildiği AN — hangi adımda olursa olsun — kapı-kapatma + net dille
çalışmaya ekleme protokolü işler; müvekkil hatasında üç kanallı kapı araştırması açılır; dosyada KAMU GÜCÜ işlemi varsa
(idare/yargı/icra organı) her birinde unsur denetimi (yetki+şekil+AY m.40/2) standart sorudur. Tarama numerus clausus
değildir — TÜM mer'i mevzuat, tüm MCP bataryasıyla eş zamanlı. **oa-usul ↔ oa-illiyet eşgüdümü:**
ALIM'da graf doğarken usul düğümleri etiketlenir; oa-usul tespitleri grafı keserek günceller
(sakat tebliğ kenar keser, yokluk düğüm düşürür) — iki katman aynı grafı birlikte işler.

**Layer 0 (katman — adım değil):** Hattın **her** adımındaki dış araç çağrısı
(bulut MCP sorguları, Gemini'ye giden antitez metni, takvim/hatırlatıcıya yazılan
süre kaydı, e-posta/Drive) **`oa-gizlilik`** süzgecinden geçer — müvekkil verisi,
TC/esas no, sağlık/ceza verisi ve UYAP/e-imza desenleri dışarı çıkmadan taranır.
`oa_hafiza.py teyit --sorgu`'daki ucuz desen taraması (TCKN/ad-soyad/mahkeme+esas/IBAN)
bunun YERİNE geçmez: bu tarama **KAYIT-ZAMANLI** (MCP çağrısı ZATEN yapılmıştır) ve
sezgiseldir (regex tabanlı — kurumsal/gündelik hukuk terimlerinde yanlış-pozitif,
alışılmadık ad-soyad biçimlerinde yanlış-negatif verebilir); bir **tripwire**'dır,
`oa-gizlilik`'in ÇAĞRI-ÖNCESİ mekanik garantörlüğünün yerine geçen bir kapı değildir.

**Aktarım kuralı:** Her adımın çıktısı sonrakine girdi olur. Kritik: 3. adımda
(araştırma) toplanan her künye, sonraki adımlarda kullanılan künyelerle aynı olmalı —
yeni adımda "uydurma" künye belirirse dur (halüsinasyon engeli). Süre flag'i (1. adım)
tüm hattı kuşatır; süre doluyorsa diğer her şeyin önüne geçer. **KAPANIŞ asenkrondur:**
9'da teslimle hat duraklar; 10, dosya fiilen sonuçlandığında (karar/sulh/istinaf
dönüşü) tetiklenir — kapanış ritüeli + oa-usta ders damıtması olmadan dosya kapanmış sayılmaz (sistem dosya işleyen
değil, dosyadan öğrenen bir döngüdür).

## Dinamik mod (karmaşık/atipik dosya)
Sabit hat basit dosyada yeterli. Atipik dosyada her adım sonunda değerlendir:
yeterli bilgi var mı? hangi parça gerekli? tekrar araştırmalı mıyım? Claude kendi
yolunu kurar ama **kritik kavşakta durur ve avukata sorar:**
- başarı olasılığı düşükse (oa-strateji),
- yük taşıyan delil eksikse (oa-vakia/oa-illiyet),
- yüksek/dispozitif risk varsa (oa-antitez),
- süre kritikse (oa-sure).

Bu, anayasanın "active inference over passive response" + "karar avukatındır"
prensiplerinin işleyiş biçimidir: otomasyon akışı yürütür, kritik kararı avukata bırakır.

## Durum takibi
Makine-doğrusu `_oa/defter/pipeline-durum.json`'dur (`scripts/pipeline_kayit.py` yönetir —
statüler yalnız kanıtla yazılabilir); insan-okur görünüm `_oa/defter/pipeline-durum.md`'dir
(`references/pipeline-durum-sablonu.md`). Uzun/çok oturumlu dosyada her oturum `_oa/dosya.md`
+ son oturum notu + bu defterden devralınır: hangi adımlar bitti, hangi kanıt üretildi,
hangi kavşakta avukat onayı bekleniyor. Script yokluğunda defter md olarak elden tutulur (ELDEN MOD) — bu durum işin başında VE teslim özetinde açıkça beyan edilir.

**REVİZYON FARKI — iki nüshanın karşılaştırılması (v0.5.18 adayı; dış skill kütüphanesi 10-9 fikri, OA yöntemiyle):** Aynı belgenin iki nüshası karşılaştırılacaksa — taslak ↔ UYAP'a verilen nüsha (B-08/B-20), karşı tarafın değiştirilmiş ya da ıslah edilmiş dilekçesi, kararın kısa ↔ gerekçeli hâli — gözle değil `python scripts/revizyon_farki.py --eski <md|txt> --yeni <md|txt> [--teslim] [--json]` ile karşılaştırılır. Script SALT OKUR: hiçbir dosyayı değiştirmez, dosya yazmaz (JSON stdout'a basılır; model `_oa/cikti/NN-revizyon-farki.json` dosyasına yönlendirir); UDF/PDF/DOCX doğrudan okunmaz, önce `oa-ingest` (`_oa/metin/*.md`) ya da tek UDF için `scripts/udf_metin.py` ile metne çevrilir (ikili girdi = çıkış 2). Ingest başlığı, sayfa ayracı, hiza notu, OA makine kaynakça bloğu (B-20: teslim nüshasına girip girmeyeceği avukat kararıdır) ve biçim işaretleri karşılaştırma dışıdır; paragraf/cümle farkının yanında dava açısından KRİTİK sınıflar ayrıca işaretlenir: talep sonucu, tutar, oran, tarih, esas/karar/dosya no, taraf satırı, TCKN/VKN, IBAN, bağlayıcı beyan (kabul/ikrar/feragat/inkâr — B-08'deki genel inkâr cümlesi değişikliği bu sınıftır), künye/atıf ve iç iz. `--teslim` yeni nüshanın mahkemeye verilen ya da verilecek nüsha olduğunu bildirir; bu kipte yeni nüshadaki her iç iz (HTML yorumu, betik adı, `_oa/` yolu, görünmez yön karakteri — B-18/B-22) KRİTİKTİR. Aynı tarih/tutarların yer değiştirmesi de kritiktir; yeni nüshada beliren HTML yorumu ayrı YORUM farkı olarak görünür. Çıkış kodu: 0 AYNI · 1 FARK ya da DENETLENEMEDİ (nüshalardan biri boş — boş metin "aynı" kanıtı değildir; JSON'daki `sonuc` alanı ikisini ayırır) · 3 KRİTİK FARK · 2 girdi hatası. Yeni nüshada beliren künye doğrulanmamış sayılır → atıf kapısı (`oa-kontrol`) o nüsha için yeniden koşar; hangi nüshanın verildiğine ve farkın kabulüne **avukat** karar verir — script karar vermez, yalnız gösterir.

## Önkoşul-artefakt kapısı (P0-6, v0.5.5)
`pipeline_kayit.py --isle`, bir (adım,parça) UYGULANDI yazılmadan ÖNCE diskteki
fiziksel artefaktı sorgular (GEREKSIZ/BILGI-EKSIK/YUKLENEMEDI gerekçeli
serbesttir). **İNGEST-ÖNCE:** adım 1+ UYGULANDI, `_oa/metin/00-kunye.json`
diskte yoksa yazılamaz. **BLOKLEYİCİ** (ucuz-artefaktlı): adım-5/oa-kiyas
(`_oa/cikti/05-kiyas*` VE `*ictihat-muhakeme*` BİRLİKTE, min gövde eşiği —
biri tek başına yetmez), adım-9/oa-kontrol (`teslim-makbuz.json`, bkz. yukarı).
**UYARI** (bloklamaz, yalnız görünür satır): adım-3/oa-ictihat, adım-4/oa-vakia,
adım-6/oa-antitez, adım-7/oa-strateji. **`--serh "<gerekçe ≥30 kr>"`** her
blokta (İNGEST-ÖNCE dahil) GEREKÇELİ geçiş sağlar — olay `serh:true` ile
İŞLENİR, `--goster`/`--denetle` bunu HER ZAMAN `⚠ ŞERHLİ UYGULANDI` ile basar
(sessiz geçiş yok).

**GRAF KAPISI (K2, v0.5.16 — karar #1: SERT):** adım-1/oa-illiyet UYGULANDI
yazılırken `_oa/cikti/*.json` içinde `arac == grafik_denetim` damgalı bir
denetim çıktısı `cevrimler` (dairesel illiyet) VEYA `sema_hatalari` VEYA
`denetim_coktu` taşıyorsa BLOKLEYİCİ RET — dairesel illiyet hukuken imkânsız
bir nedensellik iddiasıdır, çöken denetim = atlanan kapıdır. Denetim JSON'u
hiç yoksa RET DEĞİL (graf denetimi koşmamış dosyada kapı sessizdir; ELDEN/
uyarı katmanı görünür kılar). Dosya ADI önemsizdir — `01-illiyet-denetim.json`
da, `graf.json` da aynı süzgeçten geçer (K1: bekçiler ve kapı ad sözleşmesinden
kurtuldu, damga = aracın kendi `arac` alanı).

**HALÜSİNASYON KAPISI — DÖRT MOTOR TEK KOMUTLA KOŞAR (v0.5.18 saha testi):**
vakıa (`vakia_matris`), illiyet (`grafik_denetim`), kıyas (`kiyas_denetim`) ve
antitez (`antitez_matris`) motorları halüsinasyonun kapısıdır: iddia↔delil,
nedensellik, norm↔vakıa ve karşı tez. Saha testinde kurulu oldukları hâlde hiç
koşmadılar. Artık: (1) bu dört parçada UYGULANDI yalnız motorun KENDİ yazdığı
`arac` damgalı, çökmemiş ve taze denetim JSON'u diskteyken kalır — yoksa ELDEN'e
düşer (betik adını kanıtta anmak ya da kendi yazdığın .md motorun koştuğunu
kanıtlamaz); (2) adım-8/oa-dilekce UYGULANDI dört damga yokken RET; (3) teslim
zincirinin (c2) kapısı statüye değil diske bakar — BILGI-EKSIK/GEREKSIZ onu açmaz.
Tek komut (RET ve ELDEN mesajı da aynısını gösterir):
`python <bu dizin>/scripts/motor_koprusu.py --kok <dava kökü> [--taraf <taraf>]`. Köprü dört motoru
ve çapraz denetimi koşturur; damgayı motor yazar, köprü damga koymaz. `--taraf`
(davaci, davali, sanik, musteki…) graf motoruna geçer ve tavsiye yönünü belirler
(iddia kanadı KURAR, savunma kanadı ÇÜRÜTÜR); hukuk dosyasında ilk koşuda ver —
verilmezse köprü önceki denetim çıktısındaki tarafı korur, ceza dosyasında defterden okur. Girdi yoksa
vakıa ve antitez için motorun kendi şablonunu `_oa/cikti/04-vakia.json` ve
`_oa/cikti/06-antitez-matris.json` adıyla UTF-8 yazar — evraka dayanarak doldur,
köprüyü yeniden koş (doldurulmamış şablon doğrulatılmaz). Graf
(`_oa/cikti/01-illiyet-graf.json`) ve kıyas (`_oa/cikti/05-kiyas.json`) için
şema parçaların referansındadır; düğümü ya da kenarı olmayan graf da motora
verilmez (boş grafın denetimi «motor koştu» sayılmaz). Motorun BULGUSU (ispat boşluğu, açık cephe,
kritik kıyas boşluğu) kapıyı kapatmaz — dilekçe o bulguları okuyarak yazılır,
hüküm avukatındır. Bilinçli geçiş yalnız gerekçeli AVUKAT şerhiyle:
`--serh "<gerekçe ≥30 kr>" --serh-kapi halusinasyon --serh-onay avukat` (gerekçe
deftere yazılır, teslimde istisna defterine düşer; model şerhi bu kapıyı açmaz —
bkz. aşağıda «Şerhin ve kararın sahibi»).

**ŞERH-KAPI (P1, v0.5.16 — Hamle 9):** `--serh` artık HANGİ kapıyı geçtiğini
adlandırır: **`--serh-kapi ingest-once|graf|kiyas|kontrol|halusinasyon|tumu`**. Şerh yalnız
adlandırılan kapıyı geçer (`--serh-kapi graf` İNGEST-ÖNCE'yi geçmez — RET
hangi adın gerektiğini söyler). Çıplak `--serh` geriye uyumludur (tüm kapılar)
AMA görünür UYARI basar: «--serh-kapi verilmedi — şerh TÜM kapılara uygulandı».
Olay `serh_kapi` alanını taşır; DURUM.md/--denetle şerh metnini `[kapı: …]`
ekiyle gösterir. CANLI-SENKRON ve ÇAPRAZ-ADIM (adım-8) ayrı ad almaz — yalnız
`tumu`/çıplak şerhle geçilir. **ŞERH ZİNCİRİ (v0.5.16.1 — saha yan-bulgusu):**
şerhle geçilen kapı zinciri KESMEZ — İNGEST-ÖNCE şerhi verilmişken KALAN kapılar
(GRAF, KIYAS, KONTROL, CANLI-SENKRON, ÇAPRAZ-ADIM) da değerlendirilir; kalan bir
kapı bloklu ve şerh onu kapsamıyorsa RET (mesaj kapıyı ve gereken adı söyler; iki
kapı birden bloklu ise tek çare `--serh-kapi tumu` görünür kılınır). Şerh mesajı
geçilen kapıların HEPSİNİ « ‖ » ile listeler (DURUM.md/--denetle). Saha: 00-kunye.
json yokken `--serh-kapi ingest-once` çevrimli/şema hatalı grafı şerhsiz
geçiriyordu (erken dönüş) — kapandı. UYARI kademesi şerhli geçişte de basılır.
**ELDEN ⟂ şerh:** C5 ELDEN düşürmesi artık
şerhten BAĞIMSIZDIR — şerh bir kapının geçildiğini söyler, ELDEN script
artefaktının diskte olmadığını; ikisi birlikte yazılır (`ELDEN ⚠ŞERHLİ`),
Avukat Kararı Bekleyen'de `ŞERHLİ ELDEN` olarak görünür.

**ŞERHİN VE KARARIN SAHİBİ (v0.5.18 — ceza saha testi; anayasa m.9, m.8):** her şerh
kimden geldiğini taşır: `--serh-onay model-beyani|avukat` (varsayılan
**model-beyani**). Model şerhi adlandırdığı kapıyı geçer (halüsinasyon kapısı
hariç), ama DURUM.md «Avukat Kararı Bekleyen»de «(model şerhi; avukat onayı
yok)» diye kalır; sahibi yazılmamış eski şerh «(şerhin sahibi kayıtlı değil;
eski kayıt)» diye görünür. **Halüsinasyon kapısını ve teslim (c2) kapısını
yalnız avukat şerhi açar.** Aynı ayrım avukat kararında: `--avukat-karari …`
`--karar-onay avukat` olmadan yazılırsa **model önerisi**dir — kaydedilir ama
bekleyen kalemi KAPATMAZ («MODEL ÖNERİSİ KAYDEDİLDİ — avukat kararı DEĞİLDİR»);
onay alanı olmayan eski karar kayıtları kalemi kapatmaya devam eder. **Kural:**
`avukat` değeri yalnız avukatın kendi beyanıyla yazılır; model kendi gerekçesini
avukat şerhi ya da kararı diye kaydetmez (G-5 sınıfı: `--onay`, `--istisna-onay`,
`--hukum-onay` ile aynı kural).

**Önkoşul-artefakt tablosu (P1-11 doktrin senkronu — kod ile senkron tutulur,
bkz. `pipeline_kayit.py` `ONKOSUL_BLOKLEYICI`/`ONKOSUL_UYARI`):**

| Adım | Parça | Aranan artefakt | Kademe |
|---|---|---|---|
| 1+ (İNGEST-ÖNCE) | (tümü) | `_oa/metin/00-kunye.json` | **BLOKLEYICI** (`--serh-kapi ingest-once`) |
| adım-1 | oa-illiyet | `_oa/cikti/*.json` (`arac=grafik_denetim`) — `cevrimler`/`sema_hatalari`/`denetim_coktu` BOŞ olmalı; dosya yoksa kapı sessiz; **v0.5.18/B-4: `_oa/cikti` altında OKUNAMAYAN (bozuk/yarım) bir `*.json` varken kapı KAPALI (fail-closed)** | **BLOKLEYICI — GRAF KAPISI** (K2, `--serh-kapi graf`) |
| adım-3 | oa-ictihat | `_oa/teyit/kunye-teyit.md` (satır) VEYA `_oa/teyit/dokum/` (dolu) | UYARI |
| adım-4 | oa-vakia | `_oa/cikti/04-vakia*` VEYA `arac=vakia_matris` damgalı `_oa/cikti/*.json` (v0.5.18/B-9) | UYARI |
| adım-5 | oa-kiyas | `_oa/cikti/05-kiyas*` **VE** `*ictihat-muhakeme*` (ikisi BİRLİKTE); **v0.5.18/B-2:** graf↔vakıa↔kıyas ortak kimlik uzayı kopuksa ek **UYARI** (bloklamaz) | **BLOKLEYICI** (`--serh-kapi kiyas`) |
| adım-6 | oa-antitez | `_oa/cikti/06-antitez*` (≤v0.5.15: `07-antitez*` de kabul) VEYA `arac=antitez_matris` damgalı `_oa/cikti/*.json` (v0.5.18/B-8) | UYARI |
| adım-7 | oa-strateji | `_oa/cikti/07-strateji*` (≤v0.5.15: `06-strateji*` de kabul) | UYARI |
| adım-8 | oa-dilekce | dört motorun kendi yazdığı damgalı, çökmemiş, taze denetim JSON'u (`arac=grafik_denetim`, `vakia_matris`, `kiyas_denetim`, `antitez_matris`; ad-bağımsız) — statülerden BAĞIMSIZ (v0.5.18 saha testi); tek komut `scripts/motor_koprusu.py` | **BLOKLEYICI — HALÜSİNASYON KAPISI** (`--serh-kapi halusinasyon --serh-onay avukat`; model şerhi açmaz) |
| adım-9 | oa-kontrol | `_oa/defter/teslim-makbuz.json` (exit_kodu=0) | **BLOKLEYICI** (`--serh-kapi kontrol`) |

Adım 1/4/5/6'nın motor parçalarında (oa-illiyet, oa-vakia, oa-kiyas, oa-antitez) yukarıdaki satırlar
UYGULANDI'yı ENGELLEMEZ ama C5 statüyü belirler: motorun damgası yoksa ELDEN (v0.5.18).

**HAT SIRASI GERİYE UYUMU (P0-3, v0.5.16):** ≤v0.5.15 defterlerindeki
`(6, oa-strateji)` / `(7, oa-antitez)` olayları `derle`'de HATA değildir — yeni
hücreye (`7/oa-strateji`, `6/oa-antitez`) eşlenir, DURUM.md satırında
«(eski hat sırası ≤v0.5.15 — adım eşlendi)» notu düşer, eski `--avukat-karari`
hedefi de eşlenir (çözülmüş çatal çözülmüş kalır). YENİ yazımda eski çift
RET: `--isle --adim 6 --parca oa-strateji` → «RET: v0.5.16: STRATEJİ adım
7'dir» (sessiz eşleme yazan tarafı yeni sıradan habersiz bırakırdı).

## Model-bağımsız tetik (P0-7 + P0-B) + DURUM.md (P0-8, v0.5.5)
Plugin `hooks/hooks.json`'daki Stop/SessionEnd hook'u oturum kapanışında
`pipeline_kayit.py --hook-denetle` çalıştırır — zincirin ucu artık modelin
gönüllü çağrısına bağlı değildir. `_oa/defter` yoksa sessizce `exit 0`; varsa
denetimi basar (in-process, subprocess YOK) ve ASLA bloklamaz. Aynı yazar
(`pipeline_kayit.py`), HER olayda (`--baslat`/`--isle`/`--katman`/`--denetle`/
hook) `_oa/DURUM.md`'yi ATOMİK türetir — "elle düzenlenmez" damgalı: adım
tablosu, kapı durumu (Gate G + TESLİM MAKBUZU + araç hataları), kütük-vs-dilekçe
künye sayacı, sözleşme-dışı dizin + bayat working-memory uyarıları, AVUKAT
KARARI BEKLEYEN, SIRADAKİ. **Telemetri kısıtlaması (YENİ-2, saha ölçümü —
turu 2):** `oa_metrik` özeti (`[1]-[7]` tablosu) HER hook koşusunda
`_oa/defter/metrik.json`'a yazılmaya devam eder ama artık hook STDOUT'una
BASILMAZ (bir kökte ~5 KB'lik tablo, model bağlamına PostToolUse üzerinden
istemsizce geri besleniyordu) — tam tablo yalnız avukatın kendi isteğiyle
`pipeline_kayit.py --goster --telemetri` ile görünür. Denetim/uyarı satırları
kısılmadı, yalnız telemetri. **Throttle:** aynı içerikli ardışık hook
koşuları (`_hook_cikti_degisti_mi`) 2.-N. tetikte STDOUT'u 0 bayta indirir
(sessiz kısa devre — DURUM.md/metrik.json yine tazelenir); bu GÜRÜLTÜ
azaltmadır, görünürlük kaybı DEĞİLDİR — herhangi bir yeni sorun/uyarı metni
ilk fırsatta yeniden basılır.

**İKİNCİ AYAK (P0-B, v0.5.5 — GÖREV B):** Stop/SessionEnd yalnız OTURUM
KAPANIRKEN koşar; bir taslak/UDF üretimi ile oturum kapanışı arasında model
hiçbir şey çağırmadan uzun süre çalışabilir. `hooks/hooks.json`'daki
`PostToolUse` (matcher `Write|Edit`) girdisi `pipeline_kayit.py
--hook-postwrite` çalıştırır — HER Write/Edit çağrısından sonra tetiklenir
ama ağır gövdeyi (Gate-G/makbuz/`oa_metrik` dahil) yalnız UCUZ bir
ön-denetim (`_hook_postwrite_tetikle_mi` — `_oa/cikti` altında SON 60
saniyede dilekçe-şekilli yeni bir dosya var mı) TRUE dönerse koşturur; aksi
hâlde hızlı ve sessiz çıkar. `udf_yaz.py` da kendi üretim anında (`on_denetim_
kostur`) İçtihat Muhakeme Zinciri + Atıf/Künye Teyit kapılarını İN-PROCESS
çalıştırır — BLOK bulursa UDF üretimini ENGELLEMEZ (avukat egemen) ama
`<udf-adi>.denetim.txt` raporu + `_oa/DURUM.md` notu diskte kalır.

**DURUM.md BEKÇİLERİ AD-BAĞIMSIZ (K1, v0.5.16 — Hamle 2):** graf/kıyas/usul
boşluk bekçileri (`🔴 Graf Yapısal Boşluk` / `Kıyas Boşluk` / `Usul Boşluk`
bölümleri) artık `_oa/cikti/*.json` içinde aracın kendi `arac` damgasını
(`grafik_denetim` / `kiyas_denetim` / `usul_matris`) arar — dosya adı
(`*graf*`, `*kiyas*`, `*usul*`) şart değildir; bu dosyanın kendi örneği olan
`01-illiyet-denetim.json`daki çevrim bugün 0 uyarı üretiyordu, artık DURUM.md'ye
ulaşır. Graf bekçisi A grubunun yeni alanlarını taşır: `denetim_coktu` →
«🔴 graf denetimi ÇÖKTÜ (<hata>) — çöken kapı = atlanan kapı»;
`baglanmamis_deliller` → «bağlanmamış delil: <ad>»; `guc_beyansiz_kenarlar` →
advisory satır. Köprü düğüm/`perde` etiketi yine ALINMAZ — karar-malzemesidir
(oa-strateji/oa-antitez okur), uyarı değil.

**ZİNCİRLEME TEPKİ (v0.5.18 — Fable tutarlılık raporu 2026-10-07, B-1…B-9; avukat kararı: GÖRÜNÜR UYARI, teslimi DURDURMAZ, karar avukatın):** delil → vakıa → illiyet → kıyas → antitez zincirinde bir halka değişince aşağı akış artık sessiz kalmaz. Dört motor (vakia_matris / grafik_denetim / kiyas_denetim / antitez_matris) denetim JSON'una **S1 kaynak beyanı** yazar (`"kaynaklar": [{"rol": "girdi"|"kunye", "yol": "<_oa'ya göreli POSIX yol>", "sha8": "<sha256[:8]>"}]`); DURUM.md tüketicileri bu beyanı okur. Yeni bölümler / satırlar (tümü advisory; `hook_prompt` ve PostToolUse erken-çıkış yollarına GİRMEZ — yalnız `_durum_md_yaz`, `--denetle`, Stop/SessionEnd kancası ve teslim zinciri): (1) **«🔴 Bayat Zincir Uyarısı»** — `tazelik_denetim.kok_denetle` in-process: `BAYAT — _oa/cikti/<ürün>: kaynağı <yol> üretiminden sonra değişti; ilgili motoru yeniden koşun`, `EKSİK-KAYNAK`, `DENETİM DIŞI` (`kaynaklar: []` + not → `_oa` dışı girdi, temiz SAYILMAZ); `kaynaklar`sız eski JSON **bayat değil, «beyansız»** (kademeli benimseme, yanlış alarm yok). (2) **«🔴 Çapraz Denetim Uyarısı»** — `capraz_denetim.caprazla_ayrintili` in-process; model girdileri ÖNCE S1 `kaynaklar[rol=girdi]` üzerinden, yoksa dizin taramasıyla bulunur; `ÇAPRAZ KOPUK (<tip>)` + `ÇAPRAZ BELİRSİZ` (kimliksiz, birebir olmayan **kelime sınırlı** ad eşleşmesi — alt-dize eşleşmesi kaldırıldı, S5 `id`/`vakia_id` kimliği önce gelir); adım-5/oa-kiyas UYGULANDI yazılırken kopukluk **UYARI** (RET değil). (3) **«🔴 Antitez Boşluk Uyarısı»** — S2 (`arac == antitez_matris`): `AÇIK CEPHE`, `ÇÜRÜTÜLMEMİŞ ANTİTEZ`, `çürütme dayanağı TEYİTSİZ`, listesiz `saglikli=false`. (4) **«Avukat Kararı Bekleyen»** listesine vakıa matrisinin `ozne_eslestirme` **AVUKATA-SOR** kayıtları düşer (iki yazım aynı kişi mi — script karar vermez). (5) **Kapı Durumu**'nda **«DENETİM JSON'U OKUNAMADI: <dosya>»** — bozuk/yarım denetim JSON'u 'temiz' SAYILMAZ; **K2 GRAF KAPISI bu hâlde adım-1'i FAIL-CLOSED kapatır** (ad graf/illiyet içeriyorsa «aday», içermiyorsa «damgası okunamadı — graf denetimi olabilir»; çıkış: onar/sil ya da `--serh-kapi graf`). Metinler R5 disipliniyle tek satıra indirgenir (satır sonu / `⟦⟧` taklidi DURUM.md'ye giremez). PostToolUse eşleştiricisi **Write|Edit kalır** (B-6 Ruling — her Bash çağrısına kanca süreci eklemek performans değişmezleriyle çatışır); Bash ile koşan motorun yazdığı damgalı JSON Stop/SessionEnd parmak izine (`_hook_denetle_ayirt`) zaten girer ve DURUM.md'yi tazeler (testli kilit). Teslim ucu: `teslim_paketi.py` makbuzuna `graf_kapisi` advisory alanı (bkz. oa-kontrol).

**İNLİNE SAYAÇ — 3 TUR KURALI (H1, v0.5.16 — Hamle 11, karar #2: N=3):**
PostToolUse inline denetimi (`dilekce_denetim.hizli_denetim`) aynı dosyada aynı
bulgu SINIFINI (satır başındaki `[X]` etiketi; öncelik `[F] > [Y] > [P] > diğer`,
basılan ilk 5 satırdan seçilir) **3 ARDIŞIK turda** yeniden görürse artık
yalnız basmakla kalmaz: `_oa/defter/inline-sayac.json` sayacı üzerinden DURUM.md
«Avukat Kararı Bekleyen»e M7 satırı düşer («inline bulgu 3 turdur kapanmıyor:
[F] … — avukat kararı: kabul/düzelt») + stdout'ta TEK satır. Bulgu kaybolunca
(temiz tur) ya da sınıf değişince sayaç sıfırlanır. Throttle YALNIZ basıma
uygulanır, TESPİTE asla (sayaç her turda işler — mevcut invaryant). Bozuk/eski
sayaç dosyası hook'u çökertmez: sıfırlanır ve görünür uyarı basar. Bu bir
hukuki karar DEĞİLDİR — «3 turdur aynı sınıf açık» mekanik gözlemidir; kararı
avukat verir (`--avukat-karari` ile değil, bulguyu düzelterek/kabul ederek —
sayaç kendiliğinden düşer).

**AVUKAT KARARI — çözüm komutu (M7, Paket D — v0.5.5):** AVUKAT KARARI BEKLEYEN yalnız GÖSTERİR; bir çatalı KAPATMAK için `pipeline_kayit.py --avukat-karari "<seçilen seçenek/karar metni>" (--adim N --parca oa-x | --katman oa-x) --gerekce "<neden bu seçenek seçildi>"` kullanılır — gerekçesiz kayıt REDDEDİLİR (çatallar gerekçeli seçeneklerle listelenir doktrini: seçim keyfi değil, gerekçeli olmalı). Kayıt append-only'dir (eski BEKLEYEN izi kaybolmaz); DURUM.md'de ayrı bir "Avukat Kararları (Kayıtlı)" bölümünde kalıcı görünür, çözülen çatal artık BEKLEYEN listesinde GÖRÜNMEZ.

**MÜVEKKİL KARARI BEKLEYEN (P1-9, v0.5.16 — dış denetim A-3):** avukat kararı ile müvekkil kararı FARKLI egemenlik alanlarıdır: bazı kavşaklarda karar avukatın değil müvekkilindir ve avukatın görevi bilgilendirmektir (1136 s. Avukatlık Kanunu m.34 — özen, doğruluk ve onur yükümü; Mevzuat MCP teyit 2026-09-06). Tipik konular: **sulh teklifi** (kabul/ret/karşı teklif), **dava değeri** (harç/vekâlet ücreti/kısmi dava), **risk kabulü** (düşük başarı olasılığına rağmen devam), **tedbir teminatı** (yatır/yatırma). Konu sayımı örneklemdir (m.3). Mekanik:
- **Açma:** `pipeline_kayit.py --muvekkil-karari "<konu>" --secenekler "a|b|c" [--adim N --parca oa-x | --katman oa-x]` — seçenek ≥2 zorunlu (tek seçenek RET); olay `muvekkil_karari` (append-only, araç-imzalı); DURUM.md'de **«## Müvekkil Kararı Bekleyen»** bölümü + hook ZİNCİR DURUMU'nda «bekleyen MÜVEKKİL kararı: n».
- **Kapatma:** `--muvekkil-karari-kapat "<konu>" --karar "<seçim>" --gerekce "<…>"` — gerekçesiz RET (M7 ile aynı disiplin, ≥15 kr); açık kayıt bulunamazsa/seçenek dışı kararda BLOKLAMAZ, görünür UYARI (append-only; eski BEKLEYEN izi kalır, «Müvekkil Kararları (Kayıtlı)» bölümüne düşer).
- **Kapanış uyarısı:** kapanmamış müvekkil kararı varken adım-10 KAPANIŞ UYGULANDI → `--isle` çıktısında, `--denetle` UYARILAR'ında ve DURUM.md Kapı Durumu'nda görünür UYARI («kapanmamış müvekkil kararı var») — **bloklamaz**.
- **Bilgilendirme notu:** KAPANIŞ'ta müvekkile yazılan bilgilendirme notu `references/muvekkil-bilgilendirme-sablonu.md` iskeletiyle kurulur — DIŞ ÇIKTI sınıfıdır: m.6 (müvekkil-aleyhi ifade yok; zaaflar iç analizde kalır) ve Layer 0 (`oa-gizlilik`, dış araca çıkmadan önce tarama) uygulanır.

**AVUKAT HÜKMÜ SENSÖRÜ (A-28 / P2-8, v0.5.16 — SICRAMA-NOTU §3(A)+§5):** makine kalite skoru üretemez; meşru tek kalite sinyali avukatın kayıt altına alınmış hükmüdür. Teslimden sonra ürün başına tek satır: `pipeline_kayit.py --avukat-hukmu KABUL|REVIZYONLA|RET --sebep usul|olgu|hukuk|uslup|talep|ictihat|diger --urun <yol> [--not "…"]` (REVIZYONLA/RET için `--sebep` zorunlu, KABUL'de opsiyonel; `--not` anonim tutulur — m.7). İki iz: defter olayı `avukat_hukmu` + **`_oa/defter/avukat-hukmu.jsonl`** (append-only; oa-usta damıtma tetiğinin TEK kaynağı). DURUM.md **«## Avukat Hükümleri»** sayaç satırı: «KABUL n / REVİZYONLA n / RET n» + sebep dağılımı; bozuk satır çökertmez, sayılır ve görünür not düşer. **Yalnız ÖLÇER — hiçbir kapıyı, brifi, denetimi değiştirmez; kapı değildir, hükümsüz kapanış engellenmez (SICRAMA §5: ölçüm yapar, enjeksiyon yapmaz).** Ateşlemeyen kapı kuralı: avukat refleksle KABUL basmaya başlarsa sinyal ölür — başarı ölçütü kaç teslime gerçekten hüküm düştüğüdür; oran düşükse üstüne katman inşa edilmez.

## Anayasal süzgeç
Pipeline akışı yürütür; **her adımın çıktısı karar materyalidir, karar değildir.**
Kritik kavşaklarda nihai karar Av. Bayram Can Çapar'a aittir — pipeline onun yerine
karar vermez, kararı önüne getirir. Norm/içtihat her adımda resmî kaynaktan teyitlidir.

## Anayasal düstur — usul esasa üstündür
Usulün esasa takaddümü ailenin anayasal düsturudur: usulden düşen dosya esasa hiç giremez; süre, usul hukukunun parçası ve telafisiz tek hatadır. Bu hat düsturu şöyle uygular: **0. MANİFEST'ten sonra usul denetimi her esas adımının önündedir** (önce evrak eksiksiz görülür — usulü doğru kurmak da eksiksiz evrak gerektirir; sonra usul, esastan önce gelir) — 1. adımdaki süre flag'ine ek olarak, 4. adımda (oa-vakia) karşı tarafın TARİHLİ her işlemi `oa-sure --islem` denetimine beslenir; kaçırma tespiti çalışmaya net dille eklenir ve 8. YAZIM'da dilekçenin başına taşınır; 9. KONTROL **usul başlıklarıyla başlar** — usul temiz değilse esas denetimi sonucu kurtarmaz.

## Örnekleme ilkesi — konu sınırlaması yoktur (anayasal)
Bu parça TÜM Türk hukukunu kapsar. Metindeki kanun/konu/tip/örüntü sayımları kapsamı daraltmaz; düşünce metodunu gösteren ÖRNEKLEMDİR. Listede olmayan konu aynı metodla işlenir: en yakın örnek kıyasen + norm/içtihat resmî kaynaktan teyitle. Örneklem metodu iyi temsil etmiyorsa yalnız örneklem güncellenir — metod ve kapsam sabittir (günlüğe işlenir).

## Çaba standardı ve token (anayasal — güncellendi 2026-07)
Token/maliyet verimliliği artık ailenin HEDEFLERİNDEN biridir — ama **yalnız mekanik/temsil katmanında ve VERİ-KAYIPSIZ.** Kural tek cümle: **aynı bilgiyi ve aynı analiz derinliğini daha az token'la üret.** Tasarruf yalnız İSRAFTAN kesilir (metni görüntü olarak açmak, ham dosyayı her adımda yeniden okumak, bütünü yükleyip parçayı kullanmak, gereksiz tekrar); **muhakemede tasarruf EDİLMEZ** — doğrulama, araştırma, içtihat/mevzuat taraması, unsur denetimi ve çıktı kalitesi hız ya da token uğruna asla sığlaştırılmaz. Çaba ve derinlik işin karmaşıklığına göre yükseltilir, asla kısılmaz. Verimlilik ESAS katmanına dokunmaz; bu yüzden tasarruf ile kalite ÇATIŞMAZ (belirsizlikte sıra: önce kayıpsızlık + derinlik, sonra en ucuz temsil). **Model/efor kullanıcının tercihidir** — aile hangi model/efor seçilirse onunla çalışır; iş karmaşıklaştıkça daha yüksek efor daha derin analiz getirir ama bu dayatma değildir (tek kaynak: `ortak-avukat/references/anayasa.md` → Çaba/token standardı).

## Doğaçlama meşruiyeti (anayasal)
Doğaçlama/üretim yalnız Av. Bayram Can Çapar'ın sistemine ve lafzına göre yapılır. Format korunarak, halüsinasyonsuz yapılan her düşünce metodu meşrudur: muhakeme/kurgu/yaklaşım/üslup YÖNTEMDE serbestçe doğaçlanabilir (teşvik edilir); ama OLGUDA (künye, madde no, tarih, içtihat, mevzuat, veri) sıfır üretim — daima MCP/resmî kaynaktan teyit. Serbest olan düşünme biçimi, doğrulanan olgudur.

## Değişiklik Günlüğü
Tam günlük `references/degisiklik-gunlugu.md`'dedir (bağlam ekonomisi için ayrıldı — içerik aynen korunur; yeni kayıtlar oraya işlenir). Güncel sürüm: **v3.26**.

---
© 2026 Av. Bayram Can Çapar — Bu eserin tüm fikri mülkiyet, mali ve manevi hakları saklıdır (5846 sayılı FSEK). İzinsiz çoğaltma, dağıtma veya türev çalışma yasaktır.

## v0.5.8 — KAYNAK-BLOĞU KONVANSİYONU (P6+P7, graft deseni)

Her `_oa/cikti` ürününün İLK satırları kaynak-bloğudur (üretim anında yazılır):

    <!-- kaynaklar: metin/00-kunye.json@a1b2c3d4 · cikti/01-illiyet-graf.json@e5f6a7b8 -->
    <!-- besledigi: 08-CBS-dilekce -->
    <!-- uretim: 2026-08-12T10:00Z · oa-strateji -->

sha8 = kaynağın SHA-256 ilk 8 hanesi (`tazelik_denetim.py` üretir/denetler).
Amaç ikili: (a) taze oturum ürün ağını BAĞLARDAN gezer, dosyaları yeniden
okumaz (devir ekonomisi); (b) `oa-kontrol/scripts/tazelik_denetim.py --kok .`
kaynağı sonradan değişen ürünü BAYAT ilan eder — "delta geçişi gerek"
(advisory, bloklamaz; «kaynak-bloğu sha8'siz yazılan saha» dersinin otomasyonu).
`teslim_paketi.py` zincirinde (GÖREV 6, advisory) koşturulur; kapanışta elle
`tazelik_denetim.py --kok .` çağrılır (`pipeline_kayit.py` DURUM.md türetiminde
koşturMAZ). **Bloğu elle kurma (v0.5.8.4):**
satırı `oa-kontrol/scripts/kaynak_blogu.py --girdiler <yol...>` üretir —
sha'yı model değil script hesaplar; @sha8'siz blok tazelik denetimini fiilen
işlevsiz bırakır (saha bulgusu, v0.5.8.4).

## v0.5.8.4 — HOOK KATMANI (372 sahası dersleri: uyarı işlemiyor, otomasyon + iz gerek)

- **PreToolUse ELLE-UDF KAPISI (YENİ — ders 10-D):** `hooks.json`'a
  `PreToolUse(Write|Edit|Bash|PowerShell)` girdisi eklendi
  (`pipeline_kayit.py --hook-pretool`): araç girdisinde elle-UDF kurulum
  deseni (`zipfile`+`content.xml` veya `ZipFile(`+`.udf`) varsa ve kök bir
  DAVA klasörüyse **"ask" kararı** basılır — elle kurulan content.xml
  UYAP'ta açılmıyor; devam etmek avukatın kararıdır (BLOKLAMAZ; kod
  deposunda zipfile meşru iştir, kapı orada susar).
- **Teslim-disiplini hatırlatması genişledi:** defter AÇIKKEN de, mühürsüz
  teslim-sınıfı ürün varsa UserPromptSubmit enjeksiyonu mühür zincirini
  (udf_yaz → muhur_yaz → teslim_paketi) her turda hatırlatır (372: 23 uyarı /
  0 uygulama).
- **AĞ-İMPORT SAHA TARAMASI:** `_oa/araclar/` kopyalarında satır-başı ağ
  kütüphanesi importu taranır (YASAK-NÖBETÇİSİ'nin saha ayağı — Layer 0
  kopyada görünmez delinmesin); bulgu görünür uyarıdır, engel değildir.
- **HOOK OLAY İZİ:** hook gövdesi fiilen iş yaptığında (enjeksiyon/uyarı/ask)
  `pipeline-olaylar.jsonl`'e `{"tip":"hook"}` satırı düşer (araç-imzalı) —
  hook nöbeti artık defterde görünür (372 kanıtı: defterde hook olayı 0'dı).
- **Stop/SessionEnd OTOMATİK MÜHÜR:** mühürsüz teslim-sınıfı ürün varsa hook
  `muhur_yaz.py`'yi kendisi koşturur (post-hoc mühür üretim yolunu İDDİA
  EDEMEZ — `was_generated_by` bunu açıkça beyan eder; `--dogrula` ile teyit).

## v0.5.8.5 — HOOK KATMANI: klon tanıma + açılış envanteri + nabız + ELDEN

- **C1 — Dava-klasörü tanıma dış araçla indirilmiş UYAP klonlarını kapsar:** `_dosya_klasoru_mu`
  artık kökte `uyap-project.json` VEYA `evraklar/` dizini VEYA
  (`INDEX.md` ∧ `dava-analiz.md`) çifti görürse de dava klasörü sayar
  (INDEX.md TEK BAŞINA yetmez — her markdown deposu dava klasörü sanılmasın);
  UYAP evrak deseni `NNN_` → `NNN_/NNNN_` (yıl önekli adlar da sayılır).
  Saha ölümü buydu: UserPromptSubmit klon kökünde hiç ateşlemiyordu.
- **C4 — SessionStart açılış envanteri (`hook-acilis`):** oturum açılırken
  dava klasöründeyse kurulu script hattının envanteri (oa_ingest / tam_tur /
  oa_hafiza / teslim_paketi / dilekce_denetim / udf_yaz / muhur_yaz /
  kaynak_blogu / grafik_denetim / vakia_matris / gizlilik_tara) modelin
  bağlamına ENJEKTE edilir + "UDF üretimi HER ZAMAN udf_yaz.py üzerinden"
  hatırlatması. Çağrı beklemez — SKILL.md'nin "ancak çağrılırsa yüklenir"
  tuzağına düşmez. Dava-dışı klasörde sessiz; ASLA bloklamaz.
- **AÇILIŞ BAĞLAMI — süre nöbeti (2026-11-24; anayasa m.2):** `_oa` varsa açılış kancası
  envanterin ÖNÜNE süre nöbetini koyar: son günü geçmiş ya da bugün olan kayıtlar (bugün
  dolan en üstte) ve 7 gün içinde dolanlar tarihleriyle; defter okunamıyorsa "nöbet KÖR"
  uyarısı; acil kayıt yoksa tek satır ve nöbetin sınırı (yalnız deftere işlenmiş süreyi
  görür). Kaynak `sure_nobetci.nobet_ozeti` — komut satırıyla aynı ayrıştırma. Bu satırları
  gören model başka işe geçmeden önce avukata söyler. Nöbetçiyi elle koşma yükümü kalkmaz:
  tam liste ve çelişki denetimi yine `sure_nobetci.py --kok .` çıktısındadır.
- **SIKIŞTIRMA (2026-11-24; anayasa m.5):** bağlam sıkıştırılmadan önce `hook-sikistirma`
  (PreCompact) özete korunacakları söyler: avukatın talimat ve kararları, süreler, hattın
  yeri, teyitli / teyitsiz ayrımı, zaaflar, üretilen dosyalar; defter açıksa `sikistirma`
  olayı düşer. Sıkıştırmadan sonraki açılışta (SessionStart `source=compact`) model dosya
  durumunu özetten değil DİSKTEN kurmaya yönlendirilir (`_oa/DURUM.md`, `_oa/dosya.md`,
  son devir notu). Özetteki künye, tarih ve tutar teyit değildir.
- **C3 — HOOK NABZI (`.hook-son-iz.json`):** her kanca ateşlediğinde
  olay-başına ISO damga düşer ({prompt, pretool, postwrite, denetle, acilis});
  kapanış-sınıfı koşu, `prompt` damgası YOK/24 saatten ESKİ ise **ÖLÜ-PROMPT
  uyarısı** basar ("kanca sessizce ölür, kimse görmez" — üç saha ölümünün
  ortak deseni). Sessizlik artık "temiz" ile "ölü"yü ayırt ettirir.
- **C2 — Kök simetrisi:** `hook_prompt`/`hook_pretool` kök keşfini artık
  `hook_denetle` ile AYNI ortak keşiften yapar (stdin payload cwd/file_path +
  CLAUDE_PROJECT_DIR + süreç CWD'si); stdin payload'ı süreç başına BİR KEZ
  okunur.
- **C5 — ELDEN statüsü (yeni resmî durum):** SCRIPT'li parça UYGULANDI
  yazılırken kanıtta `_oa/` altı artefakt yolu YOKSA (ya da yol diskte yoksa)
  statü otomatik **ELDEN**'e düşer — iş yapılmış olabilir ama script
  artefaktı diskte KANITSIZDIR; UYGULANDI ile aynı kefeye konmaz, BLOKLANMAZ
  da. ~~ŞERHLİ geçişte düşürme yok~~ (v0.5.16/P1: düşürme artık şerhten
  BAĞIMSIZ — ELDEN + ŞERHLİ birlikte yazılır, bkz. ŞERH-KAPI). `--denetle`
  ELDEN kalemlerini TEK özet satıra indirir; DURUM.md `✋ ELDEN sayacı` ile
  ayrı sayar; ELDEN doğrudan da yazılabilir (dürüst beyan — kanıt yine
  zorunlu). `oa_metrik` ELDEN'i işlenmiş parça sayar (override oranı
  UYGULANDI+ELDEN üzerinden — şerhli ELDEN sayaçtan kaybolmaz).
- **B3 — Zincir-dışı UDF advisory doğrulaması:** hook-denetle, mühürsüz/bayat
  `.udf`'lerde `udf_yaz.udf_dogrula`'yı İN-PROCESS koşar (resmî okuyucu
  bacağı hariç) + pageFormat 4x42.52 kenar kontrolü; bulgular görünür satır +
  deftere `denetle-udf` olayı. Zinciri atlayarak üretilen UDF artık en geç
  kapanışta görünür — advisory, ASLA bloklamaz.
- **A4.8b — RED-makbuz görünür satırı:** `teslim-makbuz-RED.json` diskte
  durduğu sürece hook-denetle her koşuda "son teslim denemesi REDDEDİLMİŞ —
  sebep giderilmeden teslim edilemez" satırını basar; RED sessizce
  eskiyemez.
- **B5 — Mühür bayatlık taraması:** teslim-sınıfı üründe `.prov.json` sha'sı
  güncel dosyayla uyuşmuyorsa kayıt BAYAT işaretlenir ve otomatik mühür
  `was_derived_from=eski-sha` ile TAZELER (zincir kopmaz); ürün `sign.sgn`
  taşıyorsa BAYAT SAYILMAZ — yalnız bilgi satırı basılır, otomatik tazeleme
  YAPILMAZ (karar teslim_paketi/muhur_yaz kuralına bırakılır; istisna
  defterine `dogrulama-toleransi` izi düşer).
- **oa_metrik — RED-makbuz sayacı:** `teslim-makbuz-RED.json` dosyasının
  varlığı `[6]` override bölümünde ayrı sayaçtır (`red_makbuz`) — dosya
  bozuk JSON olsa bile varlık kanıttır, parse etmeden sayılır (eski sayaç
  yalnız `teslim-makbuz.json`a baktığından sahada yanlış "RED: 0"
  basıyordu).
