import unittest
from Calculadora import Calculadora

class TestCalculadora(unittest.TestCase):

    def test_somar(self):
        self.assertEqual(Calculadora.Somar(5, 3), 8)
        self.assertEqual(Calculadora.Somar(-2, 10), 8)

    def test_subtrair(self):
        self.assertEqual(Calculadora.Subtrair(10, 3), 7)
        self.assertEqual(Calculadora.Subtrair(5, 10), -5)

    def test_multiplicar(self):
        self.assertEqual(Calculadora.Multiplicar(4, 3), 12)
        self.assertEqual(Calculadora.Multiplicar(-2, 5), -10)

    def test_dividir(self):
        self.assertEqual(Calculadora.Dividir(10, 2), 5)
        self.assertEqual(Calculadora.Dividir(9, 3), 3)

        self.assertEqual(
            Calculadora.Dividir(5, 0),
            "o número do divisor é inválido"
        )

    def test_verificar_numero_par(self):
        self.assertTrue(Calculadora.VerificarNumeroPar(4))
        self.assertFalse(Calculadora.VerificarNumeroPar(7))


if __name__ == '__main__':
    unittest.main()