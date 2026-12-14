# -*- coding: utf-8 -*-
"""SAYI VE KAPSAM SINIRI YOK — iddia ve savunmayı daraltan üç yapı kaldırıldı.

NEDEN VAR (2026-12-14, avukat talimatı): depo taramasında (146 dosya, 70.697
satır) betiklerde iddia ve savunmayı üçe ya da teke indiren üç yapı ölçüldü:

  1. Sonraki tura yalnız İLK ÜÇ denetim uyarısı adıyla taşınıyordu
     (`SON_DENETIM_ILK = 3`; kalanı «+N uyarı daha»). İki gerçek dosyada 4 ve 5
     uyarının üçü modele ulaşıyordu.
  2. Çapraz denetim halka başına yalnız İLK dosyayı okuyordu (`_dosya_bul`).
     Kurguda iki kıyas dosyasından ikincisi kopuk olduğu hâlde sonuç «kopuk
     yok», çıkış 0 idi.
  3. Kıyas motoru dosya başına TEK kıyas kuruyordu; bağımsız ikinci iddia ya da
     savunmanın denetlenebileceği bir biçim yoktu.

Avukat kararı: üçü de koddan TAMAMEN kaldırılır. Bu dosya o kararın kilididir —
her test, yapı geri gelirse kırmızı yanar. Fikstürler sentetiktir (dava verisi
yok). Tekil şemanın davranışı DEĞİŞMEDİ; onu mevcut testler kilitler
(test_kiyas_denetim, test_capraz_denetim, test_v0519_capraz_onbellek).
"""
import importlib.util
import json
import os
import pathlib
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILLS = REPO / "plugins" / "ortak-avukat" / "skills"
KIYAS = SKILLS / "oa-kiyas" / "scripts" / "kiyas_denetim.py"
CAPRAZ = SKILLS / "oa-pipeline" / "scripts" / "capraz_denetim.py"
PIPELINE = SKILLS / "oa-pipeline" / "scripts" / "pipeline_kayit.py"
KOPRU = SKILLS / "oa-pipeline" / "scripts" / "motor_koprusu.py"


def _yukle(ad, yol):
    spec = importlib.util.spec_from_file_location(ad, yol)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def pk():
    return _yukle("pk_sayi_kapsam_siniri_yok", PIPELINE)


@pytest.fixture(scope="module")
def cd():
    return _yukle("cd_sayi_kapsam_siniri_yok", CAPRAZ)


def _cli(script, *args, cwd=None):
    ortam = dict(os.environ)
    ortam["PYTHONIOENCODING"] = "utf-8"
    cp = subprocess.run([sys.executable, str(script)] + [str(a) for a in args],
                        capture_output=True, text=True, encoding="utf-8", errors="replace",
                        cwd=str(cwd) if cwd else None, env=ortam)
    return cp.returncode, (cp.stdout or "") + (cp.stderr or "")


def _tipler(kopuk):
    return {k["tip"] for k in kopuk}


# Sentetik üçlü: graf ve vakıa temiz; kıyasın biri temiz, biri kasıtlı kopuk.
GRAF = {"dugumler": [{"id": "delil-1", "tip": "delil", "ad": "Sözleşme örneği"}],
        "kenarlar": [{"dayanak_delil": ["delil-1"]}]}
VAKIA = {"iddialar": [{"id": "iddia-1", "metin": "Taraflar sözleşme imzaladı"}],
         "olaylar": [{"olgu": "Taraflar sözleşme imzaladı", "belge": "Sözleşme örneği",
                      "ispat_durumu": "belgeli"}]}
KIYAS_TEMIZ = {"buyuk_onerme": {"unsurlar": [{"id": "unsur-1"}]},
               "kucuk_onerme": {"vakialar": [{"metin": "Taraflar sözleşme imzaladı",
                                               "karsilar": ["unsur-1"],
                                               "dayanak_delil": ["delil-1"]}]}}
KIYAS_KOPUK = {"buyuk_onerme": {"unsurlar": [{"id": "unsur-1"}]},
               "kucuk_onerme": {"vakialar": [{"metin": "Taraflar hiç görüşmedi",
                                               "karsilar": ["unsur-99"],
                                               "dayanak_delil": ["delil-XYZ"]}]}}
KIYAS_KOPUK_TIPLERI = {"KIYAS_VAKIA_VAKIADA_YOK", "KIYAS_DELIL_BILINMIYOR", "KIYAS_UNSUR_YOK"}


def _kok(tmp_path, defter=True):
    kok = tmp_path / "dava"
    (kok / "_oa" / "cikti").mkdir(parents=True)
    if defter:
        (kok / "_oa" / "defter").mkdir(parents=True)
    return kok


def _yaz(kok, ad, veri):
    yol = kok / "_oa" / "cikti" / ad
    yol.write_text(json.dumps(veri, ensure_ascii=False), encoding="utf-8")
    return yol


# ═══════════ 1. Sonraki tura TÜM denetim uyarıları adıyla taşınır ════════════

