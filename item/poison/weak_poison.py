from .poison import Poison

class WeakPoison(Poison):
    def use(self, character, target):
        damage = 3  # Fixed damage over time (simplified)
        target.take_damage(damage)
        print(f"☠️  \033[91m{character.name} applies a weak poison! Deals {damage} damage to an enemy over time.\033[0m")
        return True