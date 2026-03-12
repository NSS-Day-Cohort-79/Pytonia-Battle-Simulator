from .scroll import Scroll


class FireScroll(Scroll):
    def use(self, character, target):
        if character.mana >= 5:
            character.mana -= 5
            damage = 10  # Fixed damage for simplicity
            target.take_damage(damage)
            print(f"🔥  \033[91m{character.name} casts a fire scroll! Deals {damage} damage to an enemy.\033[0m")
            return True
        print(f"{character.name} has insufficient mana for {self.name}!")
        return False