# The Realms of Code: A Python Battle Simulator Workshop

Welcome, aspiring Pytonians! This workshop is designed to reinforce your understanding of **Object-Oriented Programming (OOP)** in Python, specifically focusing on **classes and inheritance**. We'll be building a fun and engaging fantasy battle simulator, putting your newly acquired Python back-end skills to the test. You've already explored classes by creating custom types for Critters and Croquettes, and you've seen how to define properties and behaviors for objects, much like a `Llama` having a `name` and `species`. Now, we'll level up those skills!

### Why are we learning this (again)?

Just like you learned to represent real-world objects like animals in code, OOP allows us to model complex entities (like our fantasy characters) in a predictable and organized way. 

> ❓ Can anyone explain what a class is and provide some other names that classes might be referred to as?

**Classes** act as **blueprints** or **object constructors** for creating these entities. The objects created from them are called **instances** of the class. This helps us define both the **values, (properties) think nouns and adjectives** and **behaviors, (methods) think verbs** of our characters. Classes are crucial when you need to represent complex objects in code, such as data extracted from a relational database.

Let's get started!

First we'll create an entry point for our program to run.

```
1. Create `main.py`
```

### Workshop Quest Log: Our Journey Through OOP

---

#### Part 1: Forging the Base Character (The `Character` Class)

Our first step is to establish the fundamental blueprint for *all* characters in our simulator. Every character, whether a warrior or a rogue, will share some core traits. We also need to think about organization (*that's a theme with me if you haven't noticed*).  

Since we're going to be creating classes for lots of characters let's organize them in a `character` directory. Then all our other character classes can live under this directory.

```
1. Create `character` directory
```

*   **Objective**: Define a base class named `Character`.
*   **Core Properties**:
    *   `name`: The character's unique identity.
    *   `hp`: Their health points, determining how long they survive in battle.

*   **Essential Method**:

    > ❓ Can anyone tell me what the __init__ method is?

    *   `__init__` (The Constructor): This special method automatically runs when you create an instance of your class. It holds the instructions for what to do when a developer makes an instance of your class. It's where you'll define the initial values for your character's properties. Remember the `self` parameter? It refers to the instance of the class that you created.
        *   *Insight*: Just like in your Critters and Croquettes exercise, where you refactored the `__init__` method to accept `name` and `species` as arguments when creating an animal instance, we'll use `__init__` to set the `name` and `hp` of our `Character` from the start. This is known as using a **Class Constructor**. By passing property values during object instantiation, you don't have to manually create properties on separate lines of code.

