from .warrior import Warrior


class Ironclad(Warrior):
    def __init__(self, name, hp, ac, br, ferritin):
        super().__init__(name, hp, ac, br)
        self.ferritin = ferritin

    def attack(self, other):
        print(f"{self.name} attacks {other.name} with a flurry of blows!")

    def __str__(self):
        parent_str = super().__str__()
        return f"""{parent_str} Ironclad receive a unique ferritin property: {self.ferritin}.
        """