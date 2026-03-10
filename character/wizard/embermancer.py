from .wizard import Wizard


class Embermancer(Wizard):
    def __init__(self, name, hp, ac, mana, embers):
        super().__init__(name, hp, ac, mana)
        self.element = "fire"
        self.embers = embers

    def attack(self, other):
        print(f"{self.name} casts fireball at {other.name}!")

    def __str__(self):
        parent_str = super().__str__()
        return f"""{parent_str} Embermancers receive a unique embers property: {self.embers} & use {self.element} magic.
        """