#### 💻 *Practice*:
```
1. Create `__init__.py in `character` directory.
2. Create a `Character` class with `name` and `hp` properties.
3. Add a basic `attack` method.
4. Instantiate a couple of `Character` objects
```

**Human-Readable Output**: Initially, printing an object instance will give you something like `<__main__.Llama object at 0x...>`. To make it more readable, add the `__str__` magic method to your `Character` class. This is similar to JavaScript's `toString()` method.

```
1. Create `__str__` method
```

Now that we have our basic `Character`, it's time to introduce the primary characer classes of Pytonia! This is where **inheritance** comes into play. Inheritance allows new classes (subclasses) to inherit attributes and behaviors from an existing class (base class), promoting **reusable code** and establishing a clear hierarchy.

These primary character classes will live in our character directory.

*   **Objective**: Create primary character classes using inheritance.

*   **Subclass Examples**:
    *   **`Warrior`**: The Warrior is a primary character type that uses *battle readiness* as a main trait.
    *   **`Wizard`**: The Wizard is a primary character who uses *mana* as a main atribute.
    *   **`Rogue`**: The Rogue is a primary character who uses *stealth* as a main attribute
*   **Key Concepts**:
    *   **Inheriting from `Character`**: Define each new class (e.g., `Wizard`) as inheriting from `Character` (e.g., `class Wizard(Character):`).

        *   **Method Overriding**: Subclasses can provide their own specific implementation of a method that is already defined in their parent class. For instance, a `Warrior` will `attack` differently than a `Wizard`.
        *   *Example*: A `Warrior`'s `attack` method might print `"{self.name} swings a mighty sword at {other.name}!"` and deal `8` damage, while a `Wizard` might `cast a fireball` and deal `10` damage.
        
#### 💻 *Practice*:
```
1. Create at least three subclasses of `Character`.
```
Since each class will have a different string output and a different way they attack we need to be able to change how the base `Character` class behaves.

> ❓ Anyone have any idea how we can do that?

**Override** will replace the behavior of the parent class. We can do this for both the `attack` and `__str__` methods.

```
1. Override the `attack` method for each class.
2. Override the `__str__` mthod for each class.
```
    
Now let's head back to `main.py` and test our new classes.

```
1. Modify characters
2. Modify print statements
3. Modify attacks
```

---

#### Part 2: Unlocking Specialized Warriors (Inheritance and Subclasses)

Now that we have our basic `Character`, it's time to introduce the diverse factions of Pytonia! Here, we can illustrate yet another level of **inheritance**. This will allow our new specialized classes to inherit attributes and behaviors from both the base `Character` class and the primary class.

*   **Objective**: Create specialized character classes using inheritance.
*   **Subclass Examples**:
    *   **`Ironclad`**: Ironclad have a special *ferritin* trait.
    *   **`Embermancer`**: Embermancers have a special *embers* trait.
    *   **`Veilbound`**: Veilbound have a special *shadow* trait.
*   **Key Concepts**:
    *   **Inheriting from `Rogue`**: Define each new class (e.g., `Veilbound`) as inheriting from `Rogue` (e.g., `class Veilbound(Rogue):`).
    *   **`super().__init__()`**: When a subclass has its own unique properties (like `mana` for a `Wizard`), you'll need to call the parent class's `__init__` method using `super().__init__(name, hp)` to ensure the inherited properties are properly initialized.
    *   **Method Overriding**: Subclasses can provide their own specific implementation of a method that is already defined in their parent class. For instance, a `Warrior` will `attack` differently than a `Wizard`.
        *   *Example*: A `Warrior`'s `attack` method might print `"{self.name} swings a mighty sword at {other.name}!"` and deal `8` damage, while a `Wizard` might `cast a fireball` and deal `10` damage.

#### 💻 *Practice*:
```
1. Create at least one subclass for each primary class (Rogue => Veilbound)
2. Add their unique property (ferritin, embers, shadow)
3. Override the attack and __str__ methods
```

> ❓ You may have noticed I used the `super()` method for each of those classes. Can anyone tell me what that method does?  

The `super().__init__()` method calls the parent class's `__init__` implicitly with self. It’s useful for single or multiple inheritance, though we’re using single inheritance here. Sibling parents would require careful method resolution order (MRO) handling or the order in which Python looks for a method in a hierarchy of classes, especially in the context of multiple inheritance. We may discuss multiple inheritance at the end of this workshop.

Now let's head back to `main.py` and test our new classes.

```
1. Create new characters
2. Create print statements
3. Create attacks
```

We have a lot happening in our output now, and it's starting to look jumbled. Let's see how we can manage that using multi-line strings!

```
Fix the strings in each class to be multi-line
```

---

#### Checkpoint 3: The Clash of Champions (Battle Mechanics)

Now we'll bring our characters to life by implementing basic battle logic.

*   **Objective**: Enable characters to take damage and determine if they are still alive.
*   **New Methods**:
    *   `take_damage(amount)`: A method that reduces a character's `hp` by the `amount`. This is an extension of the base `Character` class.
    *   `is_alive()`: A method that returns `True` if the character's `hp` is greater than 0, `False` otherwise.
*   **Battle Logic**:
    *   Implement a simple turn-based system where one character attacks another.
    *   After an attack, the target takes damage using the `take_damage` method.
    *   Use the `is_alive` method to check if the battle should continue.
    *   *Humor/Flavor*: Consider adding a `battlecry()` method to each character, demonstrating **Polymorphism** (the ability of different objects to respond to the same method call in their own way).


#### 💻 *Practice*:
```
1. Add `take_damage()` & `is_alive()` methods to `Character`.
2. Create simple battle loop
    - Choose attacker and defender
    - Call attacker `attack()` method on defender
    - Call defender `take_damage()` method
    - Call `is_alive()` on defender
        - If not declare a victor
3. Introduce random combatant selection
    - Create list of all_combatants
    - Select two combatants to battle
```

---

#### Checkpoint 4: Expanding the Pytonian Realms (Optional Stretch Goals)

For those quick learners or students seeking an extra challenge, here are some ways to expand our battle simulator, drawing inspiration from the more complex vehicle classes you've seen (e.g., `DuckBoat` inheriting from `Vehicle`, `Fueled`, `GroundVehicle`, and `MarineVehicle`).

*   **Boss Subclass (`Dragon`)**: Create a powerful `Boss` or `Dragon` subclass with significantly more HP and a unique, devastating `special_attack()` that can only be used once per battle.
*   **Items/Potions (Composition)**: Introduce an `Item` class or `Potion` class. When a character "uses" a potion, it could restore HP. This demonstrates **composition**, where one object "has a" relationship with another (e.g., a character "has" a potion).
    *   *Recall*: This is conceptually similar to how a `Fueled` object has `current_fuel` and `fuel_type` properties, and a `fuel` method to interact with them. You've seen examples of vehicles composed with `Fueled` properties.
*   **Inventory System**: Give characters an `inventory` (a list or dictionary) to store items.
*   **Leveling Up/XP System**: Add a simple system where characters gain experience points (`xp`) and can "level up" to increase their `hp` or `attack` power.
*   **Organizing Your Code**: As your project grows, consider organizing your classes into separate files and **packages**, similar to how Val's Vehicles structures its vehicle types (e.g., `marine_vehicles`, `ground_vehicle`). This involves creating directories and `__init__.py` files. You would move class definitions into corresponding modules and import them via packages into your main execution file.

This structured approach, with clear checkpoints and relatable examples from your previous exercises (Critters and Croquettes, Val's Vehicles), should help you confidently navigate the world of OOP! Get ready to code, and let the battles begin!
