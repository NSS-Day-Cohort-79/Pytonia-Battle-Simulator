from .rogue import Rogue

class Veilbound(Rogue):
    def __init__(self, name, hp, ac, stealth, shadow):
        super().__init__(name, hp, ac, stealth)
        self.shadow = shadow

    def attack(self, other):
        print(f"{self.name} sneak attacks {other.name} from the shadows!")

    def __str__(self):
        parent_str = super().__str__()
        return f"""{parent_str} Veilbound have a unique shadow bonus: {self.shadow}
        """