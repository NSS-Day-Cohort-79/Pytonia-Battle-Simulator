from ..item import Item

class Potion(Item):
    def __init__(self, name):
        super().__init__(name)

    def can_use(self, character):
        return True  # Potions usable by all