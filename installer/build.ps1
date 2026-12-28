# Compila tutto con package.ps1 dell'originale, poi aggiunge il setup e rifa' SHA256SUMS.txt. I file restano in dist\.
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot

$iscc = Get-Item "${env:ProgramFiles(x86)}\Inno Setup *\ISCC.exe", "$env:ProgramFiles\Inno Setup *\ISCC.exe",
    "$env:LOCALAPPDATA\Programs\Inno Setup *\ISCC.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $iscc) { throw 'Inno Setup non trovato. Si installa con: winget install JRSoftware.InnoSetup' }

& "$root\package.ps1"

$version = (Select-String -Path "$root\src\version.h" -Pattern 'APP_VERSION_STRING "(.+)"').Matches[0].Groups[1].Value
Remove-Item "$root\dist\*-Setup.exe" -ErrorAction SilentlyContinue
& $iscc.FullName /Qp "/DAppVersion=$version" "/DFileVersion=$version.0" "$PSScriptRoot\OpenChatMix.iss"
if ($LASTEXITCODE -ne 0) { throw 'Creazione del setup non riuscita.' }

# L'updater dell'app cerca qui l'hash di OpenChatMix.exe.
$hashes = Get-ChildItem "$root\dist\*" -File -Include '*.exe', '*.zip', '*.dll' |
    ForEach-Object { '{0}  {1}' -f (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower(), $_.Name }
Set-Content -Path "$root\dist\SHA256SUMS.txt" -Value $hashes -Encoding ascii
Write-Host "OpenChatMix ${version}: setup e file portatili in $root\dist"
