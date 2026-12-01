# ZADANIE 7.6
# Stworzyć następujące iteratory nieskończone:
# (a) zwracający 0, 1, 0, 1, 0, 1, ...,
# (b) zwracający przypadkowo jedną wartość z ("N", "E", "S", "W")
# [błądzenie przypadkowe na sieci kwadratowej 2D],
# (c) zwracający 0, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 6, ... [numery dni tygodnia].


import itertools
import random


class Kierunki:

    def __iter__(self):
        return self

    def __next__(self):
        return random.choice(("N", "E", "S", "W"))


it_a = itertools.cycle([0, 1])
it_b = Kierunki()
it_c = itertools.cycle(range(7))

wynik_a = []
wynik_b = []
wynik_c = []
for i in range(14):
    wynik_a.append(next(it_a))
    wynik_b.append(next(it_b))
    wynik_c.append(next(it_c))

print("iterator (a):", wynik_a)
print("iterator (b):", wynik_b)
print("iterator (c):", wynik_c)


assert wynik_a == [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
for kierunek in wynik_b:
    assert kierunek in ("N", "E", "S", "W")
assert wynik_c == [0, 1, 2, 3, 4, 5, 6, 0, 1, 2, 3, 4, 5, 6]
