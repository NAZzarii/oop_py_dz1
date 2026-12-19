import math


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def length(self):
        return 2 * math.pi * self.radius

    def __eq__(self, other):
        return self.radius == other.radius

    def __gt__(self, other):
        return self.length() > other.length()

    def __lt__(self, other):
        return self.length() < other.length()

    def __ge__(self, other):
        return self.length() >= other.length()

    def __le__(self, other):
        return self.length() <= other.length()

    def __add__(self, value):
        return Circle(self.radius + value)

    def __sub__(self, value):
        new_r = self.radius - value
        if new_r < 0:
            new_r = 0
        return Circle(new_r)

    def __iadd__(self, value):
        self.radius += value
        return self

    def __isub__(self, value):
        self.radius -= value
        if self.radius < 0:
            self.radius = 0
        return self

    def __str__(self):
        return f"Circle(radius={self.radius})"


c1 = Circle(5)
c2 = Circle(10)
print(c1 == c2)
print(c1 < c2)
c3 = c1 + 5
print(c3 == c2)
c1 += 3
print(c1)
c1 -= 2
print(c1)
