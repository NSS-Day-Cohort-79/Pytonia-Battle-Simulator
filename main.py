import json
import random
import time

from character import Embermancer, Ironclad, Wizard, Rogue, Veilbound, Warrior
from utils import Canvas, Inventory

# File to persist stats
STATS_FILE = "battle_stats.json"

# Load or initialize persistent stats as a dictionary
try:
    with open(STATS_FILE, "r") as f:
        loaded_stats = json.load(f)
        # Convert list (if from old format) to dictionary by combatant name
        if isinstance(loaded_stats, list):
            aggregated_stats = {item["name"]: item["stats"] for item in loaded_stats if "name" in item and "stats" in item}
        else:
            aggregated_stats = loaded_stats
except FileNotFoundError:
    aggregated_stats = {}

# 🛡️ Warriors
thorne = Warrior("Thorne Stonesoul", Inventory())
kara = Warrior("Kara Orefist", Inventory())

# 🗡️ Rogues
silas = Rogue("Silas Daggerfall", Inventory())
nyx = Rogue("Nyx Shadowstep", Inventory())

# 🔮 Wizards
aleric = Wizard("Alaric Weaveweilder", Inventory())
seren = Wizard("Seren Moonchant", Inventory())

# ⚔️ Ironclad Warriors
tharn = Ironclad("Tharn the Wall", Inventory())
brynjar = Ironclad("Brynjar Ironfist", Inventory())
kaela = Ironclad("Kaela the Bronze", Inventory())

# 🔥 Embermancer Mages
zareth = Embermancer("Zareth the Cinderborn", Inventory())
miralyn = Embermancer("Miralyn Ashveil", Inventory())
fenric = Embermancer("Fenric the Charred", Inventory())

# 🕶️ Veilbound Rogues
kade = Veilbound("Kade Duskslicer", Inventory())
selene = Veilbound("Selene the Unseen", Inventory())
vax = Veilbound("Vax Nightwhisper", Inventory())

# List of combatants
all_combatants = [thorne, kara, silas, nyx, aleric, seren, tharn, brynjar, kaela, zareth, miralyn, fenric, kade, selene, vax]

# Initialize aggregated_stats based on instantiated combatants
for combatant in all_combatants:
    if combatant.name not in aggregated_stats:
        aggregated_stats[combatant.name] = {"wins": 0, "defeats": 0, "hits": 0, "misses": 0, "damage_dealt": 0, "damage_taken": 0, "turns_survived": 0, "battles": 0}
with open(STATS_FILE, "w") as f:
    json.dump(aggregated_stats, f, indent=2)

# Get number of simulations and reset option from user
try:
    num_simulations = int(input("Enter the number of simulations to run (e.g., 1 for one battle, 10 for multiple): "))
    if num_simulations < 1:
        raise ValueError
    reset_stats = input("Reset all stats? (yes/no): ").lower() == "yes"
    if reset_stats:
        aggregated_stats = {combatant.name: {"wins": 0, "defeats": 0, "hits": 0, "misses": 0, "damage_dealt": 0, "damage_taken": 0, "turns_survived": 0, "battles": 0} for combatant in all_combatants}
        with open(STATS_FILE, "w") as f:
            json.dump(aggregated_stats, f, indent=2)
except ValueError:
    print("Invalid input. Running 1 simulation by default.")
    num_simulations = 1

# Reset random seed for variability
random.seed(None)  # Use system time as seed

