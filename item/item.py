class Item:
    def __init__(self, name):
        self.name = name

    def use(self, character):
        """Apply the item's effect. Override in subclasses."""
        print(f"{character.name} tries to use {self.name}, but it has no effect!")
        return False