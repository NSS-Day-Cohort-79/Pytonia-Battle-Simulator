import random
from .warrior import Warrior


class Ironclad(Warrior):
    def __init__(self, name):
        super().__init__(name)
        self.ac += 3  # AC 15 + 3 = 18 (from Warrior’s +5)
        self.br = 5  # Battle Readiness +5
        self.ferritin = 20  # Ferritin +20

    def roll_hit_dice(self):
        self.max_hp += random.randint(1, 10)  # 1d10 HP

    def get_attack_modifier(self):
        return (self.br // 10) + (self.ferritin // 15)  # +1 per 10 readiness, +1 per 15 ferritin

    def calculate_damage(self, base_damage):
        return base_damage + (self.br // 3)  # +1 damage per 3 battle readiness

    # def attack(self, other):
    #     print(f"{self.name} attacks {other.name} with a flurry of blows!")

    def battlecry(self):
        print(f"{self.name} screams: '\033[33mFerrite take you!\033[0m'")

    def __str__(self):
        parent_str = super().__str__()
        return f"""{parent_str} Ironclad receive a unique ferritin property: {self.ferritin}.
        """