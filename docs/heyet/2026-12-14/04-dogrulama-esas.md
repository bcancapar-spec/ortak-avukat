# Şart kapanışı doğrulaması — ESAS üyesi — 2026-12-14 (fark `a3b4da4..4623f8f`)

**Dal** `guncelleme/0.6.0-promptlar` · **HEAD** `4623f8f` · **Fark** iki commit: `b6264a3` (E-3 onarımı: uyarı listesi
kancanın bağlam tavanına göre kurulur) ve `4623f8f` (GÜVENLİK G-1 onarımı: Layer 0 plaka muafiyeti daraldı). İlk
raporum: [02-esas.md](02-esas.md) (HEAD `a3b4da4`). Bu belge bütünün yeniden denetimi değildir; yalnız iki farkın esas
yönünden doğrulamasıdır. Orkestranın "kapandı" beyanı beyan sayıldı; ölçüldü ve çürütülmeye çalışıldı. m.7: kişi,
müvekkil, dosya numarası, mutlak yol yok. Ağ yok; dış araç çağrılmadı; yalnız sentetik veri.

## 1. Düzenek

- Geçici worktree `heyet-esas-dogrulama` (depo kökü dışında, `--detach 4623f8f`); `py` (Python 3.14.8);
  `PYTHONUTF8=1 OA_TEST_UDF_YAZICI=0`; `-p no:cacheprovider`; iş bitince `git worktree remove --force` ile kaldırıldı.
- Hedefli kapı (iki farkın dokunduğu işlevleri anan test dosyaları + `test_sayi_ve_kapsam_siniri_yok`,
  `test_okunmayan_evrak_ve_son_denetim`, `test_layer0_hukuki_metin`, `test_v0514_vitrin`, `test_eklenti_vitrini`;
  `-n 3 -m "not perf"`): `602 passed in 21.42s`. `OA-SUIT-SAYISI` 4919 = 4884 + 6 + 29; vitrin kapısı (b35) geçti.
- Karşılaştırma sürümleri depo dışına `git show` ile alındı: `pipeline_kayit.py` (`a3b4da4`), `oa_hafiza.py`
  (`de38cdb` ve `b6264a3`). Tam süit koşturulmadı (usul üyesinin alanı); orkestranın süit sayıları ölçülmedi.

## 2. E-3 — ŞART KAPANDI

Onarım: `plugins/ortak-avukat/skills/oa-pipeline/scripts/pipeline_kayit.py:5404` (`KANCA_BAGLAM_TAVANI = 10000`),
`:5432-5482` (`_son_denetim_hatirlatmasi(kok, butce)`), `:6694` ve `:6753-6756` (`hook_prompt`: blok yerinde kalır,
metni en sonda, öbür bloklardan ve ayraçlardan artan payla kurulur).

Ölçüm (ilk rapordaki kendi kurgum; uyarı satırı 240 karakter, künyede gizli katman işareti; gerçek kanca yolu):

| Uyarı | Önce (`a3b4da4`): bağlam / güvenlik bloğu başı | Sonra (`4623f8f`): bağlam / güvenlik bloğu başı | Adıyla taşınan | "SIĞMADI" beyanı |
|---|---|---|---|---|
| 5 | 2.190 / 1.730 | 2.190 / 1.730 | 5 | yok |
| 20 | 5.866 / 5.406 | 5.866 / 5.406 | 20 | yok |
| 38 | 10.276 / 9.816 | 9.927 / 9.467 | 36 | +2 |
| 40 | 10.766 / 10.306 | 9.927 / 9.467 | 36 | +4 |
| 60 | 15.666 / 15.206 | 9.928 / 9.468 | 36 | +24 |
| 200 | ölçülmedi | 9.930 / 9.470 | 36 | +164 |
| 1000 | ölçülmedi | 9.931 / 9.471 | 36 | +964 |

- Sekiz kurgunun sekizinde bağlam tavanın içinde; güvenlik bloğu ("UYGULANMAZ" cümlesi dahil) tavanın içinde;
  "adıyla taşınan + SIĞMADI beyanı = toplam"; taşınanlar listenin ilk kalemleri (sıra korunuyor); blok sırası
  değişmedi (son denetim, güvenlik bloğundan önce).
