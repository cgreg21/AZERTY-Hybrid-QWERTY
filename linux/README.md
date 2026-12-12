# Linux (XKB)

The azerty_hybrid symbols file inherits the US QWERTY alphabet and overrides the number row and AltGr layer. The approved cross-platform assignments are documented in ../docs/KEYMAP.md.

## Install for a local X11 test

1. Copy azerty_hybrid to /usr/share/X11/xkb/symbols/.
2. Select it for a temporary X11 session: setxkbmap -layout azerty_hybrid.
3. Verify the number row, alphabet, AltGr mappings and dead-key behavior.

Wayland desktop integration and graphical layout selection still require validation on the target distribution.
