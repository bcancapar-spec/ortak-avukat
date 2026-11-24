# -*- coding: utf-8 -*-
"""ALINTI SADAKATİ — ŞAPKA FARKI teşhisi (büro yazım kuralının alıntıdaki sınırı).

NEDEN VAR: büro yazımında dilekçede şapkalı harf kullanılmaz (â → a, î → i), ama
BİREBİR ALINTI MUAFTIR: karar, mevzuat ya da evraktan alınan söz aynen kalır; alıntıyı
değiştirmek tahriftir (oa-dilekce/SKILL.md «Şapkalı harf yok»). Şapka kuralını uygulayan
yazar alıntının içindeki şapkayı da düşürürse `alinti_sadakat.py` bunu doğru olarak
KAYNAKTA-YOK sayar; ancak şapkalı sözcük alıntının başındaysa teşhis «en yakın kaynak
belirlenemedi» diyordu ve avukat farkın yalnız bir şapka olduğunu göremiyordu. Bu kilit
hükmü DEĞİŞTİRMEZ (alıntı yine birebir değildir, çıkış yine 1); yalnız nedeni adıyla
söyler: fark şapkadan ibaretse «ŞAPKA FARKI» ve hangi kaynakta geçtiği yazılır.

Metinler kurgusaldır; gerçek karar ya da dosya yoktur.
"""
import json
import pathlib
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
MOTOR = REPO / "plugins" / "ortak-avukat" / "skills" / "oa-kontrol" / "scripts" / "alinti_sadakat.py"

SAPKALI_KAYNAK = ("Kurgusal karar metni. Öte yandan hâkim, takdir yetkisini kamu yararı "
                  "amacıyla kullanmak zorundadır. Resmî kayıtlar bunu göstermektedir.\n")
SAPKASIZ_KAYNAK = ("Kurgusal karar metni. Öte yandan hakim, takdir yetkisini kamu yararı "
                   "amacıyla kullanmak zorundadır. Resmi kayıtlar bunu göstermektedir.\n")


def _kos(tmp_path, kaynak_metni, alinti):
    dokum = tmp_path / "_oa" / "teyit" / "dokum"
    dokum.mkdir(parents=True)
    (dokum / "karar-kurgusal.md").write_text(kaynak_metni, encoding="utf-8")
    taslak = tmp_path / "taslak.md"
    taslak.write_text("Karar şöyledir:\n\n\"%s\"\n" % alinti, encoding="utf-8")
    cp = subprocess.run([sys.executable, "-X", "utf8", str(MOTOR), "--taslak", str(taslak),
                         "--kok", str(tmp_path), "--json"],
                        capture_output=True, text=True, encoding="utf-8", errors="replace")
    veri = json.loads(cp.stdout)
    insan = subprocess.run([sys.executable, "-X", "utf8", str(MOTOR), "--taslak", str(taslak),
                            "--kok", str(tmp_path)],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    return cp.returncode, veri["alintilar"][0], (insan.stdout or "") + (insan.stderr or "")


def test_alintida_sapka_dusurulmusse_SAPKA_FARKI_denir(tmp_path):
    kod, a, insan = _kos(tmp_path, SAPKALI_KAYNAK,
                         "Öte yandan hakim, takdir yetkisini kamu yararı amacıyla kullanmak "
                         "zorundadır.")
    assert kod == 1 and a["hukum"] == "KAYNAKTA-YOK"      # hüküm değişmez
    assert a["teshis"]["sapka_farki"] is True
    assert a["teshis"]["en_yakin_kaynak"].endswith("karar-kurgusal.md")
    assert "ŞAPKA FARKI" in a["teshis"]["aciklama"]
    assert "ŞAPKA FARKI" in insan


def test_alintiya_sapka_eklenmisse_de_SAPKA_FARKI_denir(tmp_path):
    kod, a, _ = _kos(tmp_path, SAPKASIZ_KAYNAK,
                     "Öte yandan hâkim, takdir yetkisini kamu yararı amacıyla kullanmak "
                     "zorundadır.")
    assert kod == 1 and a["hukum"] == "KAYNAKTA-YOK"
    assert a["teshis"]["sapka_farki"] is True


def test_sapka_alintinin_ortasindaysa_da_SAPKA_FARKI_denir(tmp_path):
    kod, a, _ = _kos(tmp_path, SAPKALI_KAYNAK,
                     "takdir yetkisini kamu yararı amacıyla kullanmak zorundadır. Resmi "
                     "kayıtlar bunu göstermektedir.")
    assert kod == 1 and a["teshis"]["sapka_farki"] is True


def test_sozcuk_degismisse_SAPKA_FARKI_DENMEZ(tmp_path):
    kod, a, insan = _kos(tmp_path, SAPKALI_KAYNAK,
                         "Öte yandan hakim, takdir yetkisini kamu yararı amacıyla kullanmak "
                         "zorunda değildir.")
    assert kod == 1 and a["hukum"] == "KAYNAKTA-YOK"
    assert a["teshis"]["sapka_farki"] is False
    assert "ŞAPKA FARKI" not in insan


def test_sapkasi_korunan_alinti_BIREBIR_ve_teshissiz(tmp_path):
    kod, a, insan = _kos(tmp_path, SAPKALI_KAYNAK,
                         "Öte yandan hâkim, takdir yetkisini kamu yararı amacıyla kullanmak "
                         "zorundadır.")
    assert kod == 0 and a["hukum"] == "BIREBIR"
    assert "ŞAPKA FARKI" not in insan
