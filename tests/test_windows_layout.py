from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
KLC = (ROOT / "windows" / "azerty_hybrid.klc").read_text(encoding="utf-8")


def layout_rows():
    rows = {}
    in_layout = False
    for line in KLC.splitlines():
        stripped = line.strip()
        if stripped == "LAYOUT":
            in_layout = True
            continue
        if not in_layout or not stripped or stripped.startswith("//"):
            continue
        if stripped.startswith("DEADKEY"):
            break
        fields = stripped.split()
        if len(fields) == 8 and re.fullmatch(r"[0-9a-fA-F]{2}", fields[0]):
            rows[fields[0].lower()] = fields[1:]
    return rows


class WindowsLayoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = layout_rows()

    def test_klc_uses_windows_line_endings(self):
        raw = (ROOT / "windows" / "azerty_hybrid.klc").read_bytes()
        self.assertIn(b"\r\n", raw)
        self.assertNotIn(b"\n", raw.replace(b"\r\n", b""))

    def test_number_row_matches_shared_contract(self):
        expected = {
            "02": ["1", "0", "0031", "0026", "-1", "-1", "-1"],
            "03": ["2", "0", "0032", "00e9", "-1", "00b2", "00c9"],
            "04": ["3", "0", "0033", "0022", "-1", "00b3", "-1"],
            "05": ["4", "0", "0034", "0027", "-1", "00a7", "-1"],
            "06": ["5", "0", "0035", "0028", "-1", "007b", "-1"],
            "07": ["6", "0", "0036", "002d", "-1", "007c", "-1"],
            "08": ["7", "0", "0037", "00e8", "-1", "0060", "00c8"],
            "09": ["8", "0", "0038", "005f", "-1", "005c", "-1"],
            "0a": ["9", "0", "0039", "00e7", "-1", "005e", "00c7"],
            "0b": ["0", "0", "0030", "00e0", "-1", "0040", "00c0"],
        }
        for scan_code, values in expected.items():
            with self.subTest(scan_code=scan_code):
                self.assertEqual(self.rows.get(scan_code), values)

    def test_altgr_assignments_match_shared_contract(self):
        expected = {
            "1e": ("00e0", "00c0"),  # A
            "12": ("00e9", "00c9"),  # E
            "2e": ("00e7", "00c7"),  # C
            "16": ("00f9", "00d9"),  # U
            "17": ("00ee", "00ce"),  # I
            "18": ("0153", "0152"),  # O
            "19": ("00a7", "00a7"),  # P
            "13": ("00ae", "2122"),  # R
            "1f": ("00df", "00a7"),  # S
            "21": ("00e6", "00c6"),  # F
            "22": ("0060@", "0060"),  # G
            "23": ("005e@", "005e"),  # H
            "24": ("00ea", "00ca"),  # J
            "25": ("00e2", "00c2"),  # K
            "26": ("00fb", "00db"),  # L
            "2c": ("00ab", "003c"),  # Z
            "2d": ("00bb", "003e"),  # X
            "30": ("00a4@", "00a4"),  # B
            "31": ("00f1", "00d1"),  # N
        }
        for scan_code, levels in expected.items():
            with self.subTest(scan_code=scan_code):
                row = self.rows[scan_code]
                self.assertEqual((row[5], row[6]), levels)


    def test_alphabetic_rows_are_qwerty_by_physical_position(self):
        expected = {
            "10": "QWERTYUIOP",
            "1e": "ASDFGHJKL",
            "2c": "ZXCVBNM",
        }
        for first_scan, letters in expected.items():
            start = int(first_scan, 16)
            for offset, letter in enumerate(letters):
                scan_code = f"{start + offset:02x}"
                with self.subTest(scan_code=scan_code, letter=letter):
                    row = self.rows[scan_code]
                    self.assertEqual(row[:4], [letter, "1", f"{ord(letter.lower()):04x}", f"{ord(letter):04x}"])

    def test_bottom_row_places_m_immediately_after_n(self):
        self.assertEqual(self.rows["31"][:3], ["N", "1", "006e"])
        self.assertEqual(self.rows["32"][:3], ["M", "1", "006d"])


    def test_klc_declares_supported_shift_states(self):
        lines = KLC.splitlines()
        start = lines.index("SHIFTSTATE") + 1
        end = lines.index("LAYOUT")
        states = [
            line.split()[0]
            for line in lines[start:end]
            if line.strip() and not line.lstrip().startswith("//")
        ]
        self.assertEqual(states, ["0", "1", "2", "6", "7"])

    def test_layout_rows_match_declared_shift_states(self):
        in_layout = False
        scan_codes = set()
        expected_columns = 3 + 5

        for line in KLC.splitlines():
            stripped = line.strip()
            if stripped == "LAYOUT":
                in_layout = True
                continue
            if not in_layout:
                continue
            if stripped.startswith("DEADKEY"):
                break
            if not stripped or stripped.startswith("//"):
                continue

            fields = stripped.split()
            self.assertEqual(len(fields), expected_columns, stripped)
            self.assertRegex(fields[0], r"^[0-9a-fA-F]{2}$")
            self.assertIn(fields[2], {"0", "1"})
            self.assertNotIn(fields[0].lower(), scan_codes)
            scan_codes.add(fields[0].lower())

            for value in fields[3:]:
                self.assertRegex(value, r"^(?:-1|[0-9a-fA-F]{4}@?)$")

        self.assertTrue(scan_codes)

    def test_every_dead_key_marker_has_a_composition_table(self):
        defined = set(re.findall(r"^DEADKEY\s+([0-9a-fA-F]{4})$", KLC, re.MULTILINE))
        used = set(re.findall(r"\b([0-9a-fA-F]{4})@", KLC.split("DEADKEY", 1)[0]))
        self.assertEqual(used, defined)

    def test_dead_key_composition_rows_are_valid(self):
        lines = KLC.splitlines()
        for index, line in enumerate(lines):
            if not line.startswith("DEADKEY "):
                continue

            pairs = []
            for entry in lines[index + 1:]:
                stripped = entry.strip()
                if not stripped:
                    if pairs:
                        break
                    continue
                if stripped.startswith("KEYNAME"):
                    break
                fields = stripped.split()
                self.assertEqual(len(fields), 2, stripped)
                for value in fields:
                    self.assertRegex(value, r"^[0-9a-fA-F]{4}$")
                pairs.append(fields[0])

            self.assertTrue(pairs, line)
            self.assertEqual(len(pairs), len(set(pairs)), line)

    def test_locale_and_required_sections_match_french_windows_layout(self):
        self.assertIn('KBD Layout01 "AZERTY Hybrid QWERTY"', KLC)
        self.assertIn('LOCALENAME "fr-FR"', KLC)
        self.assertIn('LOCALEID "0000040c"', KLC)
        self.assertIn('VERSION 1.0', KLC)

        required_sections = (
            "SHIFTSTATE",
            "LAYOUT",
            "DEADKEY 005e",
            "DEADKEY 0060",
            "DEADKEY 00a4",
            "KEYNAME",
            "KEYNAME_EXT",
            "KEYNAME_DEAD",
            "DESCRIPTIONS",
            "LANGUAGENAMES",
            "ENDKBD",
        )
        positions = [KLC.index(section) for section in required_sections]
        self.assertEqual(positions, sorted(positions))


    def test_dead_key_compositions_match_shared_contract(self):
        expected = {
            "0060": {
                "0061": "00e0", "0041": "00c0",
                "0065": "00e8", "0045": "00c8",
                "0069": "00ec", "0049": "00cc",
                "006f": "00f2", "004f": "00d2",
                "0075": "00f9", "0055": "00d9",
                "0060": "0060", "0020": "0060",
            },
            "005e": {
                "0061": "00e2", "0041": "00c2",
                "0065": "00ea", "0045": "00ca",
                "0069": "00ee", "0049": "00ce",
                "006f": "00f4", "004f": "00d4",
                "0075": "00fb", "0055": "00db",
                "005e": "005e", "0020": "005e",
            },
            "00a4": {
                "0061": "00e4", "0041": "00c4",
                "0065": "00eb", "0045": "00cb",
                "0069": "00ef", "0049": "00cf",
                "006f": "00f6", "004f": "00d6",
                "0075": "00fc", "0055": "00dc",
                "0079": "00ff", "0059": "0178", "00a4": "00a4", "0020": "00a4",
            },
        }
        actual = {}
        lines = KLC.splitlines()
        for index, line in enumerate(lines):
            match = re.fullmatch(r"DEADKEY ([0-9a-fA-F]{4})", line)
            if not match:
                continue
            pairs = {}
            for entry in lines[index + 1:]:
                if not entry.strip():
                    if pairs:
                        break
                    continue
                if entry.startswith("KEYNAME"):
                    break
                fields = entry.split()
                self.assertEqual(len(fields), 2, entry)
                pairs[fields[0].lower()] = fields[1].lower()
            actual[match.group(1).lower()] = pairs

        self.assertEqual(actual, expected)

    def test_dead_key_tables_are_sorted_by_character_code(self):
        codes = re.findall(r"^DEADKEY ([0-9a-fA-F]{4})$", KLC, re.MULTILINE)
        self.assertEqual(codes, sorted(codes, key=lambda value: int(value, 16)))

    def test_dead_key_tables_are_present(self):
        for dead_key in ("DEADKEY 005e", "DEADKEY 0060", "DEADKEY 00a4"):
            with self.subTest(dead_key=dead_key):
                self.assertIn(dead_key, KLC)


    def test_installer_builds_both_architectures_from_generated_sources(self):
        script = (ROOT / "windows" / "build-installer.ps1").read_text(encoding="utf-8")
        self.assertIn("& $tool -u -s -w $KbdToolFlag $klc", script)
        self.assertIn("Build-KeyboardDll 'x86' '-x'", script)
        self.assertIn("Build-KeyboardDll 'x64' '-m'", script)
        self.assertIn("vcvarsall.bat", script)
        self.assertIn("link /nologo /DLL", script)

    def test_windows_build_script_targets_the_expected_x86_dll(self):
        script = (ROOT / "windows" / "build-layout.ps1").read_text(encoding="utf-8")
        self.assertIn("& $tool -w -u -x $tempLayout", script)
        self.assertIn("$dll = Join-Path $tempDirectory 'azerty_hybrid.dll'", script)
        self.assertIn("Test-Path -LiteralPath $dll -PathType Leaf", script)
        self.assertNotIn("$dll = Get-ChildItem", script)


if __name__ == "__main__":
    unittest.main()
