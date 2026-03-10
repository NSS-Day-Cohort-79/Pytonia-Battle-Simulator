class Character:
    def __init__(self, name, hp, ac):
        self.name = name
        self.hp = hp
        self.ac = ac

    def attack(self, other):
        print(f"{self.name} attacks {other.name}!")

    def __str__(self):
        return f"{self.name} has {self.hp} HP and a {self.ac} AC."