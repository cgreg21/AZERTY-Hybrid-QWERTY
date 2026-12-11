from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SYMBOLS = (ROOT / "linux" / "azerty_hybrid").read_text(encoding="utf-8")

class LayoutContractTests(unittest.TestCase):
    def test_number_row_is_exact(self):
        expected = {
            "AE01": "[ 1, ampersand ]",
            "AE02": "[ 2, eacute, twosuperior, Eacute ]",
            "AE03": "[ 3, quotedbl, threesuperior ]",
            "AE04": "[ 4, apostrophe, section ]",
            "AE05": "[ 5, parenleft, braceleft ]",
            "AE06": "[ 6, minus, bar ]",
            "AE07": "[ 7, egrave, grave, Egrave ]",
            "AE08": "[ 8, underscore, backslash ]",
            "AE09": "[ 9, ccedilla, asciicircum, Ccedilla ]",
            "AE10": "[ 0, agrave, at, Agrave ]",
        }
        for key, mapping in expected.items():
            with self.subTest(key=key):
                self.assertIn(f"key <{key}> {{ {mapping} }};", SYMBOLS)

    def test_qwerty_and_french_altgr_are_present(self):
        self.assertIn('include "us(basic)"', SYMBOLS)
        for mapping in (
            "key <AC01> { [ a, A, agrave, Agrave ] };",
            "key <AD03> { [ e, E, eacute, Eacute ] };",
            "key <AB03> { [ c, C, ccedilla, Ccedilla ] };",
            "key <AD07> { [ u, U, ugrave, Ugrave ] };",
        ):
            self.assertIn(mapping, SYMBOLS)

if __name__ == "__main__":
    unittest.main()
