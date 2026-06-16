class Plant:
    def __init__(self, name, height, age_days):
        self.name = name
        self.height = float(height)
        self.age_days = age_days

    def grow(self):
        self.height += 2.1

    def age(self):
        self.age_days += 1

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.age_days} days old")


class Flower(Plant):
    def __init__(self, name, height, age_days, color):
        super().__init__(name, height, age_days)
        self.color = color
        self.bloomed = False

    def bloom(self):
        self.bloomed = True

    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if self.bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(self, name, height, age_days, trunk_diameter):
        super().__init__(name, height, age_days)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.height:.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")


class Vegetable(Plant):
    def __init__(self, name, height, age_days, harvest_season):
        super().__init__(name, height, age_days)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def grow(self):
        super().grow()
        self.nutritional_value += 1

    def age(self):
        super().age()

    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {round(self.nutritional_value)}")


print("=== Garden Plant Types ===")

print("=== Flower")
rose = Flower("Rose", 15.0, 10, "red")
rose.show()

print("[asking the rose to bloom]")
rose.bloom()
rose.show()

print("\n=== Tree")
oak = Tree("Oak", 200.0, 365, 5.0)
oak.show()

print("[asking the oak to produce shade]")
oak.produce_shade()

print("\n=== Vegetable")
tomato = Vegetable("Tomato", 5.0, 10, "April")
tomato.show()

print("[make tomato grow and age for 20 days]")
for _ in range(20):
    tomato.grow()
    tomato.age()
tomato.show()