DENETIM_CIKTISI = """\
TESLİM ENGELİ — boşluklu tur teslim edilemez:
  ✗ adım 10 (KAPANIŞ) / oa-usta: statü YOK (sessiz atlama?)
  ✗ TESLİM MAKBUZU: teslim-makbuz.json'daki taslak SONRADAN DEĞİŞTİRİLMİŞ (sha uyumsuz) — kurgu.md
UYARILAR:
  ⚠ BİRİNCİ uyarı (sentetik)
  ⚠ İKİNCİ uyarı (sentetik)
  ⚠ ÜÇÜNCÜ uyarı (sentetik)
  ⚠ DÖRDÜNCÜ uyarı (sentetik)
  ⚠ BEŞİNCİ uyarı (sentetik)
  ⚠ ALTINCI uyarı (sentetik)
"""
ALTI_UYARI = ("BİRİNCİ", "İKİNCİ", "ÜÇÜNCÜ", "DÖRDÜNCÜ", "BEŞİNCİ", "ALTINCI")


def test_uc_uyari_sabiti_KALDIRILDI(pk):
    assert not hasattr(pk, "SON_DENETIM_ILK"), "ilk üç uyarı sınırı geri gelmiş"


def test_son_denetim_ozeti_TUM_uyarilari_tasir(pk):
    ozet = pk._son_denetim_ozeti(DENETIM_CIKTISI)
    assert ozet["sayi"] == 7
    assert len(ozet["uyarilar"]) == 7, "sayılan her uyarı adıyla taşınmalı"
    assert ozet["uyarilar"][0].startswith("TESLİM MAKBUZU")          # makbuz satırı yine ilk
    for ad in ALTI_UYARI:
        assert any(u.startswith(ad) for u in ozet["uyarilar"]), ad


def _iz_yaz(pk, kok, ozet):
    iz = pathlib.Path(pk._hook_son_iz_yolu(str(kok / "_oa" / "defter")))
    iz.write_text(json.dumps({"son_denetim": ozet}, ensure_ascii=False), encoding="utf-8")


def test_hatirlatma_her_uyariyi_adiyla_yazar_ARTI_N_demez(pk, tmp_path):
    kok = _kok(tmp_path)
    _iz_yaz(pk, kok, pk._son_denetim_ozeti(DENETIM_CIKTISI))
    blok = pk._son_denetim_hatirlatmasi(str(kok))
    assert blok and "SON DENETİM UYARILARI (7" in blok
    for ad in ALTI_UYARI:
        assert ad + " uyarı" in blok, f"{ad} uyarı modele ulaşmıyor:\n{blok}"
    assert "uyarı daha" not in blok, "uyarılar sayıya indirgenmemeli"
    assert "DURUM.md" in blok


def test_eski_iz_dosyasi_okunur_ve_eksigini_SOYLER(pk, tmp_path):
    """Güncellemeden önce yazılmış iz dosyası (`ilk`: üç satır) bir sonraki denetime
    kadar diskte durur; okunur ve taşınmayan uyarı sayısı sessiz kalmaz."""
    kok = _kok(tmp_path)
    _iz_yaz(pk, kok, {"sayi": 5, "ilk": ["a uyarısı", "b uyarısı", "c uyarısı"]})
    blok = pk._son_denetim_hatirlatmasi(str(kok))
    assert "a uyarısı" in blok and "c uyarısı" in blok
    assert "+2 uyarı daha" in blok


# ── Bağlam tavanı (2026-12-14, heyet ESAS E-3) ────────────────────────────────
# NEDEN VAR: uyarı listesi sınırsızlaşınca kullanıcı turu kancasının bağlamı da
# sınırsızlaştı. Kancanın bağlam tavanı 10.000 karakterdir; aşan kısım modele
# gösterilmez. Liste, BELGE GÜVENLİK KAPISI bloğunun ÖNÜNDE durduğu için çok uyarılı
# dosyada gizli talimat uyarısı tavanın dışına düşüyordu (ölçüm: 38 uyarıda toplam
# 10.276 karakter). Sayı sınırı GERİ GELMEZ: tavana sığan her uyarı adıyla taşınır;
# sığmayan olursa kaç uyarının sığmadığı ve nereden okunacağı AÇIKÇA yazılır.

BAGLAM_TAVANI = 10000


def _cok_uyarili_kok(pk, tmp_path, adet, uzunluk):
    """Hat açık, künyede gizli katman işareti var, iz dosyasında `adet` uyarı."""
    kok = _kok(tmp_path)
    (kok / "_oa" / "metin").mkdir(parents=True)
    (kok / "_oa" / "metin" / "00-kunye.json").write_text(json.dumps(
        {"belge_guvenlik": {"surum": "1.0", "bulgu": 1, "uyari": 0, "denetlenemez": 0},
         "toplam_evrak": 0, "kayitlar": []}, ensure_ascii=False), encoding="utf-8")
    uyarilar = [("SENTETIK-%03d " % i).ljust(uzunluk, "x") for i in range(1, adet + 1)]
    _iz_yaz(pk, kok, {"sayi": adet, "uyarilar": uyarilar})
    return kok


def _prompt_baglami(kok):
    """Gerçek kanca yolu (`--hook-prompt`, alt süreç): modele giden additionalContext."""
    cp = subprocess.run([sys.executable, str(PIPELINE), "--hook-prompt", "--kok", str(kok)],
                        capture_output=True, text=True, encoding="utf-8", errors="replace",
                        cwd=str(kok), env=dict(os.environ, PYTHONIOENCODING="utf-8",
                                               PYTHONDONTWRITEBYTECODE="1"))
    assert cp.returncode == 0, cp.stderr
    return json.loads(cp.stdout.strip())["hookSpecificOutput"]["additionalContext"]


