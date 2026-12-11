# AZERTY Hybrid QWERTY

A shared French-oriented keyboard layout for Windows and Linux.

## Layout contract

- Alphabetic keys follow the **US QWERTY** arrangement.
- The physical **M** key is in the QWERTY position immediately to the right of **N**.
- The number row keeps the French AZERTY symbol layer, but reverses the usual AZERTY Shift behavior:
  - no modifier: `1 2 3 4 5 6 7 8 9 0`
  - Shift: `& é " ' ( - è _ ç à`
- AltGr provides secondary characters as documented in `docs/KEYMAP.md`.
- Windows and Linux implementations must produce the same characters from the same physical key positions.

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

## Repository structure

- `linux/`: XKB symbols and installation notes.
- `windows/`: Windows implementation notes; native MSKLC source is not yet available.
- `docs/`: shared keymap reference and acceptance criteria.
- `tests/`: automated layout-contract tests.
- `scripts/`: local validation helpers.

## Status

- Linux XKB source: draft; automated compilation is configured in GitHub Actions.
- Windows MSKLC source and installer: not yet implemented.
- AltGr assignments: documented proposal, not yet frozen across platforms.

Do not treat either platform as release-ready until its native layout, installation, and removal procedures have been tested.
