# Heyet raporu — USUL üyesi (depo sözleşmesi, kapılar, kayıt) · 2026-12-14

**Dal:** `guncelleme/0.6.0-promptlar` · **HEAD:** `a3b4da4` · **Taban:** `origin/main` = `7fff41d` · **Ortak ata:** `ceffae2` ·
**Kapsam:** `origin/main..HEAD` = 11 commit (`git rev-list --count`); `git diff --stat origin/main...HEAD` →
`135 files changed, 18289 insertions(+), 498 deletions(-)` · **Push:** yok; yerel ref'lerde aynı adlı uzak dal yok, izleme
kurulmamış. **Karar anlamı:** PUSH / ŞARTLI PUSH / PUSH ETME = dalın aynı adlı YENİ uzak dala gönderilmesi. `main`'e
birleştirme bu koşumun konusu değildir.
**Niteliği:** bu dal için İLK koşum. İlk sekiz commit (`3342911` … `d1e2d7a`) daha önce heyet görmedi; on birinin tamamı
ölçüldü.
**Ölçüm ortamı:** Windows · `py -3.14` (Python 3.14.8; makinede başka yorumlayıcı yok) · pytest 9.1.1 + pytest-xdist ·
ruff 0.17.0 · `PYTHONUTF8=1 OA_TEST_UDF_YAZICI=0` · her pytest çağrısı `-p no:cacheprovider` · Tesseract kurulu (`tur` dil
paketiyle). Makine paylaşımlıydı (iki heyet üyesi daha aynı anda koşuyordu): süre ölçümlerine hüküm bağlanmadı.
**Yöntem:** kapılar `git worktree add --detach … HEAD` ile açılan geçici worktree'de koşuldu (`git status --short` boş).
Ara commit ölçümleri için on iki commit `git archive` ile depo dışındaki geçici dizinlere dışa aktarıldı (salt okunur git
işlemi; worktree değil). Kuru birleştirme `git merge-tree` ile, nesneler depo dışındaki geçici bir nesne dizinine yazılarak
yapıldı (depoya nesne yazılmadı). Ana çalışma ağacında yalnız bu rapor yazıldı. Ağa çıkılmadı. Alt ajan raporu VERİ olarak
okundu. Rapora kişi adı, müvekkil, dosya numarası, e-posta ve mutlak yerel yol yazılmadı.

## 1. Kapsam ve yöntem

### 1.1 Commit'ler (`git log --oneline origin/main..HEAD`; `git show --stat`)

| # | Commit | Tarih | Konu | `--stat` |
|---|---|---|---|---|
| 1 | `3342911` | 2026-11-24 | Süre defteri veri kaybı, ekli daire adı, alıntı sadakati motoru, büro yazım şekli | 29 dosya +2792/−60 |
| 2 | `239b1f1` | 2026-11-24 | Açılışta süre nöbeti, sıkıştırma kancası, ceza süreleri (katalog 50 → 63) | 29 dosya +1230/−61 |
| 3 | `218a6b3` | 2026-11-25 | Beş desenin devşirilmesi (m.0): yedi yeni motor, kurgusal dava provası | 52 dosya +7927/−21 |
| 4 | `021b91d` | 2026-11-25 | Alım tamlığı, sayım kimlikle, bayat künye kapısı, denetim uyarısı modele | 21 dosya +1456/−97 |
| 5 | `98a61c8` | 2026-11-27 | Gelen UDF evrakı «makbuzsuz üretim» sayılmaz | 7 dosya +119/−6 |
| 6 | `de38cdb` | 2026-12-01 | İlliyet grafında zincir derinliği ve sessiz boşluk | 17 dosya +516/−36 |
| 7 | `cbc6ed4` | 2026-12-01 | İlk canlı testte ölçülen dokuz kusur | 25 dosya +1454/−76 |
| 8 | `d1e2d7a` | 2026-12-05 | Dış gönderim onayı (avukat kararı değişikliği) | 18 dosya +1245/−31 |
| 9 | `9b263c4` | 2026-12-14 | Teslim makbuzu testinin kurgu düzeltmesi | 1 dosya +8/−1 |
| 10 | `1078bfb` | 2026-12-14 | Dilekçede açılı tırnak yasağı | 13 dosya +425/−24 |
| 11 | `a3b4da4` | 2026-12-14 | Sayı ve kapsam sınırı yok | 19 dosya +1193/−161 |

Birleştirme commit'i yok. Commit'siz iş: §5.

### 1.2 Koşulan kapılar (geçici worktree, HEAD `a3b4da4`)