def test_cok_uyarida_guvenlik_blogu_BAGLAM_TAVANININ_ICINDE_kalir(pk, tmp_path):
    ek = _prompt_baglami(_cok_uyarili_kok(pk, tmp_path, adet=60, uzunluk=230))
    assert len(ek) <= BAGLAM_TAVANI, f"bağlam {len(ek)} karakter: tavanı aşan kısım modele gösterilmez"
    gorunen = ek[:BAGLAM_TAVANI]
    assert "BELGE GÜVENLİK KAPISI (B-22)" in gorunen and "UYGULANMAZ" in gorunen, \
        "gizli talimat uyarısı uzun uyarı listesi yüzünden tavanın dışına düşmemeli"


def test_tavana_sigmayan_uyari_SESSIZCE_dusmez(pk, tmp_path):
    ek = _prompt_baglami(_cok_uyarili_kok(pk, tmp_path, adet=60, uzunluk=230))
    assert "SON DENETİM UYARILARI (60" in ek, "başlık gerçek uyarı sayısını söylemeli"
    tasinan = ek.count("⚠ SENTETIK-")
    assert "SENTETIK-001" in ek and 0 < tasinan < 60
    satir = next((s for s in ek.splitlines() if "SIĞMADI" in s), None)
    assert satir, "sığmayan uyarı sayısı açıkça yazılmalı:\n" + ek[-600:]
    assert "+%d uyarı" % (60 - tasinan) in satir, satir
    assert "_oa/DURUM.md" in satir and "--denetle" in satir, "nereden okunacağı söylenmeli"


def test_tavana_sigan_listede_HER_uyari_tasinir(pk, tmp_path):
    """Sayı sınırı yok: 30 uyarı (eski sınırın on katı) gerçek kanca yolunda adıyla taşınır."""
    ek = _prompt_baglami(_cok_uyarili_kok(pk, tmp_path, adet=30, uzunluk=100))
    assert len(ek) <= BAGLAM_TAVANI
    assert ek.count("⚠ SENTETIK-") == 30 and "SIĞMADI" not in ek
    assert "BELGE GÜVENLİK KAPISI (B-22)" in ek
    assert ek.index("SON DENETİM UYARILARI") < ek.index("BELGE GÜVENLİK KAPISI"), \
        "blokların sırası değişmemeli (liste yerinde kalır, yalnız payı hesaplanır)"


def test_hatirlatma_islevinin_KENDI_sayi_siniri_yok(pk, tmp_path):
    """Kısıt yalnız kancanın fiziksel tavanından doğar; bütçe verilmeden çağrılan işlev
    kaç uyarı varsa hepsini yazar."""
    kok = _cok_uyarili_kok(pk, tmp_path, adet=60, uzunluk=230)
    blok = pk._son_denetim_hatirlatmasi(str(kok))
    assert blok.count("⚠ SENTETIK-") == 60 and "SIĞMADI" not in blok
    assert pk.KANCA_BAGLAM_TAVANI == BAGLAM_TAVANI


def test_hatirlatma_verilen_payi_HIC_ASMAZ(pk, tmp_path):
    """Pay sözleşmesi karakter karakter: başlık ve kapanışın sığdığı her payda blok payı aşmaz."""
    kok = _cok_uyarili_kok(pk, tmp_path, adet=60, uzunluk=230)
    asgari = len(pk._son_denetim_hatirlatmasi(str(kok), butce=0))      # başlık + kapanış
    for pay in range(asgari, asgari + 1200):
        blok = pk._son_denetim_hatirlatmasi(str(kok), butce=pay)
        assert len(blok) <= pay, (pay, len(blok))
        assert "SIĞMADI" in blok and "SON DENETİM UYARILARI (60" in blok


def test_kanca_payi_AYRACLARI_da_duser(pk, tmp_path, monkeypatch, capsys):
    """Liste kendisine verilen payı sonuna kadar doldurursa toplam bağlam TAM tavandadır:
    öbür bloklar ve aralarındaki ayraçlar paydan eksiksiz düşülmüş demektir."""
    kok = _cok_uyarili_kok(pk, tmp_path, adet=3, uzunluk=40)
    monkeypatch.setattr(pk, "_son_denetim_hatirlatmasi", lambda k, butce=None: "x" * butce)
    monkeypatch.setattr(pk, "_hook_kok_adaylarini_bul", lambda k=None: [str(kok)])
    assert pk.hook_prompt(str(kok)) == 0
    ek = json.loads(capsys.readouterr().out.strip())["hookSpecificOutput"]["additionalContext"]
    assert len(ek) == BAGLAM_TAVANI, len(ek)
    assert "BELGE GÜVENLİK KAPISI (B-22)" in ek


# ═══════════ 2. Çapraz denetim bir halkanın TÜM dosyalarını okur ═════════════

def test_capraz_IKINCI_kiyas_dosyasi_da_denetlenir(cd):
    kopuk, _ = cd.caprazla_ayrintili(GRAF, VAKIA, [("05-kiyas-a.json", KIYAS_TEMIZ),
                                                    ("05-kiyas-b.json", KIYAS_KOPUK)])
    assert KIYAS_KOPUK_TIPLERI <= _tipler(kopuk), kopuk
    kiyas_kopuklari = [k for k in kopuk if k["tip"].startswith("KIYAS_")]
    assert all("05-kiyas-b.json" in k["mesaj"] for k in kiyas_kopuklari), kiyas_kopuklari
    assert not any("05-kiyas-a.json" in k["mesaj"] for k in kopuk)


