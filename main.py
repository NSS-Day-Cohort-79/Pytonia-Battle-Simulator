from character import Character, Rogue, Warrior, Wizard, Veilbound, Embermancer, Ironclad

def main():
    # char1 = Character("Aldorin", 100, 0)
    # char2 = Character("Brielle", 120, 0)
    # char3 = Character("Eldric", 85, 0)
    aldorin = Warrior("Aldorin", 100, 0, 10)
    brielle = Veilbound("Brielle", 120, 0, 18, 35)
    eldric = Embermancer("Eldric", 85, 0, 45, 10)
    faythe = Ironclad("Faythe", 115, 0, 11, 45)
    grym = Rogue("Grym", 90, 0, 15)
    kira = Wizard("Kira", 95, 0, 38)

    # print(char1)
    print(aldorin)
    print(brielle)
    print(eldric)
    print(faythe)
    print(grym)
    print(kira)

    # char1.attack(char3)
    aldorin.attack(grym)

if __name__ == "__main__":
    main()