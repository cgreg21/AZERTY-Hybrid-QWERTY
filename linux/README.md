# Linux (XKB)

The `azerty_hybrid` symbols file inherits the US QWERTY alphabet and overrides the number row and AltGr layer.

## Number row

- No modifier: `1 2 3 4 5 6 7 8 9 0`
- Shift: `& é " ' ( - è _ ç à`

## AltGr draft

The current XKB draft exposes common French characters through mnemonic positions, including AltGr+A (à), AltGr+E (é), AltGr+C (ç) and AltGr+U (ù). Other assignments are documented in the symbols file and remain subject to cross-platform verification.

## Install for a local X11 test

1. Back up the system symbols directory if needed.
2. Copy `azerty_hybrid` to `/usr/share/X11/xkb/symbols/`.
3. Select the layout for a temporary X11 session:

   ```sh
   setxkbmap -layout azerty_hybrid
   ```

4. Verify the number row, alphabet and AltGr mappings before making it permanent.

GNOME/KDE graphical selection may require an XKB rules entry. Wayland behavior and graphical integration have not yet been validated. Do not treat this draft as a release-ready package.
