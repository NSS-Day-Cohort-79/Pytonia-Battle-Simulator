import random
from ..character import Character


class Warrior(Character):
    def __init__(self, name, inventory):
        super().__init__(name, inventory)
        self.ac += 5  # AC 10 + 5 = 15
        self.br = 30  # Battle Readiness +30

    def roll_hit_dice(self):
        self.max_hp += random.randint(1, 12)  # +1d12 HP

    def get_attack_modifier(self):
        return self.br // 10  # +1 to hit per 10 battle readiness

    def calculate_damage(self, base_damage):
        return base_damage + (self.br // 5)  # +1 damage per 5 battle readiness

    def battlecry(self):
        print(f"{self.name} yells: '\033[33mHave at thee!\033[0m'")

    def __str__(self):
        return f"""Warrior {self.name} has {self.hp} HP, a {self.ac} AC & a {self.br} battle readiness.
        """