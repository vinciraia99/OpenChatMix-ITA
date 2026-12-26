# Compila tutto con package.ps1 dell'originale, poi aggiunge il setup e rifa' SHA256SUMS.txt. I file restano in dist\.
#   -ForkRelease N   scrive nei sorgenti, prima di compilare, la versione dell'originale con "-itafork" (N = 1) o
#                    "-itafork.N" (release successive sulla stessa versione). Lo fa la pipeline, senza commit.
param([int]$ForkRelease = 0)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot
$utf8 = New-Object System.Text.UTF8Encoding $false

function Edit-Text([string]$Path, [string]$Pattern, [string]$Replacement) {
    $text = [IO.File]::ReadAllText($Path)
    if ($text -notmatch $Pattern) { throw "Testo da sostituire non trovato in $Path." }
    [IO.File]::WriteAllText($Path, ($text -replace $Pattern, $Replacement), $utf8)
}

$iscc = Get-Item "${env:ProgramFiles(x86)}\Inno Setup *\ISCC.exe", "$env:ProgramFiles\Inno Setup *\ISCC.exe",
    "$env:LOCALAPPDATA\Programs\Inno Setup *\ISCC.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
if (-not $iscc) { throw 'Inno Setup non trovato. Si installa con: winget install JRSoftware.InnoSetup' }

if ($ForkRelease -gt 0) {
    $suffix = if ($ForkRelease -eq 1) { '-itafork' } else { "-itafork.$ForkRelease" }
    Edit-Text "$root\src\version.h" '(STRING L?"\d+\.\d+\.\d+)[^"]*"' "`${1}$suffix`""
    foreach ($file in 'src\app.rc', 'tools\infoscreen\infoscreen.rc', 'tools\mqtt\mqtt.rc') {
        Edit-Text "$root\$file" 'APP_VERSION_PATCH, \d+' "APP_VERSION_PATCH, $ForkRelease"
    }
}

& "$root\package.ps1"

$version = (Select-String -Path "$root\src\version.h" -Pattern 'APP_VERSION_STRING "(.+)"').Matches[0].Groups[1].Value
Remove-Item "$root\dist\*-Setup.exe" -ErrorAction SilentlyContinue
$numeric = "$([regex]::Match($version, '^\d+\.\d+\.\d+').Value).$ForkRelease"
& $iscc.FullName /Qp "/DAppVersion=$version" "/DFileVersion=$numeric" "$PSScriptRoot\OpenChatMix.iss"
if ($LASTEXITCODE -ne 0) { throw 'Creazione del setup non riuscita.' }

# L'updater dell'app cerca qui l'hash di OpenChatMix.exe.
$hashes = Get-ChildItem "$root\dist\*" -File -Include '*.exe', '*.zip', '*.dll' |
    ForEach-Object { '{0}  {1}' -f (Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower(), $_.Name }
Set-Content -Path "$root\dist\SHA256SUMS.txt" -Value $hashes -Encoding ascii
Write-Host "OpenChatMix ${version}: setup e file portatili in $root\dist"