# Run simulations
for sim in range(num_simulations):
    print(f"\n=== Simulation {sim + 1} of {num_simulations} ===")

    # Reset combatants for each simulation
    combatants = [ct.__class__(ct.name, Inventory()) for ct in all_combatants]
    random.shuffle(combatants)  # Shuffle to eliminate order bias

    # Start the battle
    print("=== Battle Start ===")
    # Battlecry for the two fighting combatants
    attacker = random.choice(combatants)
    defender = next(char for char in combatants if char != attacker)
    attacker.battlecry()
    defender.battlecry()
    # Increment battles for the participating combatants
    aggregated_stats[attacker.name]["battles"] += 1
    aggregated_stats[defender.name]["battles"] += 1

    # Battle loop
    turn = 1
    if len(combatants) >= 2:
        pass  # attacker and defender already selected
    else:
        print("Not enough combatants for a battle!")
        print("=== Battle End ===")
        continue

    while all(char.is_alive() for char in combatants):
        time.sleep(.1)
        print(f"\n--- Turn {turn} ---")
        # Increment turns survived only for the active combatants
        if attacker.is_alive():
            attacker.stats["turns_survived"] += 1
            aggregated_stats[attacker.name]["turns_survived"] += 1
        if defender.is_alive():
            defender.stats["turns_survived"] += 1
            aggregated_stats[defender.name]["turns_survived"] += 1

        # Decide when to use items based on conditions
        if attacker.hp <= attacker.max_hp * 0.5 and attacker.inventory.items.get("health_potion", 0) > 0:
            attacker.use_item("health_potion")
        elif isinstance(attacker, Wizard) and attacker.mana < 15 and attacker.inventory.items.get("fire_scroll", 0) > 0:
            attacker.use_item("fire_scroll")
        elif isinstance(attacker, Rogue) and attacker.stealth < 15 and attacker.inventory.items.get("weak_poison", 0) > 0:
            attacker.use_item("weak_poison")

        # Perform the attack and update persistent stats
        hits_before = attacker.stats["hits"]
        misses_before = attacker.stats["misses"]
        attacker.attack(defender)
        hits_after = attacker.stats["hits"]
        misses_after = attacker.stats["misses"]
        aggregated_stats[attacker.name]["hits"] += hits_after - hits_before
        aggregated_stats[attacker.name]["misses"] += misses_after - misses_before
        aggregated_stats[attacker.name]["damage_dealt"] += attacker.stats["damage_dealt"]
        aggregated_stats[defender.name]["damage_taken"] += defender.stats["damage_taken"]

        # Check if the defender is still alive
        if not defender.is_alive():
            aggregated_stats[attacker.name]["wins"] += 1
            aggregated_stats[defender.name]["defeats"] += 1
            print(f"\n{defender.name} has been defeated! 💀")
            print(f"{attacker.name} is the victor! 🏆")
            break

        MAX_TURNS = 50
        if turn > MAX_TURNS:
            print("The battle rages on endlessly... it's a draw!")
            break

        # Switch attacker and defender for the next turn
        attacker, defender = defender, attacker
        turn += 1

    # Save updated stats after each simulation
    with open(STATS_FILE, "w") as f:
        json.dump(aggregated_stats, f, indent=2)

# Display aggregated stats in a table at the end
print("\n=== Aggregated Battle Statistics ===")
canvas = Canvas()
data = []
for name, stats in aggregated_stats.items():
    # Calculate Totals
    wins = stats["wins"] if stats["battles"] > 0 else 0
    defeats = stats["defeats"] if stats["battles"] > 0 else 0
    hits = stats["hits"] if stats["battles"] > 0 else 0
    misses = stats["misses"] if stats["battles"] > 0 else 0
    damage_dealt = stats["damage_dealt"] if stats["battles"] > 0 else 0
    damage_taken = stats["damage_taken"] if stats["battles"] > 0 else 0
    turns_survived = stats["turns_survived"] if stats["battles"] > 0 else 0
    data.append([
        name,
        str(stats["battles"]),
        f"{wins}",
        f"{defeats}",
        f"{hits}",
        f"{misses}",
        f"{damage_dealt}",
        f"{damage_taken}",
        f"{turns_survived}"
    ])
canvas.table(data, headers=["Name", "Battles", "Win", "Loss", "Hit", "Miss", "Dmg Out", "Dmg In", "# Alive"])

    # Calculate averages
    # avg_hits = stats["hits"] / stats["battles"] if stats["battles"] > 0 else 0
    # avg_misses = stats["misses"] / stats["battles"] if stats["battles"] > 0 else 0
    # avg_damage_dealt = stats["damage_dealt"] / stats["battles"] if stats["battles"] > 0 else 0
    # avg_damage_taken = stats["damage_taken"] / stats["battles"] if stats["battles"] > 0 else 0
    # avg_turns_survived = stats["turns_survived"] / stats["battles"] if stats["battles"] > 0 else 0
    # data.append([
    #     name,
    #     f"{avg_hits:.1f}",
    #     f"{avg_misses:.1f}",
    #     f"{avg_damage_dealt:.1f}",
    #     f"{avg_damage_taken:.1f}",
    #     f"{avg_turns_survived:.1f}"
    # ])
# canvas.table(data, headers=["Name", "Avg Hits", "Avg Misses", "Avg Damage Dealt", "Avg Damage Taken", "Avg Turns Survived"])
print("=== All Simulations Complete ===")