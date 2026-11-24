# -*- coding: utf-8 -*-
"""MÜŞTEKİ VEKİLİ — karara bağlanmamış katılma isteği kanun yolunu KAPATMAZ.

NEDEN VAR: `oa-musteki-vekili/SKILL.md` aynı paragrafta iki zıt şey söylüyordu. Önce
CMK m.237/2'yi doğru aktarıyor (ilk derecede ileri sürülüp reddolunan ya da karara
bağlanmayan katılma isteği, kanun yolu başvurusunda açıkça belirtilmişse incelenir),
hemen ardından «karara bağlanmamışsa müşteki istinaf-temyiz hakkını telafisiz
kaybeder» diyordu. İkinci cümle kanun metnine aykırıdır: CMK m.260/1 katılma isteği
karara bağlanmamış, reddedilmiş veya katılan sıfatını alabilecek surette suçtan zarar
görmüş bulunanlar için kanun yollarını AÇIK tutar (resmî metinden teyit: 2026-11-24,
mevzuat.gov.tr, 5271 sayılı Kanun m.237 ve m.260). Yanlış cümle, modeli müştekiye
«hakkınız düştü» demeye götürür; başvurulmayan kanun yolu gerçek hak kaybıdır.
YOL-HARITASI «Sıradaki» (a) kaleminin müşteki vekili ayağı.
"""
import pathlib

REPO = pathlib.Path(__file__).resolve().parents[1]
SKILL = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-musteki-vekili" / "SKILL.md"


def _duz():
    return " ".join(SKILL.read_text(encoding="utf-8").split())


def test_karara_baglanmamis_istek_icin_TELAFISIZ_KAYIP_denmez():
    duz = _duz()
    assert "Karara bağlanmamışsa müşteki istinaf-temyiz hakkını" not in duz, (
        "Kanuna aykırı cümle geri dönmüş: CMK m.260/1 karara bağlanmamış katılma "
        "isteğinde kanun yolunu açık tutar")


def test_m260_ve_m237_birlikte_ve_dogru_anlatilir():
    duz = _duz()
    assert "m.260/1" in duz and "kanun yolları açıktır" in duz, "m.260/1 hükmü metinde yok"
    assert "açıkça belirtilmelidir" in duz, "m.237/2'nin «açıkça belirtme» şartı metinde yok"
    assert "Kanun yolu muhakemesinde katılma isteğinde BULUNULAMAZ" in duz, (
        "m.237/2 ilk cümlesi (kanun yolunda ilk kez katılma istenemez) metinden düşmüş")
