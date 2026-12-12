# Windows — Keyman

The Windows implementation uses Keyman Developer 18+ and the cross-platform kmc compiler. The previous MSKLC implementation has been removed.

## Build

Install Node.js 20 or later, then run:

    npm install --global @keymanapp/kmc
    kmc build windows/keyman/source/azerty_hybrid.kmn -o windows/keyman/build/azerty_hybrid.kmx
    kmc build windows/keyman/source/azerty_hybrid.kps -o dist/AZERTY-Hybrid-QWERTY.kmp

The KMP package installs the KMx keyboard into Keyman for Windows. The Keyman runtime must already be installed. This is not a standalone Windows keyboard DLL and does not appear in Windows keyboard settings without Keyman.

## Install

1. Install Keyman for Windows from https://keyman.com/windows/.
2. Open dist/AZERTY-Hybrid-QWERTY.kmp.
3. Select AZERTY Hybrid QWERTY in Keyman Configuration.
4. To remove it, uninstall the package in Keyman Configuration.

The positional alphabet, number row, AltGr and dead-key behavior follow docs/KEYMAP.md.

GitHub Actions compiles the KMN and KPS files and uploads the KMP/KMX artifacts. Manual installation and functional testing on Windows 11 are still required.
