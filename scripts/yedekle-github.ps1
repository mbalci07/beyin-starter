# Her aksam 21:00'de degisiklik varsa GitHub'a otomatik yedekleyen PowerShell betigi
# Kullanim: powershell -ExecutionPolicy Bypass -File scripts/yedekle-github.ps1

$ErrorActionPreference = "Stop"

# Betigin bulundugu scripts/ klasorunun bir ustu (vault koku)
$vaultRoot = Split-Path -Parent $PSScriptRoot
Set-Location $vaultRoot

# Degisiklik yoksa cik
$status = git status --porcelain
if (-not $status) {
    Write-Output "[OK] Degisiklik yok, yedekleme atlandi."
    exit 0
}

# Tum degisiklikleri tarihli commit ile GitHub'a gonder
$tarih = Get-Date -Format "dd/MM/yyyy HH:mm"
git add -A
git commit -m "Gunluk yedek: $tarih"
git push

Write-Output "[OK] Gunluk GitHub yedegi tamamlandi ($tarih)."
