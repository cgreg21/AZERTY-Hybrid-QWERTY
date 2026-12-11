# Linux (XKB)

The symbols file is `azerty_hybrid` and defines the shared number-row behavior while inheriting the standard US QWERTY alphabet.

## Install for a local test

1. Copy `azerty_hybrid` to `/usr/share/X11/xkb/symbols/`.
2. Make a backup of the file before replacing or updating it.
3. Test the symbols with an XKB-aware session. On X11, the layout can be selected with:

   ```sh
   setxkbmap -layout azerty_hybrid
   ```

4. Verify the number row and all alphabetic keys before making the layout permanent.

For GNOME/KDE integration, a rules entry may also be required so the layout appears in the graphical input-source selector. Wayland session behavior must be checked separately.

## Current limitations

- The initial symbols file provides the QWERTY alphabet and requested number row.
- AltGr layers and French dead-key behavior are not finalized yet.
- Installation and selection through graphical settings are not yet automated.
- Do not treat this initial file as a fully validated distribution package.
