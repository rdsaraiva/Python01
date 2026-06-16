class Plant:
    def __init__(self, name, height, days):
        self.name = name
        self.height = float(height)
        self.days = days
        self.stats = Plant.Stats()

    def age(self):
        self.days += 1
        self.stats.age_count += 1

    def grow(self):
        self.height += 4.0
        self.stats.grow_count += 1

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.days} days old")
        self.stats.show_count += 1

    @classmethod
    def create_anonymous(cls):
        return cls("Unknown plant", 0, 0)

    @staticmethod
    def is_older_than_year(days):
        return days > 365

    class Stats:
        def __init__(self):
            self.grow_count = 0
            self.age_count = 0
            self.show_count = 0

        def display(self):
            print(f"Stats: {self.grow_count} grow, "
                  f"{self.age_count} age, "
                  f"{self.show_count} show")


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
    def __init__(self, name, height, days, trunk_diameter):
        super().__init__(name, height, days)
        self.trunk_diameter = trunk_diameter
        self.stats = Tree.Stats()

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.height:.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )
        self.stats.shade_count += 1

    def show(self):
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")

    class Stats(Plant.Stats):
        def __init__(self):
            super().__init__()
            self.shade_count = 0

        def display(self):
            print(f"Stats: {self.grow_count} grow, "
                  f"{self.age_count} age, "
                  f"{self.show_count} show "
                  f"{self.shade_count} shade")


class Seed(Flower):
    def __init__(self, name, height, age_days, color):
        super().__init__(name, height, age_days, color)
        self.seeds = 0

    def grow(self):
        self.height += 1.5
        self.stats.grow_count += 1

    def bloom(self):
        super().bloom()
        self.seeds = 42

    def show(self):
        super().show()
        print(f"Seeds: {self.seeds}")


def show_statistics(plant):
    print(f"[statistics for {plant.name}]")
    plant.stats.display()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print("Is 30 days more than a year? ->",
          Plant.is_older_than_year(30))
    print("Is 400 days more than a year? ->",
          Plant.is_older_than_year(400))

    print("\n=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    show_statistics(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.grow()
    rose.bloom()
    rose.show()
    show_statistics(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    show_statistics(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    show_statistics(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()

    print("[make sunflower grow, age and bloom]")
    for _ in range(20):
        sunflower.grow()
    for _ in range(20):
        sunflower.age()
    sunflower.bloom()
    sunflower.show()
    show_statistics(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    show_statistics(unknown)