| Kapı | Komut | Son satır |
|---|---|---|
| Tam süit (paralel, CI ayarı) | `PYTHONUTF8=1 OA_TEST_UDF_YAZICI=0 py -3.14 -m pytest tests -q -n auto -m "not perf" -p no:cacheprovider` | `4871 passed, 12 skipped in 134.19s (0:02:14)` · exit 0 |
| Zamanlama (seri, süitten sonra) | `… -m pytest tests -q -m perf -p no:xdist -p no:cacheprovider` | `1 passed, 4883 deselected in 7.31s` · exit 0 |
| Toplanan test | `… -m pytest tests --collect-only -q -p no:cacheprovider` | `4884 tests collected` = `tests/README.md:3` `OA-SUIT-SAYISI: 4884` (4871 + 12 + 1) |
| Aile yapı denetimi | `py -3.14 plugins/ortak-avukat/skills/oa-usta/scripts/aile_dogrula.py plugins/ortak-avukat/skills` | `Denetlenen parça: 20` · `AİLE YAPI DENETİMİ TEMİZ.` · exit 0 |
| Kaynak hijyeni | `py -3.14 -m ruff check .` | `All checks passed!` · exit 0 |
| Vitrin künyesi | `py -3.14 tools/satir_sayaci.py --yaz` (yalnız geçici worktree'de) | `güncel: README.md` · `güncel: plugins/ortak-avukat/README.md`; ardından `git status --short` boş |
| Künye ölçümü | `py -3.14 tools/satir_sayaci.py --json` | eklenti kodu 53 dosya / 57.239 satır · test 235 / 71.787 · araç 6 / 1.757 · beceri metni 97 / 13.879 · kural ve veri 6 / 1.138 · toplam 397 / 145.800 · test 4884 — `README.md:22` ve `plugins/ortak-avukat/README.md:7` (57.000+ · 71.000+ · 1.700+ · 13.000+ · 1.100+ · 145.000+ · 4.884) ile uyumlu |
| Kurulu eklenti | `py -3.14 tools/hook_doktor.py --kurulu` (salt okur) | `SONUÇ: TÜM MEKANİK KONTROLLER GEÇTİ ✓`; 7 olay kayıtlı, 7'si `exit 0`; sürüm mutabakatı 0.6.0 (bkz. N-1) |
| Sıcak yol yapısal kapı | `py -3.14 tools/hook_olc.py --gercekci --tekrar 3 --import-dokumu` | `--hook-prompt: ağır modül YOK ✓ (102 import izlendi)` · `--hook-denetle: ağır modül YOK ✓ (102 import izlendi)` |
| OCR bacağı (yerel Tesseract) | `… -m pytest tests/test_oa_ingest_ocr_nobetci.py tests/test_v0518_ocr.py -q -rs` | `34 passed, 1 skipped` |

12 atlama görünür ve ortam gerekçelidir (`-rs` ile ilgili beş dosyada ölçüldü): 11'i udf-cli oturumu yok
(`test_teslim_makbuz` ×2, `test_teslim_paketi` ×2, `test_udf_yaz` ×6, `test_udf_metin` ×1), 1'i saha referansı tanımsız
(`test_oa_ingest_ocr_nobetci`). Önceki koşumlardaki 12 ile aynı küme. Kırmızı: 0. Diff'te yeni atlama işareti tek:
`tests/test_ps1_kodlama.py:47` `skipif` (Windows PowerShell yoksa; gerekçe yazılı; bu makinede `3 passed`). `xfail`,
`pytest.skip(` eklenmemiş.

### 1.3 Ara commit ölçümü (on iki dışa aktarım dizini; CI ayarı)

Her commit için: `OA-SUIT-SAYISI` işaretçisi, `--collect-only` toplamı ve
`tests/test_teslim_makbuz.py::test_teslim_sonrasi_taslak_degisince_sha_uyumsuz_denetle_engeller`.

| Commit | İşaretçi | Toplanan | Makbuz testi |
|---|---|---|---|
| `ceffae2` (ata) | 3970 | 3970 | `1 passed` |
| `3342911` | 4147 | 4147 | `1 passed` |
| `239b1f1` | 4211 | 4211 | `1 passed` |
| `218a6b3` | 4617 | 4617 | `1 passed` |
| `021b91d` | 4665 | 4665 | **`1 failed`** |
| `98a61c8` | 4668 | 4668 | **`1 failed`** |
| `de38cdb` | 4682 | 4682 | **`1 failed`** |
| `cbc6ed4` | 4782 | 4782 | **`1 failed`** |
| `d1e2d7a` | 4837 | 4837 | **`1 failed`** |
| `9b263c4` | 4837 | 4837 | `1 passed` |
| `1078bfb` | 4853 | 4853 | `1 passed` |
| `a3b4da4` | 4884 | 4884 | `1 passed` |

İşaretçi on iki commit'in on ikisinde gerçek toplamayla birebir (önceki koşumun "yığılı dalda işaretçi her commit'te eşit"
dersi tutulmuş). Makbuz testi beş commit'te CI ayarıyla kırmızı: bkz. U-3.

### 1.4 "Önce kırmızı" izi — yeniden üretim

Yöntem: her commit'in EKLEDİĞİ test dosyaları, ebeveyn commit'in dışa aktarım dizinine kopyalanıp koşuldu (ebeveyn motor),
sonra commit'in kendi dizininde koşuldu.

