# BLUE SKY - Prepare un serveur invite : jeton neuf + BS_invite.lua rempli + valeur INVITES a coller dans Apps Script.
# Usage : powershell -ExecutionPolicy Bypass -File preparer_invite.ps1 "Nom du serveur"        (ajouter / refaire le jeton)
#         powershell -ExecutionPolicy Bypass -File preparer_invite.ps1 "Nom du serveur" -Retirer
# Tout ce qui est secret va dans "jeux\dcs\Invites Blue Sky (confidentiel)", hors du depot public.
param([Parameter(Mandatory)][string]$Nom, [switch]$Retirer)
$ErrorActionPreference = 'Stop'

if ($Nom -notmatch "^[\p{L}\p{N} _.'-]{1,40}$") { throw "Nom refuse : lettres, chiffres, espace, _ . ' - (40 max)." }
$url = ''
. (Join-Path $PSScriptRoot 'secrets.local.ps1')   # definit $url (adresse du relais)
if ($url -notmatch '^https://script\.google\.com/') { throw 'URL du relais introuvable dans secrets.local.ps1.' }

$dir = Join-Path $PSScriptRoot '..\..\..\Invites Blue Sky (confidentiel)'
New-Item -ItemType Directory -Force $dir | Out-Null
$list = Join-Path $dir 'invites.json'
$inv = @{}
if (Test-Path $list) { (Get-Content $list -Raw -Encoding UTF8 | ConvertFrom-Json).PSObject.Properties | ForEach-Object { $inv[$_.Name] = $_.Value } }
if (Test-Path $list) { Copy-Item $list "$list.bak-$(Get-Date -Format yyyyMMdd-HHmmss)" }

foreach ($k in @($inv.Keys)) { if ($inv[$k] -eq $Nom) { $inv.Remove($k) } }   # ancien jeton de ce serveur : coupe
if (-not $Retirer) {
    $jeton = -join ((1..2) | ForEach-Object { [guid]::NewGuid().ToString('N') })   # 64 caracteres aleatoires
    $inv[$jeton] = $Nom
    $hook = (Get-Content (Join-Path $PSScriptRoot 'BS_invite.lua') -Raw -Encoding UTF8).
        Replace('COLLE_ICI_L_URL_DU_RELAIS', $url).Replace('COLLE_ICI_TON_JETON_INVITE', $jeton)
    $out = Join-Path $dir ($Nom -replace "[ .']", '_')
    New-Item -ItemType Directory -Force $out | Out-Null
    [IO.File]::WriteAllText((Join-Path $out 'BS_invite.lua'), $hook, (New-Object Text.UTF8Encoding $false))
    Copy-Item (Join-Path $PSScriptRoot '..\notice\Notice-serveur-invite-Blue-Sky.pdf') $out -Force
}
$json = ConvertTo-Json $inv -Compress
if ($inv.Count -eq 0) { $json = '{}' }
[IO.File]::WriteAllText($list, $json, (New-Object Text.UTF8Encoding $false))

Write-Host ''
if ($Retirer) { Write-Host "Serveur '$Nom' retire." -ForegroundColor Yellow }
else { Write-Host "A envoyer a l'invite (et a personne d'autre) : $out" -ForegroundColor Green }
Write-Host ''
Write-Host 'Dans Apps Script : Parametres du projet > Proprietes du script > INVITES = (remplacer toute la valeur par)'
Write-Host $json -ForegroundColor Cyan
Write-Host '(pas besoin de redeployer pour INVITES ; pris en compte sous 10 min)'
