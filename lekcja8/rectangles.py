# ZADANIE 8.1
# Wzbogacić klasę Rectangle o nowe funkcjonalności (plik rectangles.py).
# Stworzyć metodę klasy o nazwie from_points, która pozwoli utworzyć prostokąt
# z listy lub krotki zawierającej dwa punkty, lewy dolny i prawy górny. Wywołanie:
# rectangle = Rectangle.from_points((point1, point2))
# Za pomocą dekoratora @property dodać atrybuty wirtualne zwracające liczbę
# (współrzędną tylko do odczytu): top, left, bottom, right, width, height.
# Dodać atrybuty wirtualne zwracające Point (tylko do odczytu): topleft,
# bottomleft, topright, bottomright. Można rozważyć zamianę metody center()
# na atrybut wirtualny.
# W osobnym pliku (test_rectangles.py) przygotować testy klasy Rectangle
# w formacie dla modułu pytest.


from points import Point


class Rectangle:
    """Klasa reprezentująca prostokąt na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    @classmethod
    def from_points(cls, points):
        return cls(points[0].x, points[0].y, points[1].x, points[1].y)

    def __str__(self):
        return f"[{self.pt1}, {self.pt2}]"

    def __repr__(self):
        return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"

    def __eq__(self, other):
        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):
        return not self == other

    def center(self):
        return Point((self.pt1.x + self.pt2.x) / 2, (self.pt1.y + self.pt2.y) / 2)

    def area(self):
        return (self.pt2.x - self.pt1.x) * (self.pt2.y - self.pt1.y)

    def move(self, x, y):
        self.pt1 = self.pt1 + Point(x, y)
        self.pt2 = self.pt2 + Point(x, y)

    @property
    def top(self):
        return self.pt2.y

    @property
    def left(self):
        return self.pt1.x

    @property
    def bottom(self):
        return self.pt1.y

    @property
    def right(self):
        return self.pt2.x

    @property
    def width(self):
        return self.pt2.x - self.pt1.x

    @property
    def height(self):
        return self.pt2.y - self.pt1.y

    @property
    def topleft(self):
        return Point(self.left, self.top)

    @property
    def bottomleft(self):
        return Point(self.left, self.bottom)

    @property
    def topright(self):
        return Point(self.right, self.top)

    @property
    def bottomright(self):
        return Point(self.right, self.bottom)
