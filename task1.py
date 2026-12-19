class Money:
    def __init__(self, whole, cents, currency="грн"):
        self.whole = whole
        self.cents = cents
        self.currency = currency
        self.normalize()

    def normalize(self):
        if self.cents >= 100:
            self.whole += self.cents // 100
            self.cents = self.cents % 100
        elif self.cents < 0:
            total = self.whole * 100 + self.cents
            if total < 0:
                total = 0
            self.whole = total // 100
            self.cents = total % 100

    def set_values(self, whole, cents):
        self.whole = whole
        self.cents = cents
        self.normalize()

    def display(self):
        print(f"{self.whole}.{self.cents:02d} {self.currency}")


class Product(Money):
    def __init__(self, name, whole, cents, currency="грн"):
        super().__init__(whole, cents, currency)
        self.name = name

    def decrease_price(self, whole, cents=0):
        total = self.whole * 100 + self.cents - (whole * 100 + cents)
        if total < 0:
            total = 0
        self.whole = total // 100
        self.cents = total % 100

    def display(self):
        print(f"{self.name}: {self.whole}.{self.cents:02d} {self.currency}")


p = Product("Хліб", 25, 50, "грн")
p.display()
p.decrease_price(3, 80)
p.display()
