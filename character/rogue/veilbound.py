import random
from .rogue import Rogue

class Veilbound(Rogue):
    def __init__(self, name):
        super().__init__(name)
        self.ac += 1  # AC 13 + 1 = 14 (from Rogue’s +3, adjusted)
        self.stealth = 10  # Stealth +10
        self.shadow = 35  # Shadow +35

    def roll_hit_dice(self):
        self.max_hp += random.randint(1, 6)  # 1d6 HP

    def get_attack_modifier(self):
        return (self.stealth // 5) + (self.shadow // 10)  # +1 per 5 stealth, +1 per 10 shadow

    def calculate_damage(self, base_damage):
        if random.random() < 0.15:  # 15% crit chance
            print(f"{self.name} lands a devastating critical hit!")
            return base_damage * 2
        return base_damage

    # def attack(self, other):
    #     print(f"{self.name} sneak attacks {other.name} from the shadows!")

    def battlecry(self):
        print(f"{self.name} whispers: '\033[33mThe veil is my ally!\033[0m'")

    def __str__(self):
        parent_str = super().__str__()
        return f"""{parent_str} Veilbound have a unique shadow bonus: {self.shadow}
        """