def test_capraz_tek_dosyada_sonuc_ve_mesaj_DEGISMEDI(cd):
    tek = cd.caprazla_ayrintili(GRAF, VAKIA, KIYAS_KOPUK)
    liste = cd.caprazla_ayrintili(GRAF, VAKIA, [("05-kiyas.json", KIYAS_KOPUK)])
    assert tek == liste, "tek dosyada etiket öneki eklenmemeli"
    assert tek[0] and not any(k["mesaj"].startswith("[") for k in tek[0])


def test_capraz_iki_graf_dosyasi_kimlik_uzayini_BIRLESTIRIR(cd):
    g1 = {"dugumler": [{"id": "delil-1", "tip": "delil", "ad": "Sözleşme örneği"}],
          "kenarlar": [{"dayanak_delil": ["delil-2"]}]}
    g2 = {"dugumler": [{"id": "delil-2", "tip": "delil", "ad": "Ek belge"}], "kenarlar": []}
    tek, _ = cd.caprazla_ayrintili(g1, VAKIA, None)
    assert "GRAF_DELIL_DUGUMU_YOK" in _tipler(tek)
    cift, _ = cd.caprazla_ayrintili([("a.json", g1), ("b.json", g2)], VAKIA, None)
    assert "GRAF_DELIL_DUGUMU_YOK" not in _tipler(cift), cift


def test_capraz_kiyaslar_listesinin_HER_kiyasini_denetler(cd):
    coklu = {"kiyaslar": [dict(KIYAS_TEMIZ, id="iddia-A"), dict(KIYAS_KOPUK, id="savunma-B")]}
    kopuk, _ = cd.caprazla_ayrintili(GRAF, VAKIA, coklu)
    assert KIYAS_KOPUK_TIPLERI <= _tipler(kopuk), kopuk
    assert all("savunma-B" in k["mesaj"] for k in kopuk if k["tip"].startswith("KIYAS_")), kopuk


def test_capraz_unsur_denetimi_KIYAS_BASINA(cd):
    """İkinci kıyas, yalnız birinci kıyasta tanımlı unsura bağlanamaz: unsur
    kimlikleri kıyaslar arasında paylaşılmaz."""
    vakia_satiri = {"metin": "Taraflar sözleşme imzaladı", "karsilar": ["unsur-1"],
                    "dayanak_delil": ["delil-1"]}
    a = {"id": "A", "buyuk_onerme": {"unsurlar": [{"id": "unsur-1"}]},
         "kucuk_onerme": {"vakialar": [dict(vakia_satiri)]}}
    b = {"id": "B", "buyuk_onerme": {"unsurlar": [{"id": "unsur-7"}]},
         "kucuk_onerme": {"vakialar": [dict(vakia_satiri)]}}
    kopuk, _ = cd.caprazla_ayrintili(GRAF, VAKIA, {"kiyaslar": [a, b]})
    unsur = [k for k in kopuk if k["tip"] == "KIYAS_UNSUR_YOK"]
    assert len(unsur) == 1 and "[B]" in unsur[0]["mesaj"], kopuk


def test_dosyalari_bul_TUM_damgasiz_adaylari_dondurur(cd, tmp_path):
    kok = _kok(tmp_path, defter=False)
    _yaz(kok, "05-kiyas-a.json", KIYAS_TEMIZ)
    _yaz(kok, "05-kiyas-b.json", KIYAS_KOPUK)
    _yaz(kok, "05-kiyas-denetim.json", {"arac": "kiyas_denetim"})     # denetim çıktısı girdi değildir
    yollar = cd._dosyalari_bul(str(kok / "_oa" / "cikti"), cd.ANAHTAR["kiyas"])
    assert [pathlib.Path(y).name for y in yollar] == ["05-kiyas-a.json", "05-kiyas-b.json"]
    assert not hasattr(cd, "_dosya_bul"), "halka başına İLK dosyayı seçen işlev geri gelmiş"


def test_capraz_cli_iki_kiyas_dosyasini_da_okur_exit1(tmp_path):
    """Taramada ölçülen kurgu: ilk kıyas temiz, ikincisi kopuk. Eski sonuç
    «kopuk yok» + çıkış 0 idi."""
    kok = _kok(tmp_path, defter=False)
    _yaz(kok, "04-vakia.json", VAKIA)
    _yaz(kok, "05-kiyas-a.json", KIYAS_TEMIZ)
    _yaz(kok, "05-kiyas-b.json", KIYAS_KOPUK)
    hedef = kok / "_oa" / "cikti" / "capraz-denetim.json"
    kod, out = _cli(CAPRAZ, "--cikti-dizin", kok / "_oa" / "cikti", "--json", hedef)
    assert kod == 1, out
    assert "05-kiyas-a.json" in out and "05-kiyas-b.json" in out, out
    assert "KIYAS_VAKIA_VAKIADA_YOK" in out
    sonuc = json.loads(hedef.read_text(encoding="utf-8"))
    assert sonuc["tutarli"] is False and sonuc["dosya_durum"]["kiyas"] == "yuklendi"


def test_capraz_cli_kiyas_bayragi_TEKRARLANABILIR(tmp_path):
    kok = _kok(tmp_path, defter=False)
    v = _yaz(kok, "v.json", VAKIA)
    a = _yaz(kok, "a.json", KIYAS_TEMIZ)
    b = _yaz(kok, "b.json", KIYAS_KOPUK)
    # kopuk olan ÖNCE verilir: bayrak yalnız son değeri tutsaydı temiz dosya kalır, çıkış 0 olurdu
    kod, out = _cli(CAPRAZ, "--vakia", v, "--kiyas", b, "--kiyas", a)
    assert kod == 1 and "KIYAS_UNSUR_YOK" in out, out