| Commit | Yeni test dosyası | Ebeveyn motorla | Kendi motoruyla |
|---|---|---|---|
| `3342911` | 6 | `144 failed, 33 passed` | `2 failed, 175 passed` (iki kırmızı yapay: `test_ps1_kodlama` `git ls-files` ister, dışa aktarım dizini git deposu değil) |
| `239b1f1` | 3 | `60 failed, 4 passed` | `64 passed` |
| `218a6b3` | 9 | `392 failed, 5 passed, 9 errors` | `406 passed` |
| `021b91d` | 3 | `37 failed, 11 passed` | `48 passed` |
| `98a61c8` | 0 (mevcut dosyaya 3 test) | `2 failed, 15 passed` | `17 passed` |
| `de38cdb` | 1 | `9 failed, 1 passed` | `10 passed` |
| `cbc6ed4` | 6 | `51 failed, 49 passed` | `100 passed` |
| `d1e2d7a` | 2 | `40 failed, 11 passed` | `51 passed` |
| `9b263c4` | 0 | — (kurgu düzeltmesi; §1.3) | — |
| `1078bfb` | 1 | `13 failed` | `13 passed` |
| `a3b4da4` | 1 | `27 failed, 4 passed` | `31 passed` |

Yeni 32 test dosyasının 32'sinde `NEDEN VAR` başlığı var (`grep -c`). On bir commit iletisinin dokuzunda başlıkta
"(önce kırmızı test)" yazıyor; `218a6b3`'te iz gövdede ("kırmızı testle onarıldı"), `9b263c4`'te "(kurgu düzeltmesi)".
Yedi yeni motorun yedisi en az bir testte anılıyor (`KAPSAM_DEFTERI` boş, `tests/test_v0514_vitrin.py:237`; süit yeşil).

### 1.5 Değiştirilen eski kilitler (`git diff --diff-filter=M --numstat origin/main...HEAD -- tests`: 20 test dosyası +299/−45; ayrıca `tests/README.md` işaretçi satırı)

| Eski kilit | Yeni sözleşme | Yazılı iz |
|---|---|---|
| `test_devir_zorlayici.py::test_hat_ACIKSA_sessiz_kalir`, `test_v0584_hook_katmani.py::…temiz_durumda_sessiz`, `test_v059_faz_a.py::test_a4_bos_defter_dizini_sessiz_kalir` | Boş `_oa/defter` dizini "hat açık" sayılmaz; kanca hat kaydının açılmadığını söyler | Üç docstring'de "2026-12-01 — BİLİNÇLİ SÖZLEŞME DEĞİŞİKLİĞİ" + eski ad; `CHANGELOG.md:185-187` |
| `test_v0518_teslim_layer0.py::test_onay_bayragi_yok_kati_engel` | Onaylı yol bayrağı var, tek başına yetmez (`:312`) | Docstring'de iki avukat kararının tarihi; `CHANGELOG.md:225-227` |
| `test_v059_saf_semasi.py::…_uyarilir_exit0` | Kanonik dışı kategori şema hatası (çıkış 3) | Modül başlığı ve docstring; `CHANGELOG.md:119` eki |
| `test_v0518_sure.py` `cmk_` rejim eşitliği | Teyitsiz ceza süresi temkinli kayıt ise "diğer okuma" CMK m.331 olmak zorunda | Satır içi tarihli açıklama |
| `test_v0518_zincir_capraz.py` `_dosya_bul` | `_dosyalari_bul` (tüm adaylar) | Docstring "2026-12-14" |
| `test_teslim_makbuzu_dogrulugu.py` `SON_DENETIM_ILK` | Sayılan her uyarı taşınır | Satır içi "2026-12-14 (avukat talimatı)" |
| `test_alinti_kur.py::test_ic_tirnak…BASKA_tirnakla_sarilir` | Düz çift tırnak, iç tırnak tek tırnak | Yeni ad; CHANGELOG `:241` eki |
| `test_hook_doktor.py`, `test_hook_komutlari.py`, `test_hook_sarmalayici.py` (6 olay) | 7 olay (PreCompact) | Satır içi "2026-11-24" |
| `test_pipeline_kayit.py`, `test_v0585_hook_dirilis.py`, `test_v0586_surum_kilidi.py`, `test_v059_faz_a.py`, `test_v0518_dilekce_udf_surum.py` fikstürleri | Künye diskteki evrakı taşır; belge okunur | Satır içi tarihli açıklama; `CHANGELOG.md:289` |
| `test_teslim_makbuz.py` taslak yeri | `_oa/cikti` | Satır içi `NEDEN`; değişiklik günlüğünde YOK (U-3) |

