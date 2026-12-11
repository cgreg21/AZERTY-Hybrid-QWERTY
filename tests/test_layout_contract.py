from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SYMBOLS = (ROOT / "linux" / "azerty_hybrid").read_text(encoding="utf-8")


class LayoutContractTests(unittest.TestCase):
    def assert_key_mapping(self, key, mapping):
        expected = f"key <{key}> {{ {mapping} }};"
        self.assertIn(expected, SYMBOLS)

    def test_number_row_is_exact(self):
        expected = {
            "AE01": "[ 1, ampersand ]",
            "AE02": "[ 2, eacute, twosuperior, Eacute ]",
            "AE03": '[ 3, quotedbl, threesuperior ]',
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
                self.assert_key_mapping(key, mapping)


    def test_number_row_altgr_matches_windows(self):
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
                self.assert_key_mapping(key, mapping)

    def test_qwerty_and_altgr_are_enabled(self):
        self.assertIn('include "us(basic)"', SYMBOLS)
        self.assertIn('include "level3(ralt_switch)"', SYMBOLS)
        expected = {
            "AC01": "[ a, A, agrave, Agrave ]",
            "AD03": "[ e, E, eacute, Eacute ]",
            "AB03": "[ c, C, ccedilla, Ccedilla ]",
            "AD07": "[ u, U, ugrave, Ugrave ]",
            "AD08": "[ i, I, icircumflex, Icircumflex ]",
            "AD09": "[ o, O, oe, OE ]",
            "AD10": "[ p, P, paragraph, section ]",
            "AD04": "[ r, R, registered, trademark ]",
            "AC02": "[ s, S, ssharp, section ]",
            "AC04": "[ f, F, ae, AE ]",
            "AC05": "[ g, G, dead_grave, grave ]",
            "AC06": "[ h, H, dead_circumflex, asciicircum ]",
            "AC07": "[ j, J, ecircumflex, Ecircumflex ]",
            "AC08": "[ k, K, acircumflex, Acircumflex ]",
            "AC09": "[ l, L, ucircumflex, Ucircumflex ]",
            "AB01": "[ z, Z, guillemotleft, less ]",
            "AB02": "[ x, X, guillemotright, greater ]",
            "AB05": "[ b, B, dead_diaeresis, diaeresis ]",
            "AB06": "[ n, N, ntilde, Ntilde ]",
        }
        for key, mapping in expected.items():
            with self.subTest(key=key):
                self.assert_key_mapping(key, mapping)


if __name__ == "__main__":
    unittest.main()
