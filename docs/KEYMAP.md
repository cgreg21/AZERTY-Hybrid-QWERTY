# Shared keymap and acceptance criteria

This document is the platform-independent source of truth.

## Alphabetic layout

Use standard US QWERTY output by physical key position. The physical **M** key is immediately to the right of **N** on the bottom letter row. The alphabetic mapping is independent of the keycap legends.

## Number row

| Physical key | No modifier | Shift |
|---|---:|---:|
| 1 | 1 | & |
| 2 | 2 | é |
| 3 | 3 | " |
| 4 | 4 | ' |
| 5 | 5 | ( |
| 6 | 6 | - |
| 7 | 7 | è |
| 8 | 8 | _ |
| 9 | 9 | ç |
| 0 | 0 | à |

## Modifiers

- Base layer: QWERTY letters and direct digits.
- Shift: uppercase letters and the number-row symbols above.
- AltGr: secondary characters. The Linux draft assigns common French characters to mnemonic letter positions; Windows must mirror these assignments.
- Shift+AltGr: uppercase variants where available.

## Physical keycap changes

For a conventional French AZERTY ISO keyboard, rearrange only the letter keycaps needed to display the QWERTY arrangement, including moving **M** to the key immediately right of **N**. Keycap legends do not determine scan codes; the software layout is selected independently.

## Acceptance criteria

1. Windows and Linux produce the same output for each physical key and modifier combination.
2. Number row matches the table exactly.
3. M outputs m at the physical position immediately right of N.
4. French accents remain available through AltGr.
5. Platform-specific installers and removal instructions are tested before release.
