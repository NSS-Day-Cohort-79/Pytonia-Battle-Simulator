import random

from .potion import Potion


class HealthPotion(Potion):
    def use(self, character, target):
        if character.hp < 20:
            heal = random.randint(1, 8) + 2  # 1d8 + 2
            target.hp = min(20, character.hp + heal)
            print(f"❤️  \033[92m{character.name} uses a {self.name}! Healed for {heal} HP. New HP: {character.hp}\033[0m")
            return True
        print(f"\033[95m{character.name}'s HP is full! {self.name} wasted.\033[0m")
        return False