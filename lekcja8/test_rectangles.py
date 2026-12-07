import pytest
from points import Point
from rectangles import Rectangle


@pytest.fixture
def rect():
    return Rectangle(0, 0, 4, 2)


def test_from_points(rect):
    assert Rectangle.from_points((Point(0, 0), Point(4, 2))) == rect
    assert Rectangle.from_points([Point(0, 0), Point(4, 2)]) == rect


def test_str(rect):
    assert str(rect) == "[(0, 0), (4, 2)]"


def test_repr(rect):
    assert repr(rect) == "Rectangle(0, 0, 4, 2)"


def test_eq(rect):
    assert (rect == Rectangle(0, 0, 4, 2)) == True
    assert (rect == Rectangle(0, 0, 3, 3)) == False


def test_ne(rect):
    assert (rect != Rectangle(0, 0, 3, 3)) == True
    assert (rect != Rectangle(0, 0, 4, 2)) == False


def test_center(rect):
    assert rect.center() == Point(2, 1)


def test_area(rect):
    assert rect.area() == 8


def test_move(rect):
    rect.move(1, 3)
    assert rect == Rectangle(1, 3, 5, 5)


def test_top_left_bottom_right(rect):
    assert rect.top == 2
    assert rect.left == 0
    assert rect.bottom == 0
    assert rect.right == 4


def test_width_height(rect):
    assert rect.width == 4
    assert rect.height == 2


def test_corners(rect):
    assert rect.topleft == Point(0, 2)
    assert rect.bottomleft == Point(0, 0)
    assert rect.topright == Point(4, 2)
    assert rect.bottomright == Point(4, 0)


def test_read_only(rect):
    with pytest.raises(AttributeError):
        rect.top = 5
