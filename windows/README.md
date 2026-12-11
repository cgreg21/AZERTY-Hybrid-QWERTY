# Windows

The Windows implementation must be generated as a native keyboard layout with Microsoft Keyboard Layout Creator (MSKLC), then packaged as an installer.

## Required behavior

- US QWERTY alphabetic mapping.
- Base number row: `1 2 3 4 5 6 7 8 9 0`.
- Shift number row: `& é " ' ( - è _ ç à`.
- AltGr reserved for secondary characters.

## Build status

The native MSKLC source and installer are not yet included. This folder intentionally does not ship a placeholder installer or an unverified layout file.

## Validation checklist

- [ ] Build the layout with MSKLC.
- [ ] Install on a clean Windows 10/11 test account.
- [ ] Verify every alphabetic key.
- [ ] Verify all ten number-row keys with and without Shift.
- [ ] Verify AltGr and dead keys.
- [ ] Verify layout switching and uninstall.
