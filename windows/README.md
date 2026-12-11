# Windows

The native Windows keyboard source is `azerty_hybrid.klc`, designed for Microsoft Keyboard Layout Creator (MSKLC).

Download: [Microsoft Keyboard Layout Creator 1.4](https://www.microsoft.com/en-us/download/details.aspx?id=102134). Microsoft lists Windows 10 among supported systems; Windows 11 is not listed, so compatibility there remains unverified.

## Test on Windows without installing

The layout can be tested in MSKLC's built-in preview before changing the active Windows keyboard layout. This does not require administrator rights.

From PowerShell in the repository:

```powershell
.\windows\test-layout.ps1
```

In MSKLC:

1. Select **File → Load Source File** and open `azerty_hybrid.klc` from this directory.
2. Select **Project → Test Keyboard Layout...**.
3. Test the base, Shift, AltGr (Right Alt), and Shift+AltGr states in the preview.
4. Check the three dead keys: AltGr+G, AltGr+H, and AltGr+B, including their vowel compositions.

Use the acceptance checklist below to record the results. The preview is a test of the layout mapping; it does not install or activate the layout system-wide.

## Build an x86 DLL locally

On a Windows machine with MSKLC 1.4 installed, run this from PowerShell:

```powershell
.\windows\build-layout.ps1
```

The script converts the repository's UTF-8 source to a temporary UTF-16LE file, invokes MSKLC's `kbdutool.exe` explicitly for x86 with Unicode and extended-warning options, and copies the specifically named `azerty_hybrid.dll` to `build/windows/x86/azerty_hybrid.dll`. The source file in the repository is not rewritten.

This is an experimental local build step. It has not yet been executed against a real MSKLC installation in CI. It produces only an x86 DLL: it does not create an x64 DLL, MSI, or `setup.exe`. Do not install or distribute the DLL until it has been tested on a disposable Windows environment.

## Build the Windows installer

Install MSKLC 1.4 and Inno Setup 6, then run this from the repository root:

```powershell
.\windows\build-installer.ps1
```

This builds x86 and AMD64 DLLs and packages the architecture-specific binary
into `dist\AZERTY-Hybrid-QWERTY-Setup.exe`. The installer registers the
layout in the Windows keyboard-layout registry and includes an uninstaller.
See [INSTALLER.md](INSTALLER.md) for details.

The MSKLC AMD64 command-line build and the resulting installer still require
native testing on clean Windows systems before distribution.

## Build with MSKLC

1. Install and launch Microsoft Keyboard Layout Creator 1.4.
2. Open `azerty_hybrid.klc`.
3. Check the key assignments and dead-key tables in the visual editor.
4. Select **Project → Build DLL and Setup Package**.
5. Keep the generated setup package for local testing; do not distribute it until installation and removal have been verified.

### Optional command-line source check

MSKLC also installs `kbdutool.exe`. A command-line invocation documented in Microsoft Q&A can be used to process the source file and expose parser/tool errors. Run this from the repository's `windows` directory in PowerShell:

```powershell
$tool = Join-Path ([Environment]::GetEnvironmentVariable('ProgramFiles(x86)')) 'Microsoft Keyboard Layout Creator 1.4\bin\i386\kbdutool.exe'
if (-not (Test-Path $tool)) {
    $tool = Join-Path $env:ProgramFiles 'Microsoft Keyboard Layout Creator 1.4\bin\i386\kbdutool.exe'
}
if (-not (Test-Path $tool)) {
    throw 'kbdutool.exe was not found. Check the MSKLC installation path.'
}
& $tool -u -s .\windows\azerty_hybrid.klc
if ($LASTEXITCODE -ne 0) {
    throw "kbdutool failed with exit code $LASTEXITCODE"
}
```

This is an optional diagnostic step, not a complete DLL/package build and not a substitute for opening the file in MSKLC and using **Project → Build DLL and Setup Package**. The command-line switches are documented by a Microsoft Q&A answer, not by the MSKLC download page.

## Implemented behavior

- US QWERTY alphabetic mapping by physical scan-code position.
- M is immediately to the right of N.
- Base number row: `1 2 3 4 5 6 7 8 9 0`.
- Shift number row: `& é " ' ( - è _ ç à`.
- AltGr and Shift+AltGr match the approved shared table in `../docs/KEYMAP.md`.
- AltGr+G, AltGr+H and AltGr+B provide grave, circumflex and diaeresis dead keys.

## Windows test checklist

- [ ] Base QWERTY rows, including M immediately right of N.
- [ ] Number row without modifiers: `1 2 3 4 5 6 7 8 9 0`.
- [ ] Number row with Shift: `& é " ' ( - è _ ç à`.
- [ ] All 19 letter-key AltGr assignments.
- [ ] All Shift+AltGr assignments.
- [ ] Grave, circumflex, and diaeresis compositions and spacing accents.
- [ ] Verify the same output in a text editor after building and installing the package.

## Validation status

The source is checked by automated Python contract tests on both Ubuntu and Windows GitHub runners. These checks validate the shared mapping and KLC structure; they do not compile the file with MSKLC. Native MSKLC compilation and runtime behavior have not yet been verified.

- [ ] Open the source in MSKLC without warnings.
- [ ] Run the optional command-line source check.
- [ ] Run `build-layout.ps1` and verify the x86 DLL in `build/windows/x86`.
- [ ] Build the DLL and setup package.
- [ ] Install on a clean Windows 10 test account.
- [ ] Separately check Windows 11 compatibility if that platform is a target.
- [ ] Verify every alphabetic key.
- [ ] Verify all ten number-row keys with and without Shift.
- [ ] Verify all AltGr and Shift+AltGr assignments.
- [ ] Verify dead-key composition.
- [ ] Verify layout switching and uninstall.

Do not treat the Windows implementation as release-ready until every item above has been tested on Windows.
