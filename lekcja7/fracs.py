# ZADANIE 7.1
# W pliku fracs.py zdefiniować klasę Frac wraz z potrzebnymi metodami.
# Wykorzystać wyjątek ValueError do obsługi błędów w ułamkach.
# Dodać możliwości dodawania|odejmowania|mnożenia|dzielenia|porównywania liczb int
# do ułamków (działania lewostronne i prawostronne). Rozważyć możliwość włączenia
# liczb float do działań na ułamkach [Wskazówka: metoda float.as_integer_ratio()].
# Napisać kod testujący moduł fracs.


from math import gcd


def na_frac(other):
    if isinstance(other, Frac):
        return other
    if isinstance(other, int):
        return Frac(other, 1)
    if isinstance(other, float):
        para = other.as_integer_ratio()
        return Frac(para[0], para[1])
    raise ValueError("nieobslugiwany typ")


class Frac:
    """Klasa reprezentująca ułamki."""

    def __init__(self, x=0, y=1):
        if y == 0:
            raise ValueError("mianownik nie moze byc zerem")
        d = gcd(x, y)
        x = x // d
        y = y // d
        if y < 0:
            x = -x
            y = -y
        self.x = x
        self.y = y

    def __str__(self):
        if self.y == 1:
            return f"{self.x}"
        return f"{self.x}/{self.y}"

    def __repr__(self):
        return f"Frac({self.x}, {self.y})"

    def __eq__(self, other):
        other = na_frac(other)
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not self == other

    def __lt__(self, other):
        other = na_frac(other)
        return self.x * other.y < other.x * self.y

    def __le__(self, other):
        other = na_frac(other)
        return self.x * other.y <= other.x * self.y

    def __add__(self, other):
        other = na_frac(other)
        return Frac(self.x * other.y + other.x * self.y, self.y * other.y)

    __radd__ = __add__

    def __sub__(self, other):
        other = na_frac(other)
        return Frac(self.x * other.y - other.x * self.y, self.y * other.y)

    def __rsub__(self, other):
        return na_frac(other) - self

    def __mul__(self, other):
        other = na_frac(other)
        return Frac(self.x * other.x, self.y * other.y)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = na_frac(other)
        if other.x == 0:
            raise ValueError("nie mozna dzielic przez zero")
        return Frac(self.x * other.y, self.y * other.x)

    def __rtruediv__(self, other):
        return na_frac(other) / self

    def __pos__(self):
        return self

    def __neg__(self):
        return Frac(-self.x, self.y)

    def __invert__(self):
        return Frac(self.y, self.x)

    def __float__(self):
        return self.x / self.y

    def __hash__(self):
        return hash(float(self))


import unittest


class TestFrac(unittest.TestCase):

    def setUp(self):
        self.f1 = Frac(1, 2)
        self.f2 = Frac(1, 3)

    def test_init(self):
        self.assertEqual(Frac(2, 4), Frac(1, 2))
        self.assertEqual(Frac(1, -2), Frac(-1, 2))
        self.assertRaises(ValueError, Frac, 1, 0)

    def test_str(self):
        self.assertEqual(str(self.f1), "1/2")
        self.assertEqual(str(Frac(3, 1)), "3")

    def test_repr(self):
        self.assertEqual(repr(self.f1), "Frac(1, 2)")

    def test_eq(self):
        self.assertEqual(self.f1 == Frac(1, 2), True)
        self.assertEqual(self.f1 == self.f2, False)
        self.assertEqual(Frac(2, 1) == 2, True)

    def test_ne(self):
        self.assertEqual(self.f1 != self.f2, True)
        self.assertEqual(self.f1 != Frac(1, 2), False)

    def test_lt(self):
        self.assertEqual(self.f2 < self.f1, True)
        self.assertEqual(self.f1 < self.f2, False)
        self.assertEqual(self.f1 < 1, True)

    def test_le(self):
        self.assertEqual(self.f1 <= Frac(1, 2), True)
        self.assertEqual(self.f1 <= self.f2, False)

    def test_add(self):
        self.assertEqual(self.f1 + self.f2, Frac(5, 6))
        self.assertEqual(self.f1 + 1, Frac(3, 2))
        self.assertEqual(1 + self.f1, Frac(3, 2))

    def test_sub(self):
        self.assertEqual(self.f1 - self.f2, Frac(1, 6))
        self.assertEqual(self.f1 - 1, Frac(-1, 2))
        self.assertEqual(1 - self.f1, Frac(1, 2))

    def test_mul(self):
        self.assertEqual(self.f1 * self.f2, Frac(1, 6))
        self.assertEqual(self.f1 * 4, Frac(2, 1))
        self.assertEqual(4 * self.f1, Frac(2, 1))

    def test_truediv(self):
        self.assertEqual(self.f1 / self.f2, Frac(3, 2))
        self.assertEqual(self.f1 / 2, Frac(1, 4))
        self.assertRaises(ValueError, self.f1.__truediv__, 0)

    def test_rtruediv(self):
        self.assertEqual(2 / self.f1, Frac(4, 1))

    def test_float_dzialania(self):
        self.assertEqual(self.f1 + 0.5, Frac(1, 1))
        self.assertEqual(0.25 * self.f1, Frac(1, 8))

    def test_pos(self):
        self.assertEqual(+self.f1, Frac(1, 2))

    def test_neg(self):
        self.assertEqual(-self.f1, Frac(-1, 2))

    def test_invert(self):
        self.assertEqual(~self.f2, Frac(3, 1))
        self.assertRaises(ValueError, Frac(0, 1).__invert__)

    def test_float(self):
        self.assertEqual(float(self.f1), 0.5)

    def test_hash(self):
        self.assertEqual(hash(self.f1), hash(Frac(2, 4)))
        self.assertEqual(set([2]) == set([Frac(2)]), True)

    def tearDown(self):
        pass


if __name__ == '__main__':
    unittest.main()
