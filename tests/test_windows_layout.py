from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
KEYMAN = (ROOT / "windows/keyman/source/azerty_hybrid.kmn").read_text(encoding="utf-8")
XKB = (ROOT / "linux/azerty_hybrid").read_text(encoding="utf-8")


class KeymanLayoutTests(unittest.TestCase):
    def test_positional_qwerty_metadata(self):
        self.assertIn("store(&MnemonicLayout) '0'", KEYMAN)
        self.assertIn("store(&Name) 'AZERTY Hybrid QWERTY'", KEYMAN)

    def test_number_row(self):
        expected = [("1","1","&"),("2","2","é"),("3","3",'"'),("4","4","'"),("5","5","("),("6","6","-"),("7","7","è"),("8","8","_"),("9","9","ç"),("0","0","à")]
        for key, base, shifted in expected:
            with self.subTest(key=key):
                self.assertIn(f"+ [K_{key}] > '{base}'", KEYMAN)
                if key == "4":
                    self.assertIn("+ [SHIFT K_4] > \"\'\"", KEYMAN)
                else:
                    self.assertIn(f"+ [SHIFT K_{key}] > '{shifted}'", KEYMAN)

    def test_altgr_letters(self):
        expected = {"A":("à","À"),"E":("é","É"),"C":("ç","Ç"),"U":("ù","Ù"),"I":("î","Î"),"O":("œ","Œ"),"P":("§","§"),"R":("®","™"),"S":("ß","§"),"F":("æ","Æ"),"J":("ê","Ê"),"K":("â","Â"),"L":("û","Û"),"Z":("«","<"),"X":("»",">"),"N":("ñ","Ñ")}
        for key, (lower, upper) in expected.items():
            with self.subTest(key=key):
                self.assertIn(f"+ [RALT K_{key}] > '{lower}'", KEYMAN)
                self.assertIn(f"+ [RALT SHIFT K_{key}] > '{upper}'", KEYMAN)

    def test_dead_keys(self):
        for key, name, spacing in (("G","grave","`"),("H","circumflex","^"),("B","diaeresis","¨")):
            with self.subTest(key=key):
                self.assertIn(f"+ [RALT K_{key}] > deadkey({name})", KEYMAN)
                self.assertIn(f"+ [RALT SHIFT K_{key}] > '{spacing}'", KEYMAN)
                self.assertIn(f"deadkey({name}) + ' ' > '{spacing}'", KEYMAN)

    def test_package_and_linux_source(self):
        package = (ROOT / "windows/keyman/source/azerty_hybrid.kps").read_text(encoding="utf-8")
        self.assertIn("azerty_hybrid.kmx", package)
        self.assertIn("<ID>azerty_hybrid</ID>", package)
        self.assertIn('include "us(basic)"', XKB)
        self.assertIn('include "level3(ralt_switch)"', XKB)


if __name__ == "__main__":
    unittest.main()
