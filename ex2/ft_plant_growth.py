class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age
        self.growth_rate: float = growth_rate

    def grow(self) -> None:
        self.height = round(self.height + self.growth_rate, 1)

    def age_one_day(self) -> None:
        self.age += 1

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height}cm, \
{self.age} days old")


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30, 0.8)

    print("=== Garden Plant Growth ===")
    rose.show()

    initial_height: float = rose.height

    for day in range(1, 8):
        rose.grow()
        rose.age_one_day()
        print(f"=== Day {day} ===")
        rose.show()

    growth: float = round(rose.height - initial_height, 1)
    print(f"Growth this week: {growth}cm")
