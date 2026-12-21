$ErrorActionPreference = "Stop"

Write-Host "VENV ENVIRONMENT CREATION"

Set-Location venv-demo

if (Test-Path ".venv") {
    Remove-Item -Recurse -Force ".venv"
}

python -m venv .venv

Write-Host "Venv environment created!"

.\.venv\Scripts\python.exe -m pip install -r requirements.txt

Write-Host "Pip installation completed!"