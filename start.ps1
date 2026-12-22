$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    throw "Virtuelle Umgebung fehlt. Zuerst ./setup.ps1 ausführen."
}

Write-Host "Jarvis wird gestartet. Beenden mit Ctrl+C."
& $python -m interface.server