Silinen her `assert` tarihli bir sözleşme değişikliğine bağlı ve yerinde yeni sözleşmenin `assert`'i var. Üç "çıktı boş"
kilidi "belirli uyarı parçaları basılmaz" kilidine dönüştü (gerekçe: açık hatta zincir özeti akar; tam sessizlik dava
klasörü olmayan kökte kilitli kalır, `test_dava_klasoru_degilse_sessiz_kalir`). Atlanan, kapatılan ya da karantinaya
alınan test yok.

### 1.6 Kayıt disiplini

| Kayıt | Durum |
|---|---|
| CHANGELOG | İki "Sürümsüz" bölümü: `:48` (2026-11-25; ekleri 11-26/27, 12-01 ×3, 12-08, 12-14 ×2) ve `:306` (2026-11-24). On bir commit'in onu kayıtlı; `9b263c4` kayıtsız (U-3) |
| Parça günlükleri | Motoru değişen her parçanın `references/degisiklik-gunlugu.md` dosyası aynı commit'te güncellenmiş (commit başına `git show --stat` ile eşlendi); oa-pipeline günlüğü `:287-295` dokuz tarihli satır |
| STATUS | **Hiç dokunulmadı** (U-1) |
| YOL-HARITASI | Yalnız ilk üç commit'te (`:60-70`, 2026-11-24 turu) |
| DEVŞİRME kaydı (m.0) | `docs/DEVSIRME-2026-11-24.md`: dört yol kıyası `:11-24`, desen başına anayasa uyumu, bağımsız karşı görüş turu `:104-130`; kod kopyası yok, yeni bağımlılık yok (`requirements.txt`, `pyproject.toml` diff'i boş) |
| PERFORMANS-STATUS | Dokunulmadı (N-2) |
| OA-SUIT-SAYISI | Tek kaynak; 12/12 commit'te birebir (§1.3) |
| Sürüm damgaları | `plugin.json:3`, `marketplace.json:13`, `pyproject.toml:3`, `STATUS.md:3`, `YOL-HARITASI.md:8`, `README.md:18`, `plugins/ortak-avukat/README.md:3`, `OA_SURUM` (`pipeline_kayit.py:172`, `teslim_paketi.py:1245`) → 0.6.0; sürüm değişmedi, tutarlı |
| Vitrin sayıları | Script sayıları `git ls-files` ile birebir (oa-gizlilik 2, oa-vakia 5, oa-sozlesme 3, oa-kontrol 11, oa-pipeline 11); süre kataloğu `sure_kurallari.json` `kurallar` = 63; `hooks.json` 7 olay |
| Anayasa iki nüsha | `diff <(tail -n +6 ANAYASA.md) …/references/anayasa.md` boş |
| Kanca sarmalayıcısı | `run-hook.cmd` değişmedi; yürütülebilir satırda `\|\|` yok; `hooks.json` farkı yalnız PreCompact girdisi |
| MCP ilanı | `.mcp.json` yok; iki manifestte `mcpServers` 0 |
| Metin hijyeni (eklenen 18.289 satır) | Mutlak yerel yol 0; görünmez karakter yalnız `tools/pc_hizlandir.ps1` başındaki UTF-8 imi (bilinçli, `test_ps1_kodlama` ile kilitli); e-posta deseni iki kurgusal adres |
| Belgeler Türkçe | Yeni ve değişen metin dosyaları Türkçe |
| Heyet klasörü | `ajan-raporlari/` 2 dosya: görünmez karakter 0 · mutlak yol 0 · e-posta 0 · kırık bağlantı 0 |

### 1.7 Alt ajan raporunun ağaçta doğrulanması ([ajan-raporlari/orkestra-oturumu.md](ajan-raporlari/orkestra-oturumu.md))

| İddia | Ölçüm | Sonuç |
|---|---|---|
| 11 commit; 135 dosya +18289/−498; ata `ceffae2`; taban `7fff41d` | `git rev-list --count`, `git diff --stat`, `git merge-base` | doğru |
| `origin/main`'de bu dalda olmayan beş commit | `git log --oneline HEAD..origin/main` → 5 | doğru |
| Kuru birleştirmede dört çatışma dosyası | `git merge-tree --write-tree --name-only HEAD origin/main` → `CHANGELOG.md`, `README.md`, `plugins/ortak-avukat/README.md`, `tests/README.md` | doğru |
| `9b263c4`: 1 dosya +8/−1; dört commit yeşil, beş commit kırmızı; dosya `25 passed, 2 skipped` | §1.3; `tests/test_teslim_makbuz.py` → `25 passed, 2 skipped` | doğru |
| `1078bfb`: 13 dosya +425/−24; 13 + 3 test; 4837 → 4853; `--json` şema 2 | `--stat`; `def test_` 19 → 22; işaretçi; testte `surum == 2` | doğru |
| `a3b4da4`: 19 dosya +1193/−161; `SON_DENETIM_ILK` silindi; `_dosyalari_bul`; yinelenebilir `--graf/--vakia/--kiyas`; önbellek şeması 2; `kiyaslar` listesi; 31 test; 4853 → 4884 | `git grep` (sabit yalnız açıklamada); `capraz_denetim.py:242`, `:583-585`; `pipeline_kayit.py:3803` (ebeveynde 1); `kiyas_denetim.py:314`; §1.4 | doğru |
| HEAD kapıları: `4871 passed, 12 skipped`; zamanlama `1 passed`; ruff, aile, künye | §1.2 | doğru (ölçüldü) |
| Gerçek yazıcıyla `4882 passed, 1 skipped` | koşulmadı (ağ yasağı); 4882 + 1 + 1 = 4884 | aritmetik tutarlı; ölçülmedi |
| 14 + 6 bozma denemesi | yinelenmedi; ebeveyn motorla 27/31 kırmızı (§1.4) | dolaylı |
| Kanca süreleri ve iş sayımı | bkz. N-2 | hüküm bağlanmadı |
| Beş izlenmeyen belge | `git status --short` | doğru |

Rapor ile ağaç arasında ayrışma bulunmadı. Ayrışan sayılar commit iletileri ve CHANGELOG arasındadır (N-4).

## 2. Bulgular

### 2.1 BLOKLAYICI

Yok.

### 2.2 UYARI

**U-1 · UYARI · `STATUS.md` on bir commit'in hiçbirini taşımıyor — `STATUS.md:3`; `YOL-HARITASI.md:60-70`.**
- Kanıt: `grep -c '2026-11\|2026-12' STATUS.md` → 0; `git log -1 --format=%h\ %ad --date=short -- STATUS.md` →
  `d2c5fbe 2026-10-17`; başlık satırı "Tarih: 2026-10-16". YOL-HARITASI yalnız 2026-11-24 turunu taşıyor; sonraki sekiz
  commit'in açık kalemleri yalnız CHANGELOG'da (`:111`, `:150`, `:196-200`, `:297`).
- Müvekkile etkisi: ürün davranışı yok. STATUS "o anki gerçek durum" dosyasıdır (`STATUS.md:126-128`); sonraki oturum ve
  ajanlar dalı 2026-10-16 durumunda sanır. Canlı testte ölçülüp açık bırakılan kalemler görünür listede değil; açık kalem
  unutulursa sahada yeniden karşılaşılır.
- Onarım: tek kayıt commit'i (kod yok). STATUS'a tarihli not: on bir commit, HEAD ölçümü (4871 · 12 · 0; toplanan 4884),
  bu koşum, açık kalemler. YOL-HARITASI'na sonraki sekiz commit'in açık kalemleri.
- Zaman: **push'tan ÖNCE** (protokol m.4 kayıt commit'iyle birlikte).

