# -*- coding: utf-8 -*-
"""POWERSHELL BETİKLERİ — Windows PowerShell 5.1'de AYRIŞTIRILABİLİR olmalı.

NEDEN VAR: hedef ortam Windows'tur ve masaüstünde varsayılan kabuk Windows PowerShell
5.1'dir. 5.1, BOM'suz dosyayı UTF-8 değil ANSI (Türkçe Windows'ta cp1254) diye okur.
UTF-8'de üç baytla yazılan çizgi ve tire karakterlerinin bir baytı cp1254'te kıvrık
tırnağa denk gelir; PowerShell kıvrık tırnağı dize sınırı sayar ve betik daha ilk
satırlarda ayrıştırma hatasıyla durur. `tools/pc_hizlandir.ps1` bu yüzden 5.1'de HİÇ
çalışmıyordu (ölçüldü, 2026-11-24: 15 ayrıştırma hatası; BOM eklenince 0).

İkinci kilit: betik `PYTHONDONTWRITEBYTECODE` değişkenini SİLMEZ (CLAUDE.md "Hook yolu
hook_giris.py üzerinden geçmeli": değişkene dokunulmaz, kazanç compileall ile alınır).
Betik bu kuralın tersini yapıyordu.
"""
import pathlib
import shutil
import subprocess
import sys

import pytest

REPO = pathlib.Path(__file__).resolve().parents[1]
BOM = b"\xef\xbb\xbf"


def _ps1ler():
    cp = subprocess.run(["git", "ls-files", "*.ps1"], capture_output=True, text=True,
                        encoding="utf-8", errors="replace", cwd=str(REPO), timeout=120)
    assert cp.returncode == 0, cp.stderr
    yollar = [s.strip() for s in cp.stdout.splitlines() if s.strip()]
    assert yollar, "izlenen .ps1 yok — kapı ölü olmasın (betik taşındıysa testi güncelleyin)"
    return yollar


def test_ascii_disi_karakter_tasiyan_ps1_BOM_ile_baslar():
    eksik = []
    for goreli in _ps1ler():
        b = (REPO / goreli).read_bytes()
        b.lstrip(BOM).decode("utf-8")          # geçerli UTF-8 değilse burada düşer
        if any(x > 0x7F for x in b) and not b.startswith(BOM):
            eksik.append(goreli)
    assert eksik == [], (
        "ASCII dışı karakter taşıyan .ps1 BOM'suz — Windows PowerShell 5.1 dosyayı ANSI "
        "okur ve ayrıştıramaz: " + ", ".join(eksik))


@pytest.mark.skipif(sys.platform != "win32" or shutil.which("powershell") is None,
                    reason="Windows PowerShell yalnız Windows'ta bulunur")
def test_ps1_windows_powershell_ile_AYRISTIRILIR():
    for goreli in _ps1ler():
        yol = str(REPO / goreli).replace("'", "''")
        komut = ("$e=$null;$t=$null;"
                 "[void][System.Management.Automation.Language.Parser]::ParseFile("
                 "'%s',[ref]$t,[ref]$e);$e.Count" % yol)
        cp = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", komut],
                            capture_output=True, text=True, errors="replace", timeout=180)
        assert cp.returncode == 0, cp.stderr
        assert cp.stdout.strip() == "0", (
            "%s Windows PowerShell'de ayrıştırılamıyor (hata sayısı: %s)"
            % (goreli, cp.stdout.strip()))


def test_hizlandirma_betigi_PYTHONDONTWRITEBYTECODE_degiskenini_SILMEZ():
    metin = (REPO / "tools" / "pc_hizlandir.ps1").read_text(encoding="utf-8-sig")
    assert "SetEnvironmentVariable('PYTHONDONTWRITEBYTECODE'" not in metin, (
        "Betik değişkeni doğrudan ayarlıyor/siliyor — CLAUDE.md: değişkene dokunulmaz, "
        "kazanç compileall ile alınır")
    assert "compileall" in metin, "kazancın alındığı compileall adımı betikten düşmüş"
