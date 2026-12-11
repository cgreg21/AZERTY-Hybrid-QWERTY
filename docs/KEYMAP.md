# Shared keymap and acceptance criteria

This document is the platform-independent source of truth.

## Alphabetic layout

Use the standard US QWERTY arrangement by physical key position. In particular, **M is immediately to the right of N** on the bottom letter row.

The physical keycaps can be rearranged to match the desired legends; software mapping is determined by the keyboard's physical scan positions, not by the printed legends.

## Number row

| Key position | Base | Shift |
|---|---|---|
| AE01 | 1 | & |
| AE02 | 2 | é |
| AE03 | 3 | " |
| AE04 | 4 | ' |
| AE05 | 5 | ( |
| AE06 | 6 | - |
| AE07 | 7 | è |
| AE08 | 8 | _ |
| AE09 | 9 | ç |
| AE10 | 0 | à |

## Modifiers

- Base layer: QWERTY letters and direct digits.
- Shift: uppercase letters and the number-row symbols above.
- AltGr: secondary characters; exact assignments still need to be agreed and tested.
- Shift+AltGr: optional tertiary characters, only where useful.

## Acceptance criteria

1. Windows and Linux produce the same output for each physical key and modifier combination.
2. Number row matches the table exactly.
3. M is in the QWERTY position immediately right of N.
4. French accents remain available without breaking common programming symbols.
5. Platform-specific installers and removal instructions are tested before release.
