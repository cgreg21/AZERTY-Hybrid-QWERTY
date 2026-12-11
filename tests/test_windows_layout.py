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
            "30": ("00a8@", "00a8"),  # B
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

    def test_dead_key_tables_are_present(self):
        for dead_key in ("DEADKEY 0060", "DEADKEY 005e", "DEADKEY 00a8"):
            with self.subTest(dead_key=dead_key):
                self.assertIn(dead_key, KLC)


if __name__ == "__main__":
    unittest.main()
