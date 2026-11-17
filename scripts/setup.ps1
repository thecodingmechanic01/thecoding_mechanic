# One-time setup on a new Windows machine. Run from the repo root:
#   powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
# Needs: uv (https://docs.astral.sh/uv/) and ffmpeg (winget install Gyan.FFmpeg)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot -Parent)
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { Write-Host "Install ffmpeg first: winget install Gyan.FFmpeg"; exit 1 }
if (-not (Get-Command uv -ErrorAction SilentlyContinue)) { Write-Host "Install uv first: winget install astral-sh.uv"; exit 1 }
# Kokoro's dependencies need Python 3.12 (they do not build on 3.13).
uv venv -p 3.12 .venv
uv pip install -p .venv -r requirements.txt
.venv\Scripts\python -c "import kokoro, PIL, numpy; print('setup OK')"
