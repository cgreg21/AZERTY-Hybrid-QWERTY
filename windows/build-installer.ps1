[CmdletBinding()]
param([string]$OutputDirectory = (Join-Path $PSScriptRoot '..\dist'))

$ErrorActionPreference = 'Stop'
$layoutFile = Join-Path $PSScriptRoot 'azerty_hybrid.klc'
if (-not (Test-Path -LiteralPath $layoutFile)) { throw "Keyboard source file not found: $layoutFile" }

$roots = @($env:ProgramFiles)
$pf86 = [Environment]::GetEnvironmentVariable('ProgramFiles(x86)')
if ($pf86) { $roots += $pf86 }

$tool = $roots | Where-Object { $_ } |
    ForEach-Object { Join-Path $_ 'Microsoft Keyboard Layout Creator 1.4\bin\i386\kbdutool.exe' } |
    Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $tool) { throw 'Install Microsoft Keyboard Layout Creator 1.4 first.' }

$compiler = $roots | Where-Object { $_ } |
    ForEach-Object { Join-Path $_ 'Inno Setup 6\ISCC.exe' } |
    Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $compiler) { throw 'Install Inno Setup 6 first.' }

$buildRoot = Join-Path $PSScriptRoot '..\build\windows'
$source = [IO.File]::ReadAllText($layoutFile, [Text.Encoding]::UTF8) -replace "\`r?\`n", "\`r\`n"

function Build-KeyboardDll([string]$Architecture, [string[]]$Arguments) {
    $temp = Join-Path ([IO.Path]::GetTempPath()) ('azerty-hybrid-' + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $temp | Out-Null
    try {
        $klc = Join-Path $temp 'azerty_hybrid.klc'
        [IO.File]::WriteAllText($klc, $source, [Text.Encoding]::Unicode)
        Push-Location $temp
        try {
            & $tool @Arguments $klc
            if ($LASTEXITCODE -ne 0) { throw "kbdutool failed for $Architecture (exit $LASTEXITCODE)." }
        } finally { Pop-Location }

        $dll = Join-Path $temp 'azerty_hybrid.dll'
        if (-not (Test-Path -LiteralPath $dll -PathType Leaf)) { throw "Missing $Architecture DLL output." }
        $dest = Join-Path $buildRoot $Architecture
        New-Item -ItemType Directory -Force -Path $dest | Out-Null
        Copy-Item -LiteralPath $dll -Destination (Join-Path $dest 'azerty_hybrid.dll') -Force
    } finally {
        Remove-Item -LiteralPath $temp -Recurse -Force -ErrorAction SilentlyContinue
    }
}

Build-KeyboardDll 'x86' @('-w','-u','-x')
Build-KeyboardDll 'x64' @('-w','-u','-m')

$out = [IO.Path]::GetFullPath($OutputDirectory)
New-Item -ItemType Directory -Force -Path $out | Out-Null
& $compiler "/O$out" (Join-Path $PSScriptRoot 'installer.iss')
if ($LASTEXITCODE -ne 0) { throw "Inno Setup failed (exit $LASTEXITCODE)." }

$exe = Join-Path $out 'AZERTY-Hybrid-QWERTY-Setup.exe'
if (-not (Test-Path -LiteralPath $exe -PathType Leaf)) { throw "Installer was not created: $exe" }
Write-Host "Installer created: $exe"