def test_pk_capraz_iki_kiyas_dosyasini_da_hesaba_katar(pk, tmp_path):
    kok = _kok(tmp_path)
    _yaz(kok, "01-illiyet-graf.json", GRAF)
    _yaz(kok, "04-vakia.json", VAKIA)
    _yaz(kok, "05-kiyas-a.json", KIYAS_TEMIZ)
    _yaz(kok, "05-kiyas-b.json", KIYAS_KOPUK)
    kopuk, _ = pk._capraz_bosluk_hesapla(str(kok))
    assert KIYAS_KOPUK_TIPLERI <= _tipler(kopuk), kopuk
    assert any("05-kiyas-b.json" in k["mesaj"] for k in kopuk)
    satirlar = pk._capraz_bosluk_uyarisi(str(kok))
    assert any("05-kiyas-b.json" in s for s in satirlar), satirlar


def test_pk_onbellek_IKINCI_kiyas_dosyasinin_icerigine_de_bagli(pk, tmp_path, monkeypatch):
    kok = _kok(tmp_path)
    _yaz(kok, "01-illiyet-graf.json", GRAF)
    _yaz(kok, "04-vakia.json", VAKIA)
    _yaz(kok, "05-kiyas-a.json", KIYAS_TEMIZ)
    ikinci = _yaz(kok, "05-kiyas-b.json", KIYAS_KOPUK)
    mod = pk._capraz_denetim_modulu()
    asil, cagri = mod.caprazla_ayrintili, []

    def sayan(*a, **k):
        cagri.append(1)
        return asil(*a, **k)

    monkeypatch.setattr(mod, "caprazla_ayrintili", sayan)
    ilk = pk._capraz_bosluk_hesapla(str(kok))
    assert pk._capraz_bosluk_hesapla(str(kok)) == ilk
    assert len(cagri) == 1, "girdiler değişmedi — yeniden hesaplanmamalı"
    st = os.stat(ikinci)
    ham = ikinci.read_bytes()
    assert b"unsur-99" in ham
    ikinci.write_bytes(ham.replace(b"unsur-99", b"unsur-98", 1))      # aynı boy
    os.utime(ikinci, ns=(st.st_atime_ns, st.st_mtime_ns))             # aynı mtime
    yeni = pk._capraz_bosluk_hesapla(str(kok))
    assert len(cagri) == 2, "ikinci kıyas dosyasında tek bayt değişti — yeniden hesaplanmalıydı"
    assert any("unsur-98" in k["mesaj"] for k in yeni[0]), yeni


def test_pk_dizin_taramasi_adaylari_YENIDEN_AYRISTIRMAZ(pk, tmp_path, monkeypatch):
    """Sıcak yol (CLAUDE.md performans değişmezleri): pipeline damga bilgisini
    `_oa/cikti` JSON'larının süreç içi ayrıştırma önbelleğinden alır. capraz_denetim'in
    dosyayı baştan ayrıştıran damga denetimi kanca yolunda ÇAĞRILMAZ — aksi hâlde tüm
    dosyaları tarayan yeni seçim, büyük graf girdisini her Stop'ta yeniden ayrıştırırdı."""
    kok = _kok(tmp_path)
    _yaz(kok, "01-illiyet-graf.json", GRAF)
    _yaz(kok, "04-vakia.json", VAKIA)
    _yaz(kok, "05-kiyas-a.json", KIYAS_TEMIZ)
    _yaz(kok, "05-kiyas-b.json", KIYAS_KOPUK)
    mod = pk._capraz_denetim_modulu()
    cagri = []
    monkeypatch.setattr(mod, "_damgali_denetim_ciktisi_mi", lambda yol: cagri.append(yol) or False)
    kopuk, _ = pk._capraz_bosluk_hesapla(str(kok))
    assert KIYAS_KOPUK_TIPLERI <= _tipler(kopuk), kopuk
    assert cagri == [], "dizin taraması adayları yeniden ayrıştırdı"


def test_pk_damgali_denetim_ciktisi_girdi_SANILMAZ(pk, tmp_path):
    """Tüm dosyalar okunur ama damgalı denetim çıktısı (`arac`) model girdisi değildir:
    adında «kiyas» geçen damgalı dosyanın içeriği çapraz denetime GİRMEZ."""
    kok = _kok(tmp_path)
    _yaz(kok, "01-illiyet-graf.json", GRAF)
    _yaz(kok, "04-vakia.json", VAKIA)
    _yaz(kok, "05-kiyas.json", KIYAS_TEMIZ)
    _yaz(kok, "05-kiyas-denetim.json", dict(KIYAS_KOPUK, arac="kiyas_denetim"))
    assert pk._capraz_bosluk_hesapla(str(kok)) == ([], [])


def test_pk_beyan_edilen_ve_dizindeki_kiyas_BIRLIKTE_okunur(pk, tmp_path):
    """Motorun denetlediği girdi (S1 beyanı) yanında dizinde beyansız ikinci bir
    kıyas girdisi duruyorsa o da okunur; eskiden beyan bulununca dizine bakılmazdı."""
    kok = _kok(tmp_path)
    _yaz(kok, "01-illiyet-graf.json", GRAF)
    _yaz(kok, "04-vakia.json", VAKIA)
    _yaz(kok, "k.json", KIYAS_TEMIZ)                                  # ad sözleşmesi dışı
    _yaz(kok, "denetim-k.json", {"arac": "kiyas_denetim", "kaynaklar": [
        {"rol": "girdi", "yol": "cikti/k.json", "sha8": "00000000"}]})
    _yaz(kok, "05-kiyas-b.json", KIYAS_KOPUK)                         # beyansız
    kopuk, _ = pk._capraz_bosluk_hesapla(str(kok))
    assert "KIYAS_UNSUR_YOK" in _tipler(kopuk), kopuk


