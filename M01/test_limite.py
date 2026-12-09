"""L1. Esegui i quattro test dalla cartella che contiene banco.py.

python -m unittest -v test_banco test_limite
"""
from unittest import TestCase, main

from banco import entro_limite


class AltriLimiti(TestCase):
    def test_parametro(self):
        with self.subTest(secondi=31, limite=30):
            self.assertIs(entro_limite(31, 30), False)
        with self.subTest(secondi=90, limite=120):
            self.assertIs(entro_limite(90, 120), True)
        with self.subTest(secondi=-1, limite=30):
            self.assertIs(entro_limite(-1, 30), False)


if __name__ == "__main__":
    main(verbosity=2)