**U-2 · UYARI · Vitrin ve sözlük, değişen Layer 0 kararını taşımıyor — `README.md:198-204`, `:1048-1051`, `:1321-1323`; `plugins/ortak-avukat/README.md:539-542`, `:667-669`; `SOZLUK.md:369-374`.**
- Kanıt: `README.md:1049` ve `plugins/ortak-avukat/README.md:540-541` "müvekkil verisi bulunursa teslim durur, onay
  bayrağı yoktur"; `SOZLUK.md:372` "durur — onay bayrağı yoktur"; `README.md:1321-1322` "Kişisel veri taşıyan metin bu
  araca gönderilmez". Karşısında: `CHANGELOG.md:202-205` (avukat 2026-10-05 kararını değiştirdi: onaylı yol),
  `teslim_paketi.py --dis-gonderim-onayi`, `tests/test_v0518_teslim_layer0.py:312`. `git show --stat d1e2d7a -- README.md
  plugins/ortak-avukat/README.md` → dosya başına 1 satır (yalnız künye); `SOZLUK.md` bu dalda hiç değişmedi; üç dosyada
  `dis-gonderim-onayi` araması 0. Beceri metinleri güncel (`oa-gizlilik/SKILL.md:66`, `oa-kontrol/SKILL.md:32`).
- Müvekkile etkisi: anayasa m.10 beyanı. Depo herkese açık; vitrin "onay yolu yok" diyor, ürün avukat onayıyla müvekkil
  metnini dış araca gönderiyor. Vitrine göre karar veren meslektaş yanlış bilgilenir. Sessiz gönderim yok: izin penceresi
  açılır.
- Onarım: üç dosyada metin (kod yok; lafız avukat onayıyla): "bayraksız koşuda katı engel; onaylı yol yalnız izin
  penceresindeki avukat onayıyla, sürüme bağlı, tek kullanımlık". Bu lafzı kilitleyen test yok (`git grep` → tests altında
  yalnız docstring anmaları). Sonra `satir_sayaci.py --yaz`, bağlantı ve metin hijyeni testleri.
- Zaman: **push'tan ÖNCE** (aynı kayıt commit'i; gerekçe: gönderilen dal herkese açık olacak).

