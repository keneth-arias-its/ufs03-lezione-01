"""L1. Eseguire con python -m unittest -v test_banco."""
import unittest
from banco import entro_limite

class Banco(unittest.TestCase):
    def test_vicini(self):
        self.assertIs(entro_limite(59,60),True)
        self.assertIs(entro_limite(61,60),False)

    def test_confine(self):
        self.assertIs(entro_limite(60,60),True)
        self.assertIs(entro_limite(30,30),True)

if __name__ == "__main__":
    unittest.main()
