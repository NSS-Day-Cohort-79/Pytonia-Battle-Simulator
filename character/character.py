import random
from utils import *
class Character:
    def __init__(self, name):
        self.name = name
        self.max_hp = 10
        self.roll_hit_dice()
        self.hp = self.max_hp
        self.ac = 10
        self.inventory = Inventory() # Initialize with an Inventory instance
        # Add 1d4 health potions on instantiation
        potion_count = random.randint(1, 4)
        self.inventory.add_item("health_potion", potion_count)

    def roll_hit_dice(self):
        """Roll hit dice to modify base HP. Override in subclasses"""
        pass

    def attack(self, other):
        print(f"{self.name} attacks {other.name}!")
        if can_hit(self, other):
            print(f"HIT!")
            base_damage = 2
            modified_damage = self.calculate_damage(base_damage)
            other.take_damage(modified_damage)
        else:
            print(f"{self.name} misses {other.name}!")

    # def can_hit(self, other):
    #     """Determine if the attack hits based on a d20 roll vs. defender's AC."""
    #     attack_roll = random.randint(1, 20) + self.get_attack_modifier()
    #     return attack_roll >= other.ac

    def get_attack_modifier(self):
        """Return the attack modifier based on class traits. Override in subclasses."""
        return 0  # Default modifier

    def calculate_damage(self, base_damage):
        """Calculate damage based on character traits. Override in subclasses."""
        return base_damage # Default damage

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0
        print(f"\033[91m{self.name} takes {amount} damage! {self.name} now has {self.hp} HP.\033[0m")
        # Do we need to check for death to print here?

    def is_alive(self):
        return self.hp > 0

    def use_item(self, item_name, target):
        """Delegate item usage to the inventory instance."""
        return self.inventory.use_item(self, item_name, target)


    def battlecry(self):
        print(f"{self.name} shouts: '\033[33mI will triumph!\033[0m'")

    def __str__(self):
        return f"{self.name} has {self.hp} HP and a {self.ac} AC."

    # resurrect spell, scroll, inventory