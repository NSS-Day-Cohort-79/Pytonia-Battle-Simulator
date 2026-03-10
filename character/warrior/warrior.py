from ..character import Character

class Warrior(Character):
    def __init__(self, name, hp, ac, br):
        Character.__init__(self, name, hp, ac)
        self.br = br

    def __str__(self):
        return f"""Warrior {self.name} has {self.hp} HP, a {self.ac} AC & a {self.br} battle readiness.
        """