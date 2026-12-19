import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from tekoaly_parannettu import TekoalyParannettu


class TekoalyParannettuTest(unittest.TestCase):
    def test_valitsee_vastasiirron_eniten_ennustetylle_siirrolle(self):
        muistot = (
            ("k", "k", "s", "k", "s", "k", "s", "k", "s", "k"),
            ("p", "p", "s", "p", "s", "p", "s", "p", "s", "p"),
        )

        for muisti in muistot:
            with self.subTest(viimeisin_siirto=muisti[-1]):
                tekoaly = TekoalyParannettu(len(muisti))
                for siirto in muisti:
                    tekoaly.aseta_siirto(siirto)

                self.assertEqual(tekoaly.anna_siirto(), "k")


if __name__ == "__main__":
    unittest.main()
