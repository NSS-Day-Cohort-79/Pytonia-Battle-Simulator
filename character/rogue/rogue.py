from ..character import Character


class Rogue(Character):
    def __init__(self, name, hp, ac, stealth):
        super().__init__(name, hp, ac)
        self.stealth = stealth

    def __str__(self):
        return f"""Rogue {self.name} has {self.hp} HP, a {self.ac} AC & {self.stealth} stealth.
        """