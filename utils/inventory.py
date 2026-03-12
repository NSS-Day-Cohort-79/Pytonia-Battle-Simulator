from item import HealthPotion, FireScroll, WeakPoison

class Inventory:
    _item_classes = {
        "health_potion": HealthPotion,
        "fire_scroll": FireScroll,
        "weak_poison": WeakPoison
    }

    def __init__(self):
        self.items = {} # Dictionary with item names as keys and quantities as values

    # Add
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


    # Remove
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

    # Use
    def use_item(self, character, item_name, target):
        """Use an item if available and usable by the character."""
        if item_name in self.items and self.items[item_name] > 0:
            if item_name in self._item_classes:
                item = self._item_classes[item_name](item_name) # Instantiate the item
                if item.can_use(character):
                    if item.use(character, target):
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

    # Get Inventory
    def get_inventory(self):
        """Return a string representation of the inventory."""
        if not self.items:
            return "Inventory is empty."
        return ", ".join(f"{name}: {qty}" for name, qty in self.items.items())

    # __str__ method