- **Sayı sınırı geri gelmedi:** 60 karakterlik uyarılarda 100 uyarının 100'ü adıyla taşındı (bağlam 7.467); 140
  uyarıda 136'sı taşındı ve kapanış satırı kalanını söyledi.
- **Pay verilmeden çıktı aynı:** eski (`a3b4da4`) ve yeni işlev 16 kurguda (iz yok, boş, 1/3/5/40/200 uyarı, eski
  `ilk` şeması, sayı listeden büyük, liste olmayan değer, bozuk JSON, Türkçe ve simge, sayısal öğe) bayt bayt aynı:
  16/16. Orkestranın "12 kurgu" beyanı kendi kurgularımla doğrulandı.
- **Pay sözleşmesi:** başlık ve kapanışın sığdığı her payda blok payı aşmadı (ölçülen aralıkta 0 aşım); pay tam
  uzunluğa eşitken çıktı tam; bir eksikken "SIĞMADI" satırı var.
- **Beyan edilen sınırlar doğru:** negatif payda blok yalnız başlık ve kapanışla basılıyor (348 karakter); o durumda
  toplam tavanı aşar. Tavan değeri platformda ölçülmedi. Açılış kancası bu onarımın kapsamında değil.

İlk rapordaki önerim blokların yerini değiştirmekti; orkestra sırayı koruyup payı hesapladı. Sonuç aynı korumayı
veriyor ve sıra kilidi bozulmuyor; itirazım yok.

## 3. G-1 onarımının esas yönü — "ölçülen yanlış alarm geri gelmedi" beyanı DOĞRU; iki YENİ yanlış alarm sınıfı ve kalan bir kaçış var

Onarım: `plugins/ortak-avukat/skills/oa-pipeline/scripts/oa_hafiza.py:780` (`_HUKUKI_KISALTMALAR`), `:887`
(`_HUKUKI_ONCUL_DUZ` üç sınıf), `:895` (`_ARAC_SOZCUGU_DUZ_RE`), `:900` (`_plaka_hukuki_baglamda_mi`).

Ölçüm: 71 meşru hukuki sorgu kurgusu üç sürümde yan yana koşturuldu (`de38cdb`: Layer 0 daraltmasından önce;
`b6264a3`: G-1 onarımından önce; `4623f8f`: sonra). Kurgu, avukatın gerçek yazım biçimlerini ve sınır hâllerini
bilerek karıştırır; saha sıklığını ölçmez.

- **Geri gelmeyen (38 kurgu temiz):** 2026-12-01'de ölçülen biçim ("TBK 23 TBK 100") ve çekirdek biçimler onarımdan
  önce de sonra da temiz: kanun maddesi dizileri (kısaltma + sayı + kısaltma + sayı), "madde / m / md" öncüllü
  diziler, "Yargıtay / Danıştay / BAM / BİM + daire kısaltması + yıl/esas", Türkçe karaktersiz yazım, tamamı büyük
  harf, noktalı yazım ("17. HD", "TBK m. 49" — desen hiç eşleşmez), "aracılık", "taşıtan", "aracılığıyla".
- **Onarımdan önce de alarm veren (13 kurgu; G-1 kaynaklı değil):** öncülsüz "17 HD 2019/1234"; "Yargıtay
  (Kapatılan) 17 HD …"; iyelik ekli merci; "Danıştay 13 D 2020/123"; "BİM 10 İDD …"; listede olmayan kısaltmalar
  ("KTK", "SMK", "KVK", "SPK").
