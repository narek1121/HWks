class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        return isinstance(other, Point) and self.x == other.x and self.y == other.y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

a = Point(1, 2)
b = Point(1, 2)
c = Point(3, 4)
d = a + c
print(a == b)
print(d.x, d.y)
