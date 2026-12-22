$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw "Python Launcher (py) fehlt. Installiere Python 3.10 oder neuer und aktiviere 'Add Python to PATH'."
}

if (-not (Test-Path ".venv")) {
    py -3 -m venv .venv
}

$python = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
& $python -m pip install --upgrade pip
& $python -m pip install -r requirements.txt

Write-Host ""
Write-Host "Setup abgeschlossen. Ollama starten, 'ollama pull gemma4:e2b' ausführen und danach ./start.ps1 starten."
