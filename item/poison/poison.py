from ..item import Item

class Poison(Item):
    def __init__(self, name):
        super().__init__(name)

    def can_use(self, character):
        return hasattr(character, "stealth")  # Only usable by Rogues