# ═══════════ 3. Kıyas motoru: bir dosyada sınırsız bağımsız kıyas ════════════

def _kiyas(norm, uid, metin, **ek):
    d = {"buyuk_onerme": {"norm": norm, "unsurlar": [{"id": uid, "ad": "Unsur " + uid}],
                          "ictihat": [{"kunye": "Sentetik karar E. 2099/1 K. 2099/1",
                                       "dogrulama": "teyitli"}]},
         "kucuk_onerme": {"vakialar": [{"metin": metin, "karsilar": [uid],
                                        "dayanak_delil": ["d1"]}]},
         "sonuc": "Sentetik sonuç " + uid}
    d.update(ek)
    return d


def _kiyas_kos(dizin, veri):
    dizin.mkdir(parents=True, exist_ok=True)
    girdi, cikti = dizin / "05-kiyas.json", dizin / "05-kiyas-denetim.json"
    girdi.write_text(json.dumps(veri, ensure_ascii=False), encoding="utf-8")
    kod, out = _cli(KIYAS, girdi, "--json", cikti)
    return kod, out, json.loads(cikti.read_text(encoding="utf-8"))


def _dort_kiyas():
    return [_kiyas("NORM-1", "u1", "Sentetik olay 1", id="iddia-1"),
            _kiyas("NORM-2", "u2", "Sentetik olay 2", id="iddia-2"),
            _kiyas("NORM-3", "u3", "Sentetik olay 3", id="savunma-3"),
            _kiyas("NORM-4", "u4", "Sentetik olay 4", id="savunma-4")]


def test_kiyas_motoru_DORT_bagimsiz_kiyasin_dordunu_de_denetler(tmp_path):
    kod, out, v = _kiyas_kos(tmp_path, {"kiyaslar": _dort_kiyas()})
    assert kod == 0, out
    for i in range(1, 5):
        assert f"KIYAS {i}/4" in out, out
    assert [k["etiket"] for k in v["kiyaslar"]] == ["iddia-1", "iddia-2", "savunma-3", "savunma-4"]
    assert [u["kiyas"] for u in v["unsur_vakia_eslesme"]] == [
        "iddia-1", "iddia-2", "savunma-3", "savunma-4"]
    assert all(u["durum"] == "karsilanan_delilli" for u in v["unsur_vakia_eslesme"])
    assert v["kritik_bosluk"] is False and "SONUÇ: Yapı bütün." in out
    assert v["arac"] == "kiyas_denetim"


def test_kiyas_motoru_DORDUNCU_kiyasin_boslugu_gorunur(tmp_path):
    kiyaslar = _dort_kiyas()
    kiyaslar[3]["kucuk_onerme"]["vakialar"][0]["karsilar"] = []       # u4 karşılanmamış
    kod, out, v = _kiyas_kos(tmp_path, {"kiyaslar": kiyaslar})
    assert kod == 0, out                                              # exit 0 sözleşmesi korunur
    assert v["kritik_bosluk"] is True
    assert [k["etiket"] for k in v["kiyaslar"] if k["kritik_bosluk"]] == ["savunma-4"]
    bosluk = [u for u in v["unsur_vakia_eslesme"] if u["durum"] == "karsilanmamis"]
    assert [(u["kiyas"], u["unsur_id"]) for u in bosluk] == [("savunma-4", "u4")]
    assert "KRİTİK BOŞLUK" in out and "savunma-4" in out


def test_kiyas_motoru_tekil_semada_cikti_ANAHTARLARI_degismedi(tmp_path):
    kod, out, v = _kiyas_kos(tmp_path, _kiyas("NORM-1", "u1", "Sentetik olay 1"))
    assert kod == 0, out
    assert "kiyaslar" not in v and "KIYAS 1/" not in out
    assert all("kiyas" not in u for u in v["unsur_vakia_eslesme"])


def test_kiyas_motoru_sozluk_olmayan_kiyas_SESSIZ_atlanmaz(tmp_path):
    kod, out, v = _kiyas_kos(tmp_path, {"kiyaslar": [_kiyas("NORM-1", "u1", "Sentetik olay 1"),
                                                     "düz metin"]})
    assert kod == 0, out
    assert "kiyaslar[1]" in out and "ALINAMADI" in out, out
    assert v["kritik_bosluk"] is True, "denetlenemeyen kıyas 'yapı bütün' sayılamaz"
    assert len(v["kiyaslar"]) == 1


def test_kiyas_motoru_ust_duzey_tekil_kiyas_listeyle_birlikteyse_DUSMEZ(tmp_path):
    veri = _kiyas("NORM-0", "u0", "Sentetik olay 0")
    veri["kiyaslar"] = [_kiyas("NORM-1", "u1", "Sentetik olay 1", id="iddia-1")]
    kod, out, v = _kiyas_kos(tmp_path, veri)
    assert kod == 0, out
    assert [k["etiket"] for k in v["kiyaslar"]] == ["üst düzey", "iddia-1"]
    assert {u["unsur_id"] for u in v["unsur_vakia_eslesme"]} == {"u0", "u1"}
    assert "ikisi de denetlendi" in out


def test_kiyas_motoru_bos_liste_tekil_sema_yoluna_duser(tmp_path):
    veri = _kiyas("NORM-1", "u1", "Sentetik olay 1")
    veri["kiyaslar"] = []
    kod, out, v = _kiyas_kos(tmp_path, veri)
    assert kod == 0 and "kiyaslar" not in v and v["kritik_bosluk"] is False, out


def test_DURUM_kiyas_uyarisi_HANGI_kiyas_oldugunu_soyler(pk, tmp_path):
    kok = _kok(tmp_path)
    kiyaslar = [_kiyas("NORM-1", "u1", "Sentetik olay 1", id="iddia-1"),
                _kiyas("NORM-2", "u2", "Sentetik olay 2", id="savunma-2"),
                _kiyas("NORM-3", "u3", "Sentetik olay 3", id="itiraz-3")]
    kiyaslar[1]["kucuk_onerme"]["vakialar"][0]["karsilar"] = []       # unsur karşılanmamış
    del kiyaslar[2]["buyuk_onerme"]["norm"]                           # eksik bileşen
    kod, out, _v = _kiyas_kos(kok / "_oa" / "cikti", {"kiyaslar": kiyaslar})
    assert kod == 0, out
    uyarilar = pk._kiyas_bosluk_uyarisi(str(kok))
    assert any("[savunma-2]" in s and "KARŞILANMAMIŞ" in s for s in uyarilar), uyarilar
    assert any("[itiraz-3]" in s and "kritik boşluk" in s for s in uyarilar), uyarilar
    assert not any("[iddia-1]" in s for s in uyarilar), uyarilar


def test_kiyas_birimleri_kurali_IKI_BETIKTE_AYNI(cd):
    """Çoklu kıyasın birimlere ayrılma kuralı iki betikte kopyadır (paket yok).
    Ayrışırsa motor bir kıyası denetler, çapraz denetim başka bir kıyası sayar."""
    kd = _yukle("kd_sayi_kapsam_siniri_yok", KIYAS)
    assert (kd.KIYAS_UST_DUZEY, kd.KIYAS_GOVDE_ANAHTARLARI) == (
        cd.KIYAS_UST_DUZEY, cd.KIYAS_GOVDE_ANAHTARLARI)
    tekil = _kiyas("NORM-0", "u0", "Sentetik olay 0")
    ornekler = [
        tekil,
        {"kiyaslar": _dort_kiyas()},
        dict(tekil, kiyaslar=[_kiyas("NORM-1", "u1", "Sentetik olay 1", id="iddia-1")]),
        {"kiyaslar": [_kiyas("NORM-1", "u1", "Sentetik olay 1"), "düz metin", 7,
                      _kiyas("NORM-2", "u2", "Sentetik olay 2", baslik="  Başlıklı  ")]},
        dict(tekil, kiyaslar=[]),
        dict(tekil, kiyaslar="liste değil"),
        {"sonuc": "yalnız genel sonuç", "kiyaslar": [_kiyas("NORM-1", "u1", "Sentetik olay 1", id="")]},
        {"kiyaslar": ["yalnız", "metin"]},
    ]
    for ornek in ornekler:
        a = [(et, json.dumps(b, sort_keys=True)) for et, b in kd.kiyas_birimleri(ornek)]
        b = [(et, json.dumps(b, sort_keys=True)) for et, b in cd.kiyas_birimleri(ornek)]
        assert a == b, ornek
    etiketler = [et for et, _b in kd.kiyas_birimleri(ornekler[3])]
    assert etiketler == ["kiyas-1", "Başlıklı"], etiketler      # sıra numarası listedeki yerdir


def test_kiyas_motoru_liste_olmayan_kiyaslar_alanini_SESSIZ_gecmez(tmp_path):
    veri = _kiyas("NORM-1", "u1", "Sentetik olay 1")
    veri["kiyaslar"] = {"iddia-2": _kiyas("NORM-2", "u2", "Sentetik olay 2")}
    kod, out, v = _kiyas_kos(tmp_path, veri)
    assert kod == 0, out
    assert "'kiyaslar' liste değil" in out and "ALINAMADI" in out, out
    assert v["kritik_bosluk"] is True and "kiyaslar" not in v


def test_kopru_ek_kiyas_girdisini_SESSIZ_gecmez(tmp_path):
    """Köprü her motoru TEK girdiyle koşturur; motordan geçmeyen ikinci kıyas
    girdisi adıyla söylenir (çoklu kıyasın yeri tek dosyadaki `kiyaslar` listesidir)."""
    kok = _kok(tmp_path, defter=False)
    _yaz(kok, "05-kiyas.json", _kiyas("NORM-1", "u1", "Sentetik olay 1"))
    _yaz(kok, "05-kiyas-ek.json", _kiyas("NORM-2", "u2", "Sentetik olay 2"))
    _kod, out = _cli(KOPRU, "--kok", kok)
    assert "05-kiyas-ek.json" in out and "motordan GEÇMEDİ" in out, out


def test_kiyas_becerisi_ve_rehberi_coklu_kiyasi_belgeler():
    skill = (SKILLS / "oa-kiyas" / "SKILL.md").read_text(encoding="utf-8")
    rehber = (SKILLS / "oa-kiyas" / "references" / "kiyas-rehberi.md").read_text(encoding="utf-8")
    for metin, ad in ((skill, "SKILL.md"), (rehber, "kiyas-rehberi.md")):
        assert "kiyaslar" in metin, f"{ad}: çoklu kıyas biçimi belgelenmemiş"
        assert "sayı sınırı yok" in metin.lower(), f"{ad}: sınırın kalktığı yazılmamış"


