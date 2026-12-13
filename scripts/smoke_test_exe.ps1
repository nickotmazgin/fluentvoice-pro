# Smoke test for the built portable EXE (CI): in a throwaway profile, download one offline
# Piper voice (SHA-256 checked, as in the app) and have the EXE speak a sentence into a WAV.
# Catches builds that pass the unit tests but cannot speak, e.g. v1.6.8, whose EXE lacked
# Piper's espeak-ng data. Needs the repo's Python dependencies installed (for the download).
param(
  [string]$Exe = "dist\FluentVoicePro\FluentVoicePro.exe",
  [string]$Voice = "piper:pl_PL-gosia-medium",
  [string]$Text = "To jest test syntezy mowy w programie."
)
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root
if (-not (Test-Path $Exe)) { throw "Smoke test: $Exe not found (build it first)." }
$Exe = (Resolve-Path $Exe).Path

$TmpProfile = Join-Path ([IO.Path]::GetTempPath()) ("fv-smoke-" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory $TmpProfile | Out-Null
$Wav = Join-Path $TmpProfile "smoke.wav"

# 1. Download the voice into the throwaway profile with the app's own installer code.
$oldProfile, $oldHome = $env:USERPROFILE, $env:HOME
try {
  $env:USERPROFILE = $TmpProfile; $env:HOME = $TmpProfile
  python -c "import sys; from fluentvoice import localtts; localtts.install(sys.argv[1]); print('voice installed:', localtts.is_installed(sys.argv[1]))" $Voice
  if ($LASTEXITCODE -ne 0) { throw "Smoke test: could not download $Voice." }
} finally {
  $env:USERPROFILE, $env:HOME = $oldProfile, $oldHome
}

# 2. Let the packaged EXE speak into a WAV (no audio device needed).
$psi = New-Object System.Diagnostics.ProcessStartInfo $Exe
$psi.Arguments = "--self-test `"$Wav`" --voice $Voice `"$Text`""
$psi.UseShellExecute = $false
$psi.EnvironmentVariables["USERPROFILE"] = $TmpProfile
$psi.EnvironmentVariables["HOME"] = $TmpProfile
$proc = [Diagnostics.Process]::Start($psi)
if (-not $proc.WaitForExit(180000)) { $proc.Kill(); throw "Smoke test: the EXE did not finish within 3 minutes." }

if ($proc.ExitCode -ne 0 -or -not (Test-Path $Wav)) {
  if (Test-Path "$Wav.err") { Get-Content "$Wav.err" | Write-Host }
  throw "Smoke test FAILED: exit code $($proc.ExitCode) for $Voice."
}
$size = (Get-Item $Wav).Length
Write-Host ("Smoke test passed: {0} spoke into a WAV ({1:N0} KB)." -f $Voice, ($size / 1KB))
Remove-Item $TmpProfile -Recurse -Force -ErrorAction SilentlyContinue
