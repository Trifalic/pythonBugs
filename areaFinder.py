class Shape:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    def area(self):
        return self._x * self._y


class Circle(Shape):
    def __init__(self, radius):
        self._radius = radius
        super().__init__(radius, radius)

    def area(self):
        return 3.14 * (self._radius ** 2)


c1 = Circle(3)
print("Circle Area:", c1.area())
# Circle Area: 28.26 (Output)