# ─────────────────────────────────────────────────────────────────────────────
# 4. İSTEM METİNLERİ — sayı çıpası (2026-12-14, avukat onayı: "Evet, kaldır")
#
# NEDEN VAR: betiklerde başlık sayısını üçe indiren kapı yoktu; çıktıyı üçe iten
# iki TALİMAT vardı. (a) Kanun yolu GİRİŞ'inde karşı kararı "2-3 taşıyıcı dayanağa
# indirge … fazlası GİRİŞ'i sulandırır" (beceri metni + playbook B2). (b) Büro yazım
# şeklinde hukuka aykırılık sebepleri için "A, B, C… başlıkları" — örnek tam üç harf.
# Karar birden çok bağımsız gerekçeye dayanıyorsa hepsi karşılanır; çıpa, dördüncü
# sütunu ya da dördüncü sebebi yazım aşamasında düşürme yönünde itiyordu.
# Bu testler METNİ kilitler; modelin davranışını ölçmez (o, saha gözlemidir).
# ─────────────────────────────────────────────────────────────────────────────
import re

DILEKCE = SKILLS / "oa-dilekce"
_SAYI_CIPASI = re.compile(
    r"\b\d\s*[-–]\s*\d\s+(?:taşıyıcı|dayanağ|dayanak|başlık|sütun)|\bbirkaç\s+taşıyıcı", re.I)


def _bolum(metin, bas, son):
    """`bas` işaretinden `son` işaretine kadar olan kesit (ikisi de zorunlu)."""
    i = metin.find(bas)
    assert i >= 0, f"bölüm başı bulunamadı: {bas!r}"
    j = metin.find(son, i + len(bas))
    assert j >= 0, f"bölüm sonu bulunamadı: {son!r}"
    # Satır kaydırması metin kusuru değildir: boşluklar tek boşluğa indirilir.
    return " ".join(metin[i:j].split())


def test_GIRIS_capasi_dayanak_sayisini_SINIRLAMAZ():
    """oa-dilekce SKILL.md «GİRİŞ ve rütbelendirme» çapası: karşı karar dayandığı
    sütunların TAMAMINA indirgenir; «2-3» çıpası yoktur."""
    skill = (DILEKCE / "SKILL.md").read_text(encoding="utf-8")
    kesit = _bolum(skill, "## GİRİŞ ve rütbelendirme", "kanun-yolu-mimari-playbook.md")
    assert not _SAYI_CIPASI.search(kesit), _SAYI_CIPASI.search(kesit).group(0)
    assert "sayı sınırı yok" in kesit.lower(), "sınırın olmadığı açıkça yazılmamış"
    assert "sütun" in kesit, "ölçüt (kararın dayandığı sütunlar) yazılmamış"
    assert "olay özeti değildir" in kesit, "GİRİŞ'in özet olmadığı kuralı düşmüş"


def test_playbook_B2_dayanak_sayisini_SINIRLAMAZ():
    """Playbook B2: «2-3 taşıyıcı dayanak», «birkaç taşıyıcı dayanak» ve «fazlası
    GİRİŞ'i sulandırır» kalktı; ölçüt kararın dayandığı HER sütundur."""
    playbook = (DILEKCE / "references" / "kanun-yolu-mimari-playbook.md").read_text(encoding="utf-8")
    kesit = _bolum(playbook, "## B2", "## B3")
    assert not _SAYI_CIPASI.search(kesit), _SAYI_CIPASI.search(kesit).group(0)
    assert "fazlası GİRİŞ'i sulandırır" not in kesit
    assert "sayı sınırı yok" in kesit.lower(), "sınırın olmadığı açıkça yazılmamış"
    assert "kaç ayrı sütuna dayanıyorsa o kadar" in kesit
    assert "dışarıda bırakılmaz" in kesit, "hiçbir sütunun düşürülmeyeceği yazılmamış"
    # B2'nin kalan kuralları yerinde: yıkım vaadi, karşılanmamış itiraz, muhakeme ön koşulu
    for kural in ("yıkım silahını önden ilan", "Karşılanmamış itirazları işaretle", "halüsinasyondur"):
        assert kural in kesit, f"B2 kuralı düşmüş: {kural}"


def test_buro_yazim_sekli_sebep_basligi_sayisini_SINIRLAMAZ():
    """Büro yazım şekli §1/III: örnek «A, B, C…» kalktı; dosyada kaç bağımsız
    sebep varsa o kadar başlık açılır."""
    metin = (DILEKCE / "references" / "buro-yazim-sekli.md").read_text(encoding="utf-8")
    kesit = _bolum(metin, "**III. Hukuka aykırılık sebepleri.**", "**IV. Geçici hukuki koruma istemi.**")
    assert "A, B, C" not in metin, "üç harfli örnek duruyor"
    assert not _SAYI_CIPASI.search(kesit)
    assert "sayı sınırı yok" in kesit.lower(), "sınırın olmadığı açıkça yazılmamış"
    assert "o kadar başlık" in kesit, "ölçüt (bağımsız sebep sayısı) yazılmamış"
    assert "(bkz. §2)" in kesit, "tez cümlesi başlık kuralına gönderme düşmüş"