- **G-1 ile YENİ alarm veren (20 kurgu), iki sınıf:**
  1. Öncül gündelik hukuk sözcüğü (12): "karar / kararı / emsal karar / sayılı 17 HD 2019/1234", "Yargıtay Kararı
     17 HD …", "(İstanbul) Bölge Adliye Mahkemesi 12 HD 2021/456", "Hukuk Dairesi 17 HD …", "Mahkemesi 12 CD …",
     "6098 sayılı Kanun 49 TBK 51", "Borçlar Kanunu 49 TBK 51".
  2. Eşleşmenin hemen ardında taşıt ya da plaka sözcüğü (8): "Yargıtay 17 HD 2019 araç değer kaybı", "İstanbul BAM
     40 HD 2022 araç değer kaybı tazminatı", "TBK 49 TBK 51 araç işleteninin sorumluluğu", "TBK 49 TBK 55 aracın
     değer kaybı", "Yargıtay 17 HD 2016 plaka tescil kaydı", "TCK 22 TCK 85 otomobil kazası taksir", "Yargıtay 12 CD
     2020 kamyon sürücüsü taksir", "TTK 18 TTK 20 aracı kurum komisyonu". Esas numarası kuyruğu ("2019/1234") araya
     girerse alarm yok ("Yargıtay 17 HD 2019/1234 trafik kazası araç değer kaybı" temiz).

Tartı: iki sınıf da gizlilik kapısının güvenli yönündedir (yanlış alarm, sızıntı değil) ve noktasız yazımda doğar;
beceri metinleri daire atfını noktalı yazar (73 noktalı, 0 noktasız "NN HD YYYY"). İkinci sınıf ise trafik kazası
ve taksir dosyalarının doğal sorgu biçimidir; plaka ağının en çok gerektiği dosya türü de budur. Bedelin yolu
ölçülmüştür: 2026-12-01'de yanlış alarm, modelde bilinçli geçiş bayrağını alışkanlığa çevirdi (kayıt: 14 adresin 10'u
onaylı geçişle). Ret iletisi de bayrağı doğrudan önerir, yeniden yazımı göstermez. Yeni biçimlerin sahadaki sıklığı
ölçülmedi. Bu nedenle bulgu E-9'dur (UYARI).

**Çürütme denemesi — kalan kaçış (E-10):** onarımdan sonra da gerçek plaka biçimi iki yoldan aklanıyor. (a) Üç
sınıfın içinde iki GÜNDELİK sözcük var: "ay" (Anayasa kısaltması; aynı zamanda takvim ayı) ve "madde" (aynı zamanda
"uyuşturucu madde"). Öncül küçük harfle de sayılıyor. (b) Taşıt sözcüğü kuralı yalnız HEMEN sonraki sözcüğe
bakıyor; "sayılı araç", "numaralı araç", "nolu araç" doğal plaka yazımlarıdır ve kuralın dışında kalır. Ölçüm (11
doğal cümle kurgusu, plaka harfleri kısaltmayla çakışan): onarımdan sonra 9'u temiz çıktı — örnek: "geçen ay 34 HD
1234 sayılı araç ile kaza", "uyuşturucu madde 34 HD 1234 sayılı araçta ele geçirildi", "ilk ay 35 BK 4567 numaralı
araç". Aynı 11 cümlenin 11'i Layer 0 daraltmasından önceki sürümde (`de38cdb`) plaka bulgusu veriyordu. İlk
kurgu kümesindeki 13 gerçek plaka biçiminin 8'i yakalandı, 5'i temiz çıktı ("Yargıtay 34 HD 1234", "madde 06 AY 4321",
"TBK 34 HD 1234 sayılı araç", "HD 34 HD 1234 çarpışma", "Yargıtay 34 HD 1234 sayılı aracın"). `CHANGELOG.md:317-319`
sınırı "ardında sözcük olmayan" dizi diye yazıyor; ölçülen davranış bundan geniştir (ardında taşıt OLMAYAN sözcük de
muafiyeti korur). Kaçış, plaka harf grubunun bir kısaltmayla çakışmasını ister; bu yüzden dardır, ama sıfır değildir.

## 4. Yeni bulgular

### E-9 · UYARI · G-1 daraltması iki sınıf meşru sorguda yeni yanlış alarm üretiyor; ret iletisi geçiş bayrağını öneriyor

