# Build a single-folder FluentVoice Pro executable with PyInstaller.
# Usage (from repo root):
#   pip install pyinstaller
#   powershell -ExecutionPolicy Bypass -File .\scripts\build_exe.ps1

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

Write-Host "Installing PyInstaller if needed..."
python -m pip install -q pyinstaller

$Icon = Join-Path $Root "assets\icon.ico"
$Tray = Join-Path $Root "assets\tray_icon.ico"
$Name = "FluentVoicePro"

# Version resource: Windows shows "FluentVoice Pro" (not a file name) for the portable EXE.
$VersionFile = (python scripts\make_version_info.py | Select-Object -Last 1).Trim()

Write-Host "Building $Name (onedir)..."
python -m PyInstaller `
  --noconfirm `
  --clean `
  --windowed `
  --name $Name `
  --version-file $VersionFile `
  --icon $Icon `
  --add-data "assets\icon.ico;assets" `
  --add-data "assets\tray_icon.ico;assets" `
  --add-data "assets\icon.png;assets" `
  --hidden-import=fluentvoice `
  --hidden-import=fluentvoice.tray `
  --hidden-import=fluentvoice.cli `
  --hidden-import=fluentvoice.gui `
  --hidden-import=fluentvoice.core `
  --hidden-import=fluentvoice.config `
  --hidden-import=fluentvoice.lifecycle `
  --hidden-import=fluentvoice.updater `
  --hidden-import=fluentvoice.shortcuts `
  --hidden-import=fluentvoice.voices `
  --hidden-import=fluentvoice.installer `
  --hidden-import=fluentvoice.localtts `
  --hidden-import=fluentvoice.local_catalog `
  --hidden-import=win32com.client `
  --hidden-import=win32com.propsys `
  --hidden-import=win32com.shell `
  --hidden-import=edge_tts `
  --hidden-import=pystray `
  --hidden-import=customtkinter `
  --hidden-import=langdetect `
  --collect-all customtkinter `
  --collect-all edge_tts `
  --hidden-import=piper `
  --collect-data piper `
  --collect-binaries piper `
  --collect-all sherpa_onnx `
  --collect-binaries onnxruntime `
  --exclude-module piper.train `
  --exclude-module torch `
  "fluentvoice\__launcher__.py"

# Offline Piper voices need espeak-ng's data next to the engine; without it every Piper voice
# fails to speak. piper-tts 1.9 moved it from piper\ to piper_tts\, which --collect-data piper
# misses, so stop the build if it is not there.
$espeak = Get-ChildItem "dist\$Name\_internal" -Recurse -Filter "en_dict" -ErrorAction SilentlyContinue |
  Where-Object { $_.DirectoryName -like "*espeak-ng-data*" }
if (-not $espeak) { throw "Build check failed: Piper's espeak-ng-data (en_dict) is missing from dist\$Name." }
Write-Host "Build check: Piper espeak-ng-data found ($($espeak[0].DirectoryName))."

Write-Host ""
Write-Host "Done. Output: dist\$Name\$Name.exe"
Write-Host "Tip: run installer via: python -m fluentvoice.installer (dev) or ship dist\$Name folder."