**U-3 · UYARI · CI ayarıyla kapı beş commit boyunca kırmızıydı; onarım test kurgusunda ve kayıtsız — `tests/test_teslim_makbuz.py:212-220`; `pipeline_kayit.py:1242-1275`.**
- Kanıt: §1.3 — `021b91d`, `98a61c8`, `de38cdb`, `cbc6ed4`, `d1e2d7a` CI ayarında `1 failed`. Aynı beş commit'in
  iletileri "0 kırmızı" diyor (ölçüm gerçek yazıcıylaydı; `tests/test_sayim_mutabakati_kimlik.py:196-199` docstring'i ilk
  kırmızının o gün gerçek yazıcılı koşuda görüldüğünü söylüyor). `9b263c4` yalnız test dosyasını değiştirdi (+8/−1);
  `grep -n -i "9b263c4\|kurgu düzeltmesi\|sha_uyumsuz" CHANGELOG.md` → 0; parça günlüklerinde 0. Kural
  (`tests/README.md:156-160`): test değişikliğinin gerekçesi docstring'e ve değişiklik günlüğüne yazılır; gerekçe testte
  var, günlükte yok. Açık davranış sorusu (`--udf-yok` ile kökte bırakılan taslak "künyede olmayan evrak" sayılıp adım
  kaydını durduruyor) yalnız commit iletisinde ve henüz commit'lenmemiş ajan raporunda.
- Müvekkile etkisi: udf-cli oturumu olmayan meslektaşın yolu tam bu ayardır. Kökte bıraktığı taslak hattı durdurur; kapı
  iletisi çıkış yolunu söyler (mühürle ya da `_oa/cikti` altına al). İstenen davranış olup olmadığı karara bağlanmadı.
  Bu uçtan uca senaryoyu (kökte taslak, `--udf-yok`, ardından `--isle`) iki yönde de kilitleyen test görülmedi
  (`git grep "KÜNYE BAYAT" -- tests` → iki dosya; ikisi de başka senaryo). Depo yönünden: `git bisect` beş commit'te CI
  ayarıyla kırmızı görür.
- Onarım: (a) CHANGELOG ve oa-pipeline günlüğüne `9b263c4` satırı ve "beş ara commit CI ayarında 1 kırmızı" notu;
  (b) açık davranış sorusu STATUS açık kalemlerine; (c) süreç: commit öncesi tam süit CI ayarıyla da koşulur (tek satır,
  `tests/README.md` ya da `CLAUDE.md`; avukat kararı).
- Zaman: (a) ve (b) **push'tan ÖNCE** (aynı kayıt commit'i); (c) **push'tan sonra olabilir**.

**U-4 · UYARI · Bu push CI'yi tetiklemez; altı bacaklı matris on bir commit için hiç koşmadı — `.github/workflows/ci.yml:35-43`.**
- Kanıt: tetikler `push: branches: [main, master]`, `tags: ['v*']`, `pull_request`. Hedef yeni dal, PR açılmayacak → 0 CI
  işi. Yerel ölçüm yalnız Windows / Python 3.14. İlk üç commit iletisi 3.12'yi de beyan ediyor; sonraki sekizi yalnız
  3.14. Dal hiç push edilmediği için bu on bir commit'te Ubuntu bacağı hiç koşmadı.
- Müvekkile etkisi: doğrudan yok. Linux kolu (dosya kilidi, sarmalayıcı, yol ayracı) ve 3.12/3.13 bu değişiklik kümesinde
  ölçülmedi; `tests/README.md:23` "CI yeşermeden sürüm etiketi atılamaz".
- Onarım: `main`'e birleştirme ya da etiketten önce PR (taslak PR yeter) ile altı bacak + yapı + OCR + lint.
- Zaman: **push'tan sonra olabilir**; birleştirme ve etiketten ÖNCE zorunlu.

### 2.3 NOT

**N-1 · NOT · `hook_doktor --kurulu` HEAD'i değil `d1e2d7a` içeriğini ölçtü.** Kurulu eklenti önbelleği ile dışa aktarım
dizinleri karşılaştırıldı (`diff -rq`, satır sonu ve `__pycache__` hariç): `d1e2d7a` ile fark 0; `a3b4da4` ile 17 dosya
(`pipeline_kayit.py`, `capraz_denetim.py`, `kiyas_denetim.py`, `motor_koprusu.py`, `alinti_kur.py`, `dilekce_denetim.py`
ve metinler). Sürüm damgası 0.6.0 kaldığı için araç bunu ayırt edemez. Push sonrası "yerel eklentiyle eşle" adımının
doğrulaması içerik karşılaştırmasıyla yapılmalı; ardından `python -m compileall` (CLAUDE.md değişmez 6).

