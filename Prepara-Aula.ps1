#requires -Version 5.1
<#
ITS Angelo Rizzoli | UFS 03. Eseguire come utente della postazione.
.\Prepara-Aula.ps1                inventario e prove locali, nessuna installazione
.\Prepara-Aula.ps1 -Installa      installa con WinGet solo gli strumenti mancanti
.\Prepara-Aula.ps1 -Installa -SenzaEditor    lascia l'editor scelto dalla scuola
Non cambia la execution policy, non richiede un riavvio e non configura Git.
#>
[CmdletBinding(SupportsShouldProcess=$true)]
param([switch]$Installa, [switch]$SenzaEditor)
$ErrorActionPreference = 'Stop'
if ($env:OS -ne 'Windows_NT') { Write-Error 'Per questo script serve Windows.'; exit 1 }
function Find-Exe([string]$Name) {
    $cmd = Get-Command -Name $Name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($cmd) { return $cmd.Source }
}
function Find-Python {
    foreach ($candidate in @('python.exe','py.exe','python3.exe')) {
        $path = Find-Exe $candidate
        if (-not $path) { continue }
        # Evita di aprire il Microsoft Store con i vecchi alias python.
        if (($candidate -ne 'py.exe') -and ($path -match '\\Microsoft\\WindowsApps\\python3?\.exe$')) { continue }
        $opt = @()
        if ($candidate -eq 'py.exe') { $opt = @('-3') }
        try {
            $lines = @(& $path @opt -I -B -c "import sys,sqlite3,http.server,ctypes; print(sys.version.split()[0]); print(sys.executable); sys.exit(0 if sys.version_info >= (3,11) else 1)" 2>$null)
            if ($LASTEXITCODE -eq 0 -and $lines.Count -ge 2) {
                $hint = $candidate -replace '\.exe$',''
                if ($candidate -eq 'py.exe') { $hint = 'py -3' }
                return [pscustomobject]@{Exe=$lines[-1]; Version=$lines[-2]; Hint=$hint}
            }
        } catch { continue }
    }
}
function Get-ClassTools {
    $python = Find-Python
    $git = Find-Exe 'git.exe'
    $gitVersion = $null
    if ($git) {
        try {
            $v = & $git --version 2>$null
            if ($LASTEXITCODE -eq 0 -and $v -match 'version (\d+)\.(\d+)') {
                if ([int]$Matches[1] -gt 2 -or ([int]$Matches[1] -eq 2 -and [int]$Matches[2] -ge 28)) { $gitVersion=$v }
            }
        } catch {}
    }
    $editor = Find-Exe 'code.cmd'
    if (-not $editor) {
        foreach ($p in @("$env:LOCALAPPDATA\Programs\Microsoft VS Code\Code.exe","$env:ProgramFiles\Microsoft VS Code\Code.exe")) {
            if (Test-Path -LiteralPath $p -PathType Leaf) { $editor=$p;break }
        }
    }
    return [pscustomobject]@{Python=$python;Git=$gitVersion;Editor=$editor}
}
function Show-Tools($Tools) {
    if ($Tools.Python) { Write-Host ("[OK] Python {0} | comando: {1}" -f $Tools.Python.Version,$Tools.Python.Hint) -ForegroundColor Green }
    else { Write-Host '[--] Serve Python >= 3.11 con SQLite e ctypes.' -ForegroundColor Yellow }
    if ($Tools.Git) { Write-Host "[OK] $($Tools.Git)" -ForegroundColor Green }
    else { Write-Host '[--] Git 2.28+ non trovato. Serve da L3.' -ForegroundColor Yellow }
    if ($Tools.Editor) { Write-Host '[OK] VS Code presente.' -ForegroundColor Green }
    else { Write-Host '[..] VS Code non rilevato. Puoi usare un editor di testo diverso.' }
}
function Refresh-Path {
    # Cambia solo il processo in corso, senza scrivere variabili permanenti.
    $paths = @([Environment]::GetEnvironmentVariable('Path','User'),[Environment]::GetEnvironmentVariable('Path','Machine'),$env:Path)
    $env:Path = (($paths -join ';') -split ';' | Where-Object { $_ } | Select-Object -Unique) -join ';'
}
Write-Host 'M01 | Verifica del banco Windows' -ForegroundColor Cyan
$tools = Get-ClassTools
Show-Tools $tools
$wanted = @()
if (-not $tools.Python) { $wanted += 'Python.Python.3.13' }
if (-not $tools.Git) { $wanted += 'Git.Git' }
if (-not $tools.Editor -and -not $SenzaEditor) { $wanted += 'Microsoft.VisualStudioCode' }
if ($wanted.Count -gt 0) {
    Write-Host ("Pacchetti proposti: " + ($wanted -join ', '))
    if ($Installa) {
        $winget = Find-Exe 'winget.exe'
        if (-not $winget) {
            Write-Warning 'WinGet non disponibile. Usa i pacchetti approvati dalla scuola. Intanto apri Aula.html.'
        } else {
            foreach ($package in $wanted) {
                if ($PSCmdlet.ShouldProcess($package,'Installa con WinGet')) {
                    try {
                        & $winget install --id $package --exact --source winget --no-upgrade
                        if ($LASTEXITCODE -ne 0) { Write-Warning "Installazione di $package interrotta (codice WinGet $LASTEXITCODE). Verifica prima di riprovare." }
                    } catch { Write-Warning "Installazione non riuscita per $package. Chiedi al docente." }
                }
            }
            if (-not $WhatIfPreference) {
                Refresh-Path
                $tools = Get-ClassTools
                Write-Host 'Verifica dopo il tentativo di installazione'
                Show-Tools $tools
            }
        }
    } else { Write-Host 'Nessuna installazione richiesta. Per installare usa .\Prepara-Aula.ps1 -Installa' }
}
if (-not $tools.Python) { Write-Warning 'Apri Aula.html. Dopo il setup riapri PowerShell e ripeti la verifica.'; exit 1 }
$pyExe = $tools.Python.Exe
$agent = Join-Path $PSScriptRoot 'sensore_pc.py'
$entry = Join-Path $PSScriptRoot 'M01\avvio.py'
if (-not (Test-Path -LiteralPath $agent -PathType Leaf) -or -not (Test-Path -LiteralPath $entry -PathType Leaf)) {
    Write-Warning 'Estrai tutto lo ZIP in una cartella scrivibile, non il solo script.'
    exit 1
}
& $pyExe -I -B $entry
if ($LASTEXITCODE -ne 0) { Write-Warning 'Il campione M01 non si apre. Controlla la cartella estratta.';exit 1 }
& $pyExe -I -B $agent --verifica
if ($LASTEXITCODE -ne 0) { Write-Warning 'Sensore non disponibile. Continua con i dati simulati in Aula.html.'; exit 2 }
Write-Host ("Prova: {0} sensore_pc.py --id PC07  (usa il tuo numero nel registro GEOP: PC01-PC29)" -f $tools.Python.Hint)
if (-not $tools.Git) { Write-Warning 'L1 pronta, completa Git prima della L3. Verifica in una nuova finestra.';exit 2 }
Write-Host 'Pronto per L1-L3. Se hai appena installato dei programmi, riapri il terminale.' -ForegroundColor Green
exit 0
