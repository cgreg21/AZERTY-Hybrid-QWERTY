#define ProductName "AZERTY Hybrid QWERTY"
#define ProductVersion "1.0.0"
#define LayoutDll "azerty_hybrid.dll"

[Setup]
AppId={{A7B3D9C1-6F24-4D85-9A31-2C0E7B4F1D60}
AppName={#ProductName}
AppVersion={#ProductVersion}
AppPublisher=AZERTY Hybrid QWERTY
DefaultDirName={autopf}\AZERTY Hybrid QWERTY
DisableProgramGroupPage=yes
PrivilegesRequired=admin
ArchitecturesAllowed=x86 x64
ArchitecturesInstallIn64BitMode=x64
OutputBaseFilename=AZERTY-Hybrid-QWERTY-Setup
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
UninstallDisplayName={#ProductName}

[Files]
Source: "..\build\windows\x86\{#LayoutDll}"; DestDir: "{sys}"; Flags: ignoreversion 32bit; Check: not Is64BitInstallMode
Source: "..\build\windows\x64\{#LayoutDll}"; DestDir: "{sys}"; Flags: ignoreversion 64bit; Check: Is64BitInstallMode

[Registry]
Root: HKLM; Subkey: "SYSTEM\CurrentControlSet\Control\Keyboard Layouts\A000040C"; ValueType: string; ValueName: "Layout File"; ValueData: "{#LayoutDll}"; Flags: uninsdeletekey
Root: HKLM; Subkey: "SYSTEM\CurrentControlSet\Control\Keyboard Layouts\A000040C"; ValueType: string; ValueName: "Layout Text"; ValueData: "{#ProductName}"
Root: HKLM; Subkey: "SYSTEM\CurrentControlSet\Control\Keyboard Layouts\A000040C"; ValueType: string; ValueName: "Layout Display Name"; ValueData: "@{sys}\{#LayoutDll},-1000"
Root: HKLM; Subkey: "SYSTEM\CurrentControlSet\Control\Keyboard Layouts\A000040C"; ValueType: string; ValueName: "Layout Id"; ValueData: "00C0"

[UninstallDelete]
Type: files; Name: "{sys}\{#LayoutDll}"
