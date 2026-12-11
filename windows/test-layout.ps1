$ErrorActionPreference = 'Stop'

$layoutFile = Join-Path $PSScriptRoot 'azerty_hybrid.klc'
if (-not (Test-Path -LiteralPath $layoutFile)) {
    throw "Keyboard source file not found: $layoutFile"
}

$candidates = @(
    (Join-Path $env:ProgramFiles 'Microsoft Keyboard Layout Creator 1.4\MSKLC.exe')
)

$programFilesX86 = [Environment]::GetEnvironmentVariable('ProgramFiles(x86)')
if ($programFilesX86) {
    $candidates += Join-Path $programFilesX86 'Microsoft Keyboard Layout Creator 1.4\MSKLC.exe'
}

$msklc = $candidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
if (-not $msklc) {
    throw 'MSKLC 1.4 was not found. Install it from https://www.microsoft.com/en-us/download/details.aspx?id=102134'
}

Write-Host 'Starting Microsoft Keyboard Layout Creator 1.4.'
Write-Host 'In MSKLC, choose File > Load Source File and select:'
Write-Host $layoutFile
Write-Host 'Then choose Project > Test Keyboard Layout... to test without installing.'
Start-Process -FilePath $msklc -WorkingDirectory $PSScriptRoot
