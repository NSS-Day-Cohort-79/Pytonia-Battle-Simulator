import random
from utils import *
class Character:
    def __init__(self, name, inventory):
        self.name = name
        self.max_hp = 10
        self.hp = self.max_hp
        self.ac = 10
        self.base_damage = 3
        self.roll_hit_dice()
        self.inventory = inventory # Initialize with an Inventory instance
        # Add 1d4 health potions on instantiation
        potion_count = random.randint(1, 4)
        self.inventory.add_item("health_potion", potion_count)
        # Initialize statistics
        self.stats = {
            "wins": 0,
            "defeats": 0,
            "hits": 0,
            "misses": 0,
            "damage_dealt": 0,
            "damage_taken": 0,
            "turns_survived": 0
        }

    def roll_hit_dice(self):
        """Roll hit dice to modify base HP. Override in subclasses"""
        pass # Base class does not modify HP further

    def get_attack_modifier(self):
        """Return the attack modifier based on class traits. Override in subclasses."""
        return 0  # Default modifier

    def take_damage(self, amount):
        """Apply damage to a self, updating HP and stats."""
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0
        self.stats["damage_taken"] += amount
        print(f"\033[91m{self.name} takes {amount} damage! {self.name} now has {self.hp} HP.\033[0m")

    def attack(self, defender):
        """Handle an attack from attacker to defender."""
        if can_hit(self, defender):
            print(f"⚔️  {self.name} attacks {defender.name}!")
            modified_damage = self.calculate_damage(self.base_damage)
            self.stats["hits"] += 1
            self.stats["damage_dealt"] += modified_damage
            defender.take_damage(modified_damage)
        else:
            print(f"{self.name} misses {defender.name}!")
            self.stats["misses"] += 1

    def use_item(self, item_name):
        """Delegate item usage to the inventory instance."""
        return self.inventory.use_item(self, item_name)

    def battlecry(self):
        print(f"{self.name} shouts: '\033[33mI will triumph!\033[0m'")

    def is_alive(self):
        return self.hp > 0



    # def __str__(self):
    #     return f"{self.name} has {self.hp} HP and a {self.ac} AC."
