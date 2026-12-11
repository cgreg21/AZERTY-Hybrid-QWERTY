# Windows

The Windows implementation will be a native keyboard layout generated with Microsoft Keyboard Layout Creator (MSKLC).

## Required behavior

- US QWERTY alphabetic mapping by physical key position.
- Base number row: `1 2 3 4 5 6 7 8 9 0`.
- Shift number row: `& é " ' ( - è _ ç à`.
- AltGr must mirror the French character assignments documented in `docs/KEYMAP.md` and the Linux XKB source.
- M must output at the physical key immediately to the right of N.

## Build status

The native MSKLC source and installer are not yet included. No placeholder installer is shipped. The Windows source will be added only after the shared AltGr map is frozen, so that both platforms stay identical.

## Validation checklist

- [ ] Create and build the native layout with MSKLC.
- [ ] Install on a clean Windows 10/11 test account.
- [ ] Verify every alphabetic key.
- [ ] Verify all ten number-row keys with and without Shift.
- [ ] Verify AltGr and Shift+AltGr.
- [ ] Verify layout switching and uninstall.
