# AZERTY Hybrid QWERTY

A shared French-oriented keyboard layout for Linux XKB and Windows through Keyman.

## Layout contract

- Alphabetic keys follow US QWERTY by physical position.
- M is immediately to the right of N.
- Number row: 1 2 3 4 5 6 7 8 9 0.
- Shift number row: & é " ' ( - è _ ç à.
- AltGr and Shift+AltGr use docs/KEYMAP.md.

## Platforms

- Linux: XKB symbols in linux/.
- Windows 10/11: Keyman keyboard package in windows/keyman/.

Windows requires Keyman for Windows. The KMP package is not a standalone native Windows keyboard DLL.

GitHub Actions compiles the Keyman source into a KMx keyboard and KMP package and publishes them as an artifact. See windows/README.md.
