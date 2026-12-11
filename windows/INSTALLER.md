# Windows installer

## Requirements

- Windows 10 or later. Windows 11 runtime compatibility still needs verification.
- Microsoft Keyboard Layout Creator 1.4.
- Visual Studio 2022 Build Tools with the C++ x86/x64 tools.
- Inno Setup 6.

## Build

From the repository root, run PowerShell:

```powershell
.\windows\build-installer.ps1
```

The script uses MSKLC's `kbdutool.exe` to generate the layout C sources for x86
and AMD64. Visual Studio compiles the architecture-specific DLLs, then Inno
Setup creates `dist\AZERTY-Hybrid-QWERTY-Setup.exe`.

The installer selects the DLL matching Windows architecture, copies it to the
correct Windows system directory, and registers the layout for French (France).
Administrator rights are required.

## Install

1. Run the setup executable as administrator.
2. Open Settings → Time & language → Language & region.
3. Open French language options and add **AZERTY Hybrid QWERTY** if needed.
4. Switch layouts with the Windows input switcher. Sign out or restart if it
   does not appear immediately.

## Uninstall

Use Settings → Apps → Installed apps → AZERTY Hybrid QWERTY → Uninstall.
The uninstaller removes the registered layout and its keyboard DLL.

## Validation boundary

GitHub Actions validates the layout contract, PowerShell syntax, and the
source-build script's architecture contract. It does not execute MSKLC,
Visual Studio compilation, Inno Setup, or a Windows installation. Test on clean
x86 and x64 Windows systems before distribution. Windows on ARM is not
supported.
