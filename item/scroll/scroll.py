from ..item import Item

class Scroll(Item):
    def __init__(self, name):
        super().__init__(name)

    def can_use(self, character):
        return hasattr(character, "mana")  # Only usable by Wizards