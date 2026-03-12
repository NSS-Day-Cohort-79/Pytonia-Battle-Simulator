from item import HealthPotion, WeakPoison, FireScroll

class Inventory:
    # Dictionary mapping item names to their class constructors
    _item_classes = {
        "health_potion": HealthPotion,
        "fire_scroll": FireScroll,
        "weak_poison": WeakPoison
    }

    def __init__(self):
        self.items = {}  # Dictionary with item names as keys and quantities as values

    def add_item(self, item_name, quantity=1):
        """Add an item to the inventory or increase its quantity."""
        if item_name in self._item_classes:
            if item_name in self.items:
                self.items[item_name] += quantity
            else:
                self.items[item_name] = quantity
            # print(f"Added {quantity} {item_name}(s) to inventory. Total: {self.items[item_name]}")
        else:
            print(f"Unknown item: {item_name} cannot be added.")

    def remove_item(self, item_name, quantity=1):
        """Remove an item from the inventory or decrease its quantity."""
        if item_name in self.items and self.items[item_name] >= quantity:
            self.items[item_name] -= quantity
            if self.items[item_name] == 0:
                del self.items[item_name]
            print(f"Removed {quantity} {item_name}(s) from inventory. Remaining: {self.items.get(item_name, 0)}")
            return True
        print(f"Cannot remove {quantity} {item_name}(s): insufficient quantity or item not found.")
        return False

    def use_item(self, character, item_name):
        """Use an item if available and usable by the character."""
        if item_name in self.items and self.items[item_name] > 0:
            if item_name in self._item_classes:
                item = self._item_classes[item_name](item_name)  # Instantiate the item
                if item.can_use(character):
                    if item.use(character):
                        self.remove_item(item_name)
                        return True
                else:
                    print(f"{character.name} cannot use {item_name}!")
                    return False
            else:
                print(f"Unknown item: {item_name} cannot be used.")
                return False
        print(f"{character.name} has no {item_name} to use!")
        return False

    def get_inventory(self):
        """Return a string representation of the inventory."""
        if not self.items:
            return "Inventory is empty."
        return ", ".join(f"{name}: {qty}" for name, qty in self.items.items())

    # Optional note
    def __str__(self):
        return f"Inventory(items={self.get_inventory()})  # Note: For a large item pool, consider dynamic loading with importlib (see advanced section)"


# Advanced Note (for documentation or discussion)
"""
Advanced Optimization: For a massive item pool, you can use dynamic module loading with importlib to automatically discover and register items from the items directory. This avoids manual dictionary updates and scales better. Example: Use pkgutil.iter_modules to scan items/, import modules, and build a registry at runtime. Ask your instructor for a demo if you're interested in growing your item collection like crazy!
"""