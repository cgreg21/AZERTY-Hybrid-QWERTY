[CmdletBinding()]
param(
    [string]$OutputDirectory = (Join-Path $PSScriptRoot '..\build\windows\x86')
)

$ErrorActionPreference = 'Stop'

$layoutFile = Join-Path $PSScriptRoot 'azerty_hybrid.klc'
if (-not (Test-Path -LiteralPath $layoutFile)) {
    throw "Keyboard source file not found: $layoutFile"
}

$installRoots = @($env:ProgramFiles)
$programFilesX86 = [Environment]::GetEnvironmentVariable('ProgramFiles(x86)')
if ($programFilesX86) {
    $installRoots += $programFilesX86
}

$tool = $installRoots |
    Where-Object { $_ } |
    ForEach-Object { Join-Path $_ 'Microsoft Keyboard Layout Creator 1.4\bin\i386\kbdutool.exe' } |
    Where-Object { Test-Path -LiteralPath $_ } |
    Select-Object -First 1

if (-not $tool) {
    throw 'kbdutool.exe was not found. Install Microsoft Keyboard Layout Creator 1.4 first.'
}

$tempDirectory = Join-Path ([IO.Path]::GetTempPath()) ('azerty-hybrid-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $tempDirectory | Out-Null

try {
    $source = [IO.File]::ReadAllText($layoutFile, [Text.Encoding]::UTF8)
    $source = $source -replace "`r?`n", "`r`n"
    $tempLayout = Join-Path $tempDirectory 'azerty_hybrid.klc'

    # MSKLC command-line tools expect a UTF-16LE source file.
    [IO.File]::WriteAllText($tempLayout, $source, [Text.Encoding]::Unicode)

    Push-Location $tempDirectory
    try {
        & $tool -w -u -x $tempLayout
        if ($LASTEXITCODE -ne 0) {
            throw "kbdutool failed with exit code $LASTEXITCODE"
        }
    }
    finally {
        Pop-Location
    }

    $dll = Join-Path $tempDirectory 'azerty_hybrid.dll'
    if (-not (Test-Path -LiteralPath $dll -PathType Leaf)) {
        throw 'kbdutool completed but did not produce azerty_hybrid.dll. No build output will be published.'
    }

    $destination = [IO.Path]::GetFullPath($OutputDirectory)
    New-Item -ItemType Directory -Force -Path $destination | Out-Null
    Copy-Item -LiteralPath $dll -Destination (Join-Path $destination 'azerty_hybrid.dll') -Force

    Write-Host "x86 keyboard DLL created: $(Join-Path $destination 'azerty_hybrid.dll')"
    Write-Warning 'This x86 DLL is for local testing only. It is not a complete Windows installer and does not provide x64 support.'
}
finally {
    Remove-Item -LiteralPath $tempDirectory -Recurse -Force -ErrorAction SilentlyContinue
}
