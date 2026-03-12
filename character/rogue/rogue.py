import random

from ..character import Character


class Rogue(Character):
    def __init__(self, name, inventory):
        super().__init__(name, inventory)
        self.ac += 3  # AC 10 + 3 = 13
        self.stealth = 30  # Stealth +30
        # Add 1d4 weak poisons on instantiation
        poison_count = random.randint(1, 4)
        self.inventory.add_item("weak_poison", poison_count)

    def roll_hit_dice(self):
        self.max_hp += random.randint(1, 6)  # +1d6 HP

    def get_attack_modifier(self):
        return self.stealth // 5  # +1 to hit per 5 stealth

    def calculate_damage(self, base_damage):
        import random
        if random.random() < 0.1:  # 10% crit chance
            print(f"🗡️  \033[38;2;255;69;0m{self.name} lands a critical hit!\033[0m]")
            return base_damage * 1.5
        return base_damage

    def battlecry(self):
        print(f"{self.name} taunts: '\033[33mYou're too slow!\033[0m'")

    def __str__(self):
        return f"""Rogue {self.name} has {self.hp} HP, a {self.ac} AC & {self.stealth} stealth.
        """