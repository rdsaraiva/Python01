class Plant:
    def __init__(self, name: str, height: float, age: int):
        self._name: str = name
        self._height: float = height
        self._age: int = age

    def show(self) -> None:
        print(f"Plant created: {self._name.capitalize()}: {self._height}cm, \
{self._age} days old\n")

    def show_state(self) -> None:
        print(f"Current state: {self._name.capitalize()}: {self._height}cm, \
{self._age} days old")

    def set_height(self, value):
        if value < 0:
            print(f"{self._name.capitalize()}: Error, \
height can't be negative")
            print("Height update rejected")
        else:
            self._height = float(value)

    def set_age(self, value):
        if value < 0:
            print(f"{self._name.capitalize()}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = value

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    rose.show()
    rose.set_height(25)
    print(f"Height updated: {int(rose.get_height())}cm")
    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days\n")
    rose.set_height(-1)
    rose.set_age(-1)
    print()
    rose.show_state()