**N-2 · NOT · Sürüm defteri tablosu yok; sıcak yol dosyası yoğun değişti — `docs/PERFORMANS-STATUS.md` (diff'te yok).**
`pipeline_kayit.py` bu dalda +961/−129 satır değişti (`git diff --numstat`); yeni PreCompact kancası geldi. Kural "her sürümden ÖNCE" tablodur
(CLAUDE.md "SÜRÜM DEFTERİ KURALI"); sürüm kesilmediği için bugün ihlal yok. Yapısal kapı yeşil (§1.2). Paylaşımlı
makinede, aynı araç sürümüyle, `compileall` sonrası sıra `ceffae2` / `a3b4da4` / `a3b4da4` / `ceffae2` ortancaları (ms):
hook-prompt 87,4 / 90,2 / 88,7 / 97,6 · hook-pretool 82,2 / 92,0 / 81,9 / 82,8 · hook-postwrite 138,0 / 145,7 / 139,5 /
134,8 · hook-denetle 135,1 / 135,2 / 141,8 / 159,9 · hook-acilis 83,7 / 85,0 / 91,4 / 99,2. Tutarlı bir yavaşlama
görülmedi; makine yüklüydü, hüküm bağlanmadı. Zaman: sürüm ya da birleştirmeden önce sessiz makinede tablo.

**N-3 · NOT · Ölçüm aracı yeni kancayı ölçmüyor — `tools/hook_olc.py:79`.** `MODLAR` beş kip taşıyor; `hook-sikistirma`
yok. Kanca seyrek ateşlenir (bağlam sıkıştırması); etki küçük. Onarım: kipin eklenmesi (sonraki dokunuşta).

**N-4 · NOT · Elle yazılmış dört sayı ağaçla ya da birbiriyle ayrışıyor.**
(a) `CHANGELOG.md:189` "tam süit 4778 geçti … (toplanan 4782)"; `cbc6ed4` iletisi "4779 geçti"; 4779 + 2 + 1 = 4782.
(b) `pipeline_kayit.py:2129` ve `tests/test_kilitli_yazim.py:5` "üç" geçici dosya artığı; `CHANGELOG.md:165` ve `cbc6ed4`
iletisi "on". (c) `cbc6ed4`: "onarımdan önce 50'si kırmızı"; yeniden üretim 51 (§1.4). (d) `98a61c8`: "üçü de önce
kırmızı"; ebeveyn commit'e karşı ikisi kırmızı, üçüncüsü commit'lenmemiş ara onarıma karşı yazılmış bekçi
(`CHANGELOG.md:105`). Ürün etkisi yok. Onarım: (a) ve (b) kayıt commit'inde tek kaynağa çekilir.

**N-5 · NOT · `--baslat` var olan olay defterini sıfırlıyor — `pipeline_kayit.py:2223` (kapsam dışı; `origin/main`'de de aynı).**
CLAUDE.md "append-only olay defteri" yasak bölgesiyle gerilim taşır. Bu dalın değişikliği değildir; canlı testte ölçülmüş
ve `CHANGELOG.md:200`'de "açık kalan (karar avukatta)" diye yazılmıştır. Yeni "OLAY DEFTERİ AÇILMAMIŞ" iletisi
`--baslat` önerisini yalnız hat kaydı yokken basar: durum görünümü varsa ya da defter `baslat` satırıyla başlıyorsa
susar; açıklama bu riski adıyla anıyor (`pipeline_kayit.py:5883-5886`). Açık kalem STATUS'ta görünür olmalı (U-1).

**N-6 · NOT · `d1e2d7a` kendi şartını yazıyor: "Karşı görüş turu ve heyet yapılmadı — push'tan önce gerekir."** Heyet bu
koşumdur. Ayrı bir karşı görüş turu kaydı ağaçta yok. KARAR'da GÜVENLİK raporunun bu şartı karşılayıp karşılamadığı açık
yazılmalı; karşılamıyorsa şart push'tan ÖNCE'dir.

**N-7 · NOT · Yerel `.claude/agents/` dizini yok.** Heyet tanımlarının yerel kopyası kurulmamış (README adımı:
`cp docs/heyet/ajanlar/*.md .claude/agents/`); üye genel ajan olarak çağrıldı, tanım `docs/heyet/ajanlar/` altından okunup
aynen uygulandı. Etki yok.

**N-8 · NOT · Dal `main`'den ayrışık.** `origin/main` beş commit önde (yeni bir parça ve sınama kurgusu); kuru
birleştirmede dört çatışma dosyası (§1.7). Birleştirmede künye, OA-SUIT-SAYISI ve parça sayıları yeniden türetilir; ayrı
koşum ister.

## 3. Karar önerisi

**ŞARTLI PUSH** (anlam: aynı adlı yeni uzak dala gönderim). BLOKLAYICI yok. HEAD'in temiz kopyasında kapılar yeşil
(4871 · 12 · 0; zamanlama 1; toplanan 4884 = işaretçi; aile TEMİZ; ruff temiz; künye güncel ve `--json` ile uyumlu; sıcak
yolda ağır modül yok). "Önce kırmızı" on commit'te yeniden üretildi. İşaretçi on iki commit'te gerçek toplamaya eşit.
Değiştirilen eski kilitlerin gerekçesi yazılı; atlanan test yok. Sürüm damgaları 0.6.0'da tutarlı. Alt ajan raporu ağaçla
uyumlu. Dört UYARI kayıt ve süreç sınıfıdır; ürün kodu değişikliği istemez.

Şartlar:

1. **push'tan ÖNCE** — tek kayıt commit'i (kod yok; protokol m.4 ile birlikte): U-1 (STATUS notu, YOL-HARITASI açık
   kalemleri), U-3 (a) ve (b) (`9b263c4` kaydı, ara commit notu, açık davranış sorusu), N-4 (a) ve (b), heyet raporları ve
   KARAR, CHANGELOG'a koşum satırı. Kapılar: bağlantı, metin hijyeni, `b38`, `b35`, `satir_sayaci.py --yaz`.
2. **push'tan ÖNCE** — U-2: vitrin ve sözlükte Layer 0 lafzı (üç dosya; lafız avukat onayıyla). Aynı kayıt commit'ine
   girebilir.
3. **push'tan ÖNCE** — N-6: `d1e2d7a`'nın karşı görüş şartının GÜVENLİK raporuyla karşılandığı KARAR'da açık yazılır;
   karşılanmıyorsa tur yapılır.
4. **push'tan sonra olabilir** — U-4: `main`'e birleştirme ya da etiketten önce PR ile altı bacaklı CI. Birleştirme ve
   etiketten ÖNCE zorunlu.
5. **push'tan sonra olabilir** — U-3 (c): "commit öncesi süit CI ayarıyla da koşulur" kuralı (avukat kararı).
6. **push'tan sonra olabilir** — N-1: yerel eklenti eşitlemesi içerik karşılaştırması ve `compileall` ile doğrulanır.
7. **push'tan sonra olabilir** — N-2, N-3: sürüm ya da birleştirmeden önce sessiz makinede sürüm defteri tablosu; ölçüm
   aracına yeni kip.

## 4. Doğrulanamayanlar

- Gerçek UDF yazıcısıyla süit koşulmadı (udf-cli yoklaması ağ ister; ağ yasağı). 11 test görünür gerekçeyle atlandı;
  "4882 passed, 1 skipped" beyanı ölçülmedi. Saha referansı tanımsız: 1 atlama.
- Linux ve Python 3.12/3.13: ölçülmedi (U-4).
- Canlı oturum davranışı (kanca metinlerinin modele ulaşması, izin penceresi, sıkıştırma kancası, yeni kapıların sahada
  görünmesi): ölçülmedi.
- Bozma (mutasyon) denemeleri yinelenmedi; yerine ebeveyn motorla yeniden üretim yapıldı (§1.4).
- Kanca süreleri paylaşımlı makinede alındı; mutlak sayılar güvenilmez, hüküm bağlanmadı. İkinci Stop çağrısının iş
  sayımı (cProfile) yinelenmedi.
- Ara commit'lerde tam süit koşulmadı; yalnız toplama, tek test ve yeni test dosyaları. Dışa aktarım dizinleri git deposu
  olmadığından `git` isteyen testler orada ölçülemez (§1.4'teki iki yapay kırmızı).
- Ana çalışma ağacında süit koşulmadı; izlenmeyen belgelerin oradaki koşuya etkisi ölçülmedi.
- Uzak deponun durumu (uzak dalın yokluğu) yalnız yerel ref'lerden okundu.
- Hukuki içerik (ceza süreleri, katılma ve kanun yolu, kurgusal dosya) ve gizlilik akışı (izin defteri, kanca kuralları,
  maskeleme) bu raporun alanı değildir; ESAS ve GÜVENLİK üyelerinin raporlarına bırakıldı.
- Geçici worktree ve dışa aktarım dizinleri koşum sonunda kaldırıldı.

## 5. Commit'lenmemiş işler (karar dışı; içerikleri denetlenmedi)

`git status --short` (ana ağaç, başlangıç ve bitiş aynı):

- `docs/ISTEM-DENETIMI-2026-12-12.md` — karar dışı, bekliyor.
- `docs/SAHA-RAPORU-2026-12-07.md`, `docs/SAHA-RAPORU-2026-12-07.pdf` — karar dışı, bekliyor.
- `docs/TEK-CAGRI-AILE-PLANI-2026-12-07.md`, `docs/TEK-CAGRI-AILE-PLANI-2026-12-07.pdf` — karar dışı, bekliyor.
- `docs/heyet/2026-12-14/` — bu koşumun girdileri (`ajan-raporlari/` iki dosya; hijyen §1.6) ve üye raporları. Protokol
  m.4: raporlar ve KARAR dala commit'lenir (şart 1).

Beş belge orkestra oturumunun ürünüdür (ajan raporu beyanı); depoya alınıp alınmayacağı avukatın ayrı kararıdır.
İzlenen dosyalarda commit'siz değişiklik yok.

KARAR ÖNERİSİ: ŞARTLI PUSH · BLOKLAYICI 0 · UYARI 4 · NOT 8
