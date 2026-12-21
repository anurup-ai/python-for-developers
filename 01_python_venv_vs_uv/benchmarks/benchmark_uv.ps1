$ErrorActionPreference = "Stop"

Write-Host "UV ENVIRONMENT CREATION"

Set-Location uv-demo

if (Test-Path ".venv") {
    Remove-Item -Recurse -Force ".venv"
}

uv sync

Write-Host "UV installation completed!"