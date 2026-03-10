from ..character import Character


class Wizard(Character):
    def __init__(self, name, hp, ac, mana):
        Character.__init__(self, name, hp, ac)
        self.mana = mana

    def __str__(self):
        return f"""Wizard {self.name} has {self.hp} HP, a {self.ac} AC & {self.mana} mana.
        """