
# def main():
    # char1 = Character("Aldorin", 100, 0)
    # char2 = Character("Brielle", 120, 0)
    # char3 = Character("Eldric", 85, 0)
    # aldorin = Warrior("Aldorin")
    # brielle = Veilbound("Brielle")
    # eldric = Embermancer("Eldric")
    # faythe = Ironclad("Faythe")
    # grym = Rogue("Grym")
    # kira = Wizard("Kira")

    # print(char1)
    # print(aldorin)
    # print(brielle)
    # print(eldric)
    # print(faythe)
    # print(grym)
    # print(kira)

    # char1.attack(char3)
    # aldorin.attack(grym)
    # brielle.attack(eldric)
    # faythe.attack(kira)

# if __name__ == "__main__":
#     main()

import random, time
from character import Character, Rogue, Warrior, Wizard, Veilbound, Embermancer, Ironclad
from utils import Inventory

# 🛡️ Warriors
thorne = Warrior("Thorne Stonesoul")
kara = Warrior("Kara Orefist")

# 🗡️ Rogues
silas = Rogue("Silas Daggerfall")
nyx = Rogue("Nyx Shadowstep")

# 🔮 Mages
aleric = Wizard("Alaric Weaveweilder")
seren = Wizard("Seren Moonchant")

# ⚔️ Ironclad Warriors
tharn = Ironclad("Tharn the Wall")
brynjar = Ironclad("Brynjar Ironfist")
kaela = Ironclad("Kaela the Bronze")

# 🔥 Embermancer Wizards
zareth = Embermancer("Zareth the Cinderborn")
miralyn = Embermancer("Miralyn Ashveil")
fenric = Embermancer("Fenric the Charred")

# 🕶️ Veilbound Rogues
kade = Veilbound("Kade Duskslicer")
selene = Veilbound("Selene the Unseen")
vax = Veilbound("Vax Nightwhisper")

# List of combatants
all_combatants = [thorne, kara, silas, nyx, aleric, seren, tharn, brynjar, kaela, zareth, miralyn, fenric, kade, selene, vax]

# Determine who's fighting
combatants = random.sample(all_combatants, 2)


# Start the battle
print("=== Battle Start ===")
for combatant in combatants:
    combatant.battlecry() # Each character gives their unique battlecry

# Battle loop
turn = 1
# select attacker and defender
if len(combatants) >= 2:
    attacker = random.choice(combatants)
    defender = next(combatant for combatant in combatants if combatant != attacker)
else:
    print("Not enough combatants for a battle!")
    print("=== Battle End ===")
    exit()

while all(combatant.is_alive() for combatant in combatants):
    time.sleep(1.5)
    print(f"\n--- Turn {turn} ---")

# Decide when to use item based on conditions
    if attacker.hp <= attacker.max_hp * 0.35 and attacker.inventory.items.get("health_potion", 0) > 0:
        attacker.use_item("health_potion", attacker)
    elif isinstance(attacker, Wizard) and attacker.mana < 15 and attacker.inventory.items.get("fire_scroll", 0) > 0:
        attacker.use_item("fire_scroll", defender)
    elif isinstance(attacker, Rogue) and attacker.stealth < 15 and attacker.inventory.items.get("weak_poison", 0) > 0:
        attacker.use_item("weak_poison", defender)

# perform the attack
    attacker.attack(defender)
#   Is defender alive
#   else print defender defeated attacker won
    if not defender.is_alive():
        print(f"\n{defender.name} has been defeated! 💀")
        print(f"{attacker.name} is the victor! 🏆")
        break

    MAX_TURNS = 50
    if turn > MAX_TURNS:
        print("The battle rages on endlessly... it's a draw!")
        break

#   Switch attacker and defender for the next turn
    attacker, defender = defender, attacker

    turn += 1

print("=== Battle End ===")

# print(f"{thorne.name}'s inventory: {thorne.inventory.get_inventory()}")
# print(thorne)
# print(kara)
# print(silas)
# print(nyx)






