# Compila tutto con package.ps1 dell'originale, poi aggiunge il setup e rifa' SHA256SUMS.txt. I file restano in dist\.
#   -Fork   aggiunge "-itafork" alla versione dell'originale nei sorgenti, prima di compilare. Lo fa la pipeline, senza commit.
param([switch]$Fork)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot

$iscc = Get-Item "${env:ProgramFiles(x86)}\Inno Setup *\ISCC.exe", "$env:ProgramFiles\Inno Setup *\ISCC.exe",
    "$env:LOCALAPPDATA\Programs\Inno Setup *\ISCC.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $iscc) { throw 'Inno Setup non trovato. Si installa con: winget install JRSoftware.InnoSetup' }

if ($Fork) {
    $path = "$root\src\version.h"
    $text = [IO.File]::ReadAllText($path)
    $pattern = '(STRING L?"\d+\.\d+\.\d+)[^"]*"'
    if ($text -notmatch $pattern) { throw "Versione non trovata in $path." }
    [IO.File]::WriteAllText($path, ($text -replace $pattern, '${1}-itafork"'), (New-Object System.Text.UTF8Encoding $false))
}

& "$root\package.ps1"

$version = (Select-String -Path "$root\src\version.h" -Pattern 'APP_VERSION_STRING "(.+)"').Matches[0].Groups[1].Value
Remove-Item "$root\dist\*-Setup.exe" -ErrorAction SilentlyContinue
$numeric = [regex]::Match($version, '^\d+\.\d+\.\d+').Value + '.0'
& $iscc.FullName /Qp "/DAppVersion=$version" "/DFileVersion=$numeric" "$PSScriptRoot\OpenChatMix.iss"
if ($LASTEXITCODE -ne 0) { throw 'Creazione del setup non riuscita.' }

# L'updater dell'app cerca qui l'hash di OpenChatMix.exe.
$hashes = Get-ChildItem "$root\dist\*" -File -Include '*.exe', '*.zip', '*.dll' |
    ForEach-Object { '{0}  {1}' -f (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower(), $_.Name }
Set-Content -Path "$root\dist\SHA256SUMS.txt" -Value $hashes -Encoding ascii
Write-Host "OpenChatMix ${version}: setup e file portatili in $root\dist"