- **Yer:** `plugins/ortak-avukat/skills/oa-pipeline/scripts/oa_hafiza.py:887`, `:895-908` (kural); `:1414-1416` (ret
  iletisi: "Bilinçli geçiş için --sorgu-onayli kullanın"); `CHANGELOG.md:314-321` (sınırlar yalnız "aracı kurum"u
  sayıyor).
- **Kanıt:** §3 (71 kurgunun 20'si; 12 öncül sınıfı, 8 taşıt sözcüğü sınıfı). Saha sıklığı ölçülmedi.
- **Müvekkile etkisi:** sırrın sızması (m.10), dolaylı: yanlış alarm çoğalırsa model geçiş bayrağını alışkanlık
  yapar ve gerçek plaka aynı bayrakla geçer. Doğrudan kayıp yok; yön güvenli.
- **Önerilen onarım (kümeyi genişletmeden):** (1) bulgu plaka deseniyse ve harf grubu kısaltmaysa ret iletisi önce
  yeniden yazımı söylesin ("daire ve madde atfını noktalı yaz: 17. HD, TBK m. 49"), bayrağı sonra; (2)
  `CHANGELOG.md` sınır cümlesine iki sınıf yazılsın; (3) kurulu kopyaya alındıktan sonraki ilk trafik konulu dosyada
  plaka kaynaklı "LAYER0-ONAYLI GEÇİŞ" izleri sayılsın. Daire kısaltması + "yıl/esas" kuyruğunun yapısal olarak
  plaka sayılmaması bir seçenektir; sızıntı yönü GÜVENLİK üyesince tartılmalıdır.

### E-10 · UYARI · G-1 onarımından sonra gerçek plaka iki gündelik öncülle ("ay", "madde") ve bitişik olmayan taşıt sözcüğüyle hâlâ aklanıyor

- **Yer:** `plugins/ortak-avukat/skills/oa-pipeline/scripts/oa_hafiza.py:780-785` ("ay" kısaltma kümesinde), `:887`
  ("madde" öncül kümesinde), `:900-908` (öncül büyük/küçük harf ayırmıyor; taşıt sözcüğü yalnız hemen sonraki
  sözcükte aranıyor); `CHANGELOG.md:317-319` (sınır cümlesi davranıştan dar).
- **Kanıt:** §3 çürütme denemesi (11 doğal cümlenin 9'u temiz; aynı cümlelerin 11'i `de38cdb`de bulgu). Commit
  iletisi "gündelik hukuk sözcüğü gerçek plakayı aklayamaz" diyor; "ay" ve "madde" için bu ölçümle örtüşmüyor.
- **Müvekkile etkisi:** sırrın sızması (m.10): plaka teyit kaydının sorgu yüzeyinden dış araca gidebilir. Koşul
  dardır (plaka harf grubu bir kanun ya da daire kısaltmasıyla çakışmalı). Kurulu kopya bugün onarımdan önceki GENİŞ
  muafiyeti taşıyor (worktree listesinde commit'i `d1e2d7a`; dosyalarına dokunulmadı); bu fark oraya alınırsa durum iyileşir, kötüleşmez. Ortak ataya göre ise bu dar sınıfta
  gevşeme sürüyor.
- **Önerilen onarım (yanlış alarm bedeli düşük iki daraltma):** (1) kısaltma sınıfındaki öncül yalnız BÜYÜK HARFLE
  yazılmışsa sayılsın ("AY 36 HMK 27" geçer, "geçen ay 34 HD …" geçmez); (2) taşıt kuralı "sayılı", "numaralı",
  "nolu" köprü sözcüklerini atlayıp sonraki sözcüğe baksın; (3) "madde" öncülü için karar GÜVENLİK ve avukatındır
  ("uyuşturucu madde" ile "madde 23" yapısal olarak ayrışmıyor); sınır cümlesi ölçüme göre düzeltilsin. Önce kırmızı
  test. G-1'in kapanıp kapanmadığını GÜVENLİK üyesi söyler; bu bulgu ona iletilmelidir.

### E-11 · NOT · pay Python karakteriyle hesaplanıyor; platformun tavan birimi ölçülmedi

- **Yer:** `pipeline_kayit.py:6753-6754` (`len(p)` toplamı).
- **Kanıt:** gerçekçi yoğunlukta (Türkçe uyarı, satır başına iki simge, 80 uyarı) bağlam 9.828 karakter = 9.909
  UTF-16 birimi = 10.962 UTF-8 baytı. Uç kurguda (satırlar tümüyle simge) 9.928 karakter = 17.921 UTF-16 birimi;
  güvenlik bloğu 17.460. birimde başlıyor.
- **Müvekkile etkisi:** gizli tuzak (m.11), yalnız platform tavanı karakterden başka bir birimle sayıyorsa.
  Karakter sayıyorsa etki yok.
- **Önerilen onarım:** pay UTF-16 birimiyle hesaplansın ya da küçük bir emniyet payı bırakılsın; platform birimi
  ölçülünce kayda geçsin.

### E-12 · NOT · paylı kurulum uyarı sayısının karesiyle büyüyor (usul üyesine veri)

- **Yer:** `pipeline_kayit.py:5477-5481` (her adımda blok baştan kuruluyor).
- **Kanıt (süreç içi, ortanca 5, makine yüklü):** 300 uyarıda 1,70 ms; 1000 uyarıda 15,39 ms; 3000 uyarıda
  345,14 ms. Paysız çağrı 3000 uyarıda 2,25 ms. Sahada ölçülen uyarı sayısı 4 ve 5'tir.
- **Müvekkile etkisi:** yok; sıcak yol süresi.
- **Önerilen onarım:** birikimli uzunlukla tek geçiş; öncelik düşük.

## 5. Güncel öneri ve kalan şartlar

**ŞARTLI PUSH** (değişmedi). ESAS yönünden BLOKLAYICI yok.

- **Push'tan ÖNCE kalan şart (esas):** yok.
- **Kurulu (canlı) kopyaya almadan ÖNCE kalan şart (esas):** yok. E-3 kapandı; `a3b4da4` + `b6264a3` + `4623f8f`
  birlikte alınabilir.
- **Push'tan sonra olabilir; `main`'e birleştirmeden ÖNCE zorunlu:** E-1 (ret sonrası geçerli kalan dış gönderim
  izni) ve E-2 (vitrinde "katı engel" anlatımı). Bu iki commit ikisine de dokunmadı. Çalışma ağacında E-2'ye
  yönelik commit'lenmemiş değişiklik görüldü (`README.md`, `SOZLUK.md`, `plugins/ortak-avukat/README.md`); bu
  doğrulamanın kapsamında değildir, denetlenmedi; commit'lenip doğrulanana kadar E-2 açıktır.
- **Push'tan sonra olabilir; `main`'e birleştirmeden ÖNCE zorunlu (yeni):** E-10 (kalan plaka kaçışı). Kurulu
  kopyaya alma bu hâliyle bugünkü canlı duruma göre iyileştirmedir; E-10 onu engellemez.
- **Push'tan sonra olabilir:** E-9 (ret iletisi ve sınır cümlesi; ilk trafik konulu dosyada izleme) ve NOT'lar
  (E-4 … E-8, E-11, E-12).

Bu öneri usul ve güvenlik üyelerinin kararından bağımsızdır. G-1'in kapanışını GÜVENLİK üyesi söyler; E-10 verisi
onun ölçütüyle BLOKLAYICI sayılırsa karar PUSH ETME'ye döner.

## 6. Doğrulanamayanlar

- Platformun bağlam tavanını fiilen uygulaması ve birimi (karakter, UTF-16 birimi ya da bayt).
- Yeni yanlış alarm biçimlerinin sahadaki sıklığı; modelin ret karşısında yeniden yazımı mı bayrağı mı seçtiği.
- Orkestranın tam süit, mutasyon ve 3.105 kurguluk plaka sayıları (koşturmadım).
- Öbür blokların tek başına tavanı aştığı kurgu (beyan edilen sınır; ayrıca kurulmadı, negatif pay işlev düzeyinde
  ölçüldü).
