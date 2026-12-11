# Windows

The native Windows keyboard source is `azerty_hybrid.klc`, designed for Microsoft Keyboard Layout Creator (MSKLC).

Download: [Microsoft Keyboard Layout Creator 1.4](https://www.microsoft.com/en-us/download/details.aspx?id=102134). Microsoft lists Windows 10 among supported systems; Windows 11 is not listed, so compatibility there remains unverified.

## Build with MSKLC

1. Install and launch Microsoft Keyboard Layout Creator 1.4.
2. Open `azerty_hybrid.klc`.
3. Check the key assignments and dead-key tables in the visual editor.
4. Select **Project → Build DLL and Setup Package**.
5. Keep the generated setup package for local testing; do not distribute it until installation and removal have been verified.

## Implemented behavior

- US QWERTY alphabetic mapping by physical scan-code position.
- M is immediately to the right of N.
- Base number row: `1 2 3 4 5 6 7 8 9 0`.
- Shift number row: `& é " ' ( - è _ ç à`.
- AltGr and Shift+AltGr match the approved shared table in `../docs/KEYMAP.md`.
- AltGr+G, AltGr+H and AltGr+B provide grave, circumflex and diaeresis dead keys.

## Validation status

The source is checked by automated Python contract tests on both Ubuntu and Windows GitHub runners. These checks validate the shared mapping and KLC structure; they do not compile the file with MSKLC. Native MSKLC compilation and runtime behavior have not yet been verified.

- [ ] Open the source in MSKLC without warnings.
- [ ] Build the DLL and setup package.
- [ ] Install on a clean Windows 10 test account.
- [ ] Separately check Windows 11 compatibility if that platform is a target.
- [ ] Verify every alphabetic key.
- [ ] Verify all ten number-row keys with and without Shift.
- [ ] Verify all AltGr and Shift+AltGr assignments.
- [ ] Verify dead-key composition.
- [ ] Verify layout switching and uninstall.

Do not treat the Windows implementation as release-ready until every item above has been tested on Windows.
