import random

from ..wizard import Wizard


class Embermancer(Wizard):
    def __init__(self, name, inventory):
        super().__init__(name, inventory)
        self.element = "fire"
        self.ac += 2  # AC 10 + 2 = 12
        self.mana = 20  # Base mana +20
        self.embers = 40  # Embers +40

    def roll_hit_dice(self):
        self.max_hp += random.randint(1, 6)  # 1d6 HP

    def get_attack_modifier(self):
        return (self.mana // 10) + (self.embers // 20)  # +1 per 10 mana, +1 per 20 embers

    def calculate_damage(self, base_damage):
        if self.mana >= 3:
            self.mana -= 3
            print(f"☄️  \033[38;2;255;69;0m{self.name} casts fireball and hits for {base_damage + (self.embers // 10)} damage!\033[0m")
            return base_damage + (self.embers // 10)  # +1 damage per 10 embers
        else:
            print(f"\033[95m{self.name} has insufficient mana! Attack fails.\033[0m")
            return 0

    def battlecry(self):
        print(f"{self.name} shouts: '\033[33mI will add your embers to my collection!\033[0m'")

    def __str__(self):
        parent_str = super().__str__()
        return f"""{parent_str} Embermancers receive a unique embers property: {self.embers} & use {self.element} magic.
    """