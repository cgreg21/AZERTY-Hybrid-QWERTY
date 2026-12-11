# Windows installer

## Requirements

- Windows 10 or later. Windows 11 runtime compatibility still needs verification.
- Microsoft Keyboard Layout Creator 1.4.
- Visual Studio 2022 Build Tools with the C++ x86/x64 tools.
- Inno Setup 6.

## Build

From the repository root, run PowerShell:

\`\`\`powershell
.\windows\build-installer.ps1
\`\`\`

The script builds x86 and AMD64 keyboard DLLs with MSKLC's \`kbdutool.exe\`,
then creates \`dist\AZERTY-Hybrid-QWERTY-Setup.exe\`.

The installer selects the DLL matching Windows architecture, copies it to the
Windows system directory, and registers the layout for French (France).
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

The build script verifies that both architecture-specific DLLs and the final
installer are produced. CI cannot currently run the proprietary MSKLC compiler
or execute an installation. Test on clean x86 and x64 Windows systems before
distribution. Windows on ARM is not supported.
