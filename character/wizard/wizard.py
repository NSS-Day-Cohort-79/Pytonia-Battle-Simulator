import random
from ..character import Character

class Wizard(Character):
    def __init__(self, name, inventory):
        super().__init__(name, inventory)
        self.mana = 30  # Base mana +30
        # Add 1d4 fire scrolls on instantiation
        scroll_count = random.randint(1, 4)
        self.inventory.add_item("fire_scroll", scroll_count)

    def roll_hit_dice(self):
        self.max_hp += random.randint(1, 4)  # +1d4 HP

    def get_attack_modifier(self):
        return self.mana // 10  # +1 to hit per 10 mana

    def calculate_damage(self, base_damage):
        if self.mana >= 3:  # Cost 3 mana per attack
            self.mana -= 3
            return base_damage + (self.mana // 15)  # +1 damage per 15 mana
        else:
            print(f"\033[95m{self.name} has insufficient mana! Attack fails.\033[0m]")
            return 0

    def battlecry(self):
        print(f"{self.name} chants: '\033[33mManamana...\033[0m'")

    def __str__(self):
        return f"""Wizard {self.name} has {self.hp} HP, a {self.ac} AC & {self.mana} mana.
        """