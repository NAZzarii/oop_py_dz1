class Airplane:
    def __init__(self, plane_type, max_passengers, passengers=0):
        self.plane_type = plane_type
        self.max_passengers = max_passengers
        self.passengers = passengers

    def __eq__(self, other):
        return self.plane_type == other.plane_type

    def __gt__(self, other):
        return self.max_passengers > other.max_passengers

    def __lt__(self, other):
        return self.max_passengers < other.max_passengers

    def __ge__(self, other):
        return self.max_passengers >= other.max_passengers

    def __le__(self, other):
        return self.max_passengers <= other.max_passengers

    def __add__(self, count):
        new_p = self.passengers + count
        if new_p > self.max_passengers:
            new_p = self.max_passengers
        return Airplane(self.plane_type, self.max_passengers, new_p)

    def __sub__(self, count):
        new_p = self.passengers - count
        if new_p < 0:
            new_p = 0
        return Airplane(self.plane_type, self.max_passengers, new_p)

    def __iadd__(self, count):
        self.passengers += count
        if self.passengers > self.max_passengers:
            self.passengers = self.max_passengers
        return self

    def __isub__(self, count):
        self.passengers -= count
        if self.passengers < 0:
            self.passengers = 0
        return self

    def __str__(self):
        return f"{self.plane_type} ({self.passengers}/{self.max_passengers})"


a1 = Airplane("Boeing 737", 180, 100)
a2 = Airplane("Airbus A320", 160, 50)
print(a1 == a2)
print(a1 > a2)
a1 += 30
print(a1)
a1 -= 50
print(a1)
a3 = a2 + 40
print(a3)
