# Shared keymap and acceptance criteria

This document is the platform-independent source of truth. The AltGr assignments below are approved for both Windows and Linux.

## Alphabetic layout

Use standard US QWERTY output by physical key position. The physical **M** key is immediately to the right of **N** on the bottom letter row. Keycap legends do not determine scan codes.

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

## Number-row AltGr

The number-row AltGr levels are also part of the shared contract. A dash means no character is assigned.

| Physical key | AltGr | Shift+AltGr |
|---|---|---|
| 1 | — | — |
| 2 | ² | É |
| 3 | ³ | — |
| 4 | § | — |
| 5 | { | — |
| 6 | \| | — |
| 7 | ` | È |
| 8 | \\ | — |
| 9 | ^ | Ç |
| 0 | @ | À |

## AltGr layer

Right Alt activates AltGr.

| Physical key | AltGr | Shift+AltGr |
|---|---|---|
| A | à | À |
| E | é | É |
| C | ç | Ç |
| U | ù | Ù |
| I | î | Î |
| O | œ | Œ |
| P | § | § |
| R | ® | ™ |
| S | ß | § |
| F | æ | Æ |
| G | dead grave | grave |
| H | dead circumflex | ^ |
| J | ê | Ê |
| K | â | Â |
| L | û | Û |
| Z | « | < |
| X | » | > |
| B | dead diaeresis | diaeresis |
| N | ñ | Ñ |

Dead-key behavior:

- AltGr+G is a dead grave accent; it composes with vowels (for example, ` + a = à).
- AltGr+H is a dead circumflex; it composes with vowels (for example, ^ + e = ê).
- AltGr+B is a dead diaeresis; it composes with supported vowels and y (for example, ¨ + u = ü).
- Shift+AltGr on these keys emits the corresponding spacing accent.

## Modifiers

- Base layer: QWERTY letters and direct digits.
- Shift: uppercase letters and the number-row symbols above.
- AltGr: secondary characters listed above.
- Shift+AltGr: uppercase variants or the explicitly listed alternate symbol.

## Physical keycap changes

For a conventional French AZERTY ISO keyboard, rearrange the letter keycaps to display QWERTY, including moving **M** to the key immediately right of **N**. The software layout is selected independently.

## Acceptance criteria

1. Windows and Linux produce the same output for each physical key and modifier combination.
2. Number row matches the table exactly.
3. M outputs m at the physical position immediately right of N.
4. French accents remain available through AltGr and the documented dead keys.
5. Platform-specific installers and removal instructions are tested before release.
