# Windows Gorev Zamanlayici'ya her gun 21:00 GitHub yedekleme gorevi ekler
# Tek seferlik calistirma: powershell -ExecutionPolicy Bypass -File scripts/gunluk-yedek-kur.ps1

$ErrorActionPreference = "Stop"

$scriptPath = Join-Path $PSScriptRoot "yedekle-github.ps1"
$taskName = "IkinciBeyin-Gunluk-GitHub-Yedek"

# Her gun saat 21:00'de calisacak gorevi tanimla
$action = New-ScheduledTaskAction -Execute "powershell.exe" -Argument "-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File `"$scriptPath`""
$trigger = New-ScheduledTaskTrigger -Daily -At 21:00
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries

Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Description "Ikinci Beyin klasorunu her aksam 21:00'de GitHub'a otomatik yedekler." -Force | Out-Null

Write-Output "[OK] '$taskName' kuruldu. Her gun 21:00'de (bilgisayar kapaliysa ilk acilista) otomatik push yapacak."
