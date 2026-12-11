[CmdletBinding()]
param([string]$OutputDirectory = (Join-Path $PSScriptRoot '..\dist'))

$ErrorActionPreference = 'Stop'
$layoutFile = Join-Path $PSScriptRoot 'azerty_hybrid.klc'
if (-not (Test-Path -LiteralPath $layoutFile)) { throw "Keyboard source file not found: $layoutFile" }

$roots = @($env:ProgramFiles)
$pf86 = [Environment]::GetEnvironmentVariable('ProgramFiles(x86)')
if ($pf86) { $roots += $pf86 }

$toolCandidates = @(
    (Join-Path $env:APPDATA 'Microsoft Keyboard Layout Creator 1.4\bin\i386\kbdutool.exe')
)
foreach ($root in $roots) {
    if ($root) {
        $toolCandidates += Join-Path $root 'Microsoft Keyboard Layout Creator 1.4\bin\i386\kbdutool.exe'
    }
}
$tool = $toolCandidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $tool) { throw 'Install Microsoft Keyboard Layout Creator 1.4 first.' }

$compiler = $roots | Where-Object { $_ } |
    ForEach-Object { Join-Path $_ 'Inno Setup 6\ISCC.exe' } |
    Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $compiler) { throw 'Install Inno Setup 6 first.' }

$programFilesX86 = [Environment]::GetEnvironmentVariable('ProgramFiles(x86)')
$vswhere = if ($programFilesX86) {
    Join-Path $programFilesX86 'Microsoft Visual Studio\Installer\vswhere.exe'
} else { $null }
if (-not $vswhere -or -not (Test-Path -LiteralPath $vswhere)) {
    throw 'Visual Studio C++ Build Tools are required (vswhere.exe was not found).'
}

$vsPath = & $vswhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath
if ($LASTEXITCODE -ne 0 -or -not $vsPath) {
    throw 'Visual Studio C++ build tools were not found.'
}
$vcvars = Join-Path $vsPath 'VC\Auxiliary\Build\vcvarsall.bat'
if (-not (Test-Path -LiteralPath $vcvars)) { throw "Visual Studio environment script not found: $vcvars" }

$buildRoot = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\build\windows'))
$source = [IO.File]::ReadAllText($layoutFile, [Text.Encoding]::UTF8) -replace "\`r?\`n", "\`r\`n"

function Build-KeyboardDll([string]$Architecture, [string]$KbdToolFlag, [string]$VsTarget, [string]$Machine, [string]$ExtraLinkFlags) {
    $temp = Join-Path ([IO.Path]::GetTempPath()) ('azerty-hybrid-' + [guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $temp | Out-Null
    try {
        $klc = Join-Path $temp 'azerty_hybrid.klc'
        [IO.File]::WriteAllText($klc, $source, [Text.Encoding]::Unicode)

        Push-Location $temp
        try {
            & $tool -u -s -w $KbdToolFlag $klc
            if ($LASTEXITCODE -ne 0) { throw "kbdutool source generation failed for $Architecture (exit $LASTEXITCODE)." }
        } finally { Pop-Location }

        $cFile = Get-ChildItem -LiteralPath $temp -File | Where-Object { $_.Extension -ieq '.c' } | Select-Object -First 1
        $defFile = Get-ChildItem -LiteralPath $temp -File | Where-Object { $_.Extension -ieq '.def' } | Select-Object -First 1
        $rcFile = Get-ChildItem -LiteralPath $temp -File | Where-Object { $_.Extension -ieq '.rc' } | Select-Object -First 1
        if (-not $cFile -or -not $defFile -or -not $rcFile) {
            throw "kbdutool did not generate the C, DEF and RC sources for $Architecture."
        }

        $dll = Join-Path $temp 'azerty_hybrid.dll'
        $object = Join-Path $temp 'azerty_hybrid.obj'
        $resource = Join-Path $temp 'azerty_hybrid.res'
        $command = 'call "' + $vcvars + '" ' + $VsTarget +
            ' && cd /d "' + $temp + '"' +
            ' && cl /nologo /c /O1 /GS- /W3 /Fo"' + $object + '" "' + $cFile.FullName + '"' +
            ' && rc /nologo /r /fo "' + $resource + '" "' + $rcFile.FullName + '"' +
            ' && link /nologo /DLL /NOENTRY /NODEFAULTLIB /MACHINE:' + $Machine +
            ' /SUBSYSTEM:NATIVE /DYNAMICBASE:NO /NXCOMPAT:NO ' + $ExtraLinkFlags +
            ' /MERGE:.text=.data /MERGE:.rdata=.data /SECTION:.data,RE /DEF:"' + $defFile.FullName +
            '" /OUT:"' + $dll + '" "' + $object + '" "' + $resource + '"'
        & $env:ComSpec /d /s /c $command
        if ($LASTEXITCODE -ne 0) { throw "Visual Studio compilation failed for $Architecture (exit $LASTEXITCODE)." }
        if (-not (Test-Path -LiteralPath $dll -PathType Leaf)) { throw "Missing compiled $Architecture DLL." }

        $destination = Join-Path $buildRoot $Architecture
        New-Item -ItemType Directory -Force -Path $destination | Out-Null
        Copy-Item -LiteralPath $dll -Destination (Join-Path $destination 'azerty_hybrid.dll') -Force
    } finally {
        Remove-Item -LiteralPath $temp -Recurse -Force -ErrorAction SilentlyContinue
    }
}

Build-KeyboardDll 'x86' '-x' 'x86' 'X86' '/SAFESEH:NO'
Build-KeyboardDll 'x64' '-m' 'amd64' 'X64' '/HIGHENTROPYVA:NO'

$output = [IO.Path]::GetFullPath($OutputDirectory)
New-Item -ItemType Directory -Force -Path $output | Out-Null
& $compiler "/O$output" (Join-Path $PSScriptRoot 'installer.iss')
if ($LASTEXITCODE -ne 0) { throw "Inno Setup failed (exit $LASTEXITCODE)." }

$installer = Join-Path $output 'AZERTY-Hybrid-QWERTY-Setup.exe'
if (-not (Test-Path -LiteralPath $installer -PathType Leaf)) {
    throw "Installer was not created: $installer"
}
Write-Host "Installer created: $installer"
