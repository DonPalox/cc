param(
  [switch]$Unified
)

$ErrorActionPreference = "Stop"

$RootDir = Split-Path -Parent $PSScriptRoot
$BackendDir = Join-Path $RootDir "backend"
$FrontendDir = Join-Path $RootDir "frontend"
$DistIndex = Join-Path $FrontendDir "dist\index.html"

if ($Unified) {
  if (!(Test-Path $DistIndex)) {
    Write-Host "Building frontend bundle for unified serving..." -ForegroundColor Yellow
    Push-Location $FrontendDir
    try {
      npm.cmd run build
    } finally {
      Pop-Location
    }
  }
  Write-Host "Starting QuantaAtlas Unified Server on http://127.0.0.1:8000 ..." -ForegroundColor Cyan
  Push-Location $BackendDir
  try {
    uv run uvicorn app.main:app --host 127.0.0.1 --port 8000
  } finally {
    Pop-Location
  }
  exit 0
}

Write-Host "Starting QuantaAtlas Backend (FastAPI + Qiskit 2.x/Aer/Stim on :8000)..." -ForegroundColor Cyan
$BackendProc = Start-Process -FilePath "uv" `
  -ArgumentList "run", "uvicorn", "app.main:app", "--reload", "--port", "8000" `
  -WorkingDirectory $BackendDir `
  -PassThru

Write-Host "Starting QuantaAtlas Frontend (Vite on :5173)..." -ForegroundColor Green
$FrontendProc = Start-Process -FilePath "npm.cmd" `
  -ArgumentList "run", "dev", "--", "--port", "5173" `
  -WorkingDirectory $FrontendDir `
  -PassThru

Write-Host ""
Write-Host "QuantaAtlas running:" -ForegroundColor Yellow
Write-Host "  Web App : http://localhost:5173"
Write-Host "  API Docs: http://127.0.0.1:8000/docs"
Write-Host "  Unified : .\scripts\dev.ps1 -Unified"
Write-Host "Press Ctrl+C to stop both processes."

try {
  while (!$BackendProc.HasExited -and !$FrontendProc.HasExited) {
    Start-Sleep -Seconds 1
  }
} finally {
  if (!$BackendProc.HasExited) { Stop-Process -Id $BackendProc.Id -Force -ErrorAction SilentlyContinue }
  if (!$FrontendProc.HasExited) { Stop-Process -Id $FrontendProc.Id -Force -ErrorAction SilentlyContinue }
}
