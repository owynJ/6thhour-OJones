#Name: Owyn Jones
#Class: 6th Hour
#Assignment: Semester Project 1

import random, time


#Due to weird time traveling circumstances beyond explanation, you find yourself in 2018 or so
#working for Larian Studios. Currently, they are working on the early prototypes of the hype
#upcoming game "Baldur's Gate 3". BG3 is a game that uses the Dungeons & Dragons 5th edition rules
#as its framework for gameplay. You have been given a basic dictionary of some of the main hero
#characters and some of the enemies they may face, and are tasked with making an early prototype
#of one of the party members fighting against an enemy until one of them hits zero HP (dies).

partyDict = {
    "Laezel" : {
        "HP" : 48,
        "Init" : 1,
        "AC" : 17,
        "AtkMod": 6,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 3
    },
    "Shadowheart" : {
        "HP" : 40,
        "Init" : 1,
        "AC" : 18,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 3,
    },
    "Gale" : {
        "HP" : 32,
        "Init" : 1,
        "AC" : 14,
        "AtkMod": 6,
        "Damage" : random.randint(1,10) + random.randint(1,10),
    },
    "Astarion" : {
        "HP" : 40,
        "Init" : 3,
        "AC" : 14,
        "AtkMod": 5,
        "Damage" : random.randint(1,8) + random.randint(1,6) + 4,
    }
}

enemyDict = {
    "Goblin" : {
        "HP" : 7,
        "Init" : 0,
        "AC" : 12,
        "AtkMod": 4,
        "Damage" : random.randint(1,6) + 2
    },
    "Orc": {
        "HP" : 15,
        "Init": 1,
        "AC" : 13,
        "AtkMod": 5,
        "Damage" : random.randint(1,12) + 3
    },
    "Troll": {
        "HP" : 84,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,6) + random.randint(1,6) + 4
    },
    "Mindflayer": {
        "HP" : 71,
        "Init": 1,
        "AC" : 15,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + 4
    },
    "Dragon": {
        "HP" : 127,
        "Init": 2,
        "AC" : 18,
        "AtkMod": 7,
        "Damage" : random.randint(1,10) + random.randint(1,10) + random.randint(1,8) + 4
    }
}

#Combat consists of these steps:

#1. Rolling for 'initiative' to see who goes first. This is determined by rolling a
#20-sided die (d20) and adding their initiative modifier (If the roll is the same,
#assume the hero goes first).

# 2. Rolling to attack. This is determined by rolling a 20-sided die (d20) and adding their
# attack modifier. The attack hits if it matches or is higher than the target's Armor Class (AC).
# If the d20 rolled to attack is an unmodified ("natural") 20, the attack automatically hits and
# the character deals double damage. If the d20 rolled to attack is an unmodified ("natural") 1,
# the attack automatically misses

# 3. If the attack hits, roll damage and subtract it from the target's hit points.

# 4. The second in initiative rolls to attack (and rolls damage) afterwards.

# 5. Repeat steps 2-5 until one of the characters is dead.
while True:
    heroName = input("\nPick your hero (Laezel, Shadowheart, Gale, or Astarion): ")
    heroName = heroName.capitalize()
    hero = partyDict[heroName]
    time.sleep(0.2)
    print(f"\n{heroName}'s stats:")
    for i in hero:
        time.sleep(0.4)
        print(f"{i}: {hero[i]}")

    enemyName = random.choice(list(enemyDict))
    enemy = enemyDict[enemyName]
    print(f"\nYou have to fight... ", end="")
    time.sleep(1)
    if enemyName != "Orc":
        print(f"a {enemyName.lower()}")
    else:
        print(f"an {enemyName.lower()}")
    time.sleep(0.5)
    time.sleep(0.2)
    print(f"{enemyName}'s stats:")
    for i in enemy:
        time.sleep(0.4)
        print(f"{i}: {enemy[i]}")

    heroInit = random.randint(1, 20) + hero["Init"]
    enemyInit = random.randint(1, 20) + enemy["Init"]
    if heroInit >= enemyInit:
        print("\nYou go first")
        heroTurn = True
    else:
        print(f"\nThe {enemyName.lower()} goes first")
        heroTurn = False

    def hit(damagemod):
        global heroName, enemyName
        time.sleep(0.75)
        if heroTurn:
            first = hero
            second = enemy
            firstName = heroName
            secondName = enemyName
        else:
            first = enemy
            second = hero
            firstName = enemyName
            secondName = heroName
        damage = first["Damage"]
        damage *= damagemod
        second["HP"] -= damage
        print(f"{firstName} did {damage} damage.. ", end="")
        time.sleep(0.7)
        print(f"{secondName} is now at {second["HP"]} Hp")

    def atk():
        global heroTurn, heroName, enemyName
        if heroTurn:
            firstName = heroName
        else:
            firstName = enemyName
        time.sleep(1)
        atkRoll = random.randint(1, 20)
        atk = atkRoll + hero["AtkMod"]
        if atkRoll == 20:
            print(f"{firstName} got a critical hit!")
            hit(2)
        elif atkRoll == 1:
            print(f"{firstName} got a critical miss..")
        elif atk >= enemy["AC"]:
            print(f"{firstName} hit")
            hit(1)
        else:
            print(f"{firstName} miss")
        heroTurn = not heroTurn
        time.sleep(0.8)

    if heroTurn:
        atk()
        if enemy["HP"] > 0:
            while enemy["HP"] > 0:
                print(f"\nThe {enemyName.lower()}'s turn")
                atk()
                if hero["HP"] <= 0:
                    print("You lost...")
                    break
                print(f"\n{heroName}'s turn")
                atk()
            else:
                print("You won, good job!")
        else:
            print("You won, good job!")
    else:
        atk()
        if hero["HP"] > 0:
            while hero["HP"] > 0:
                print(f"\n{heroName}'s turn")
                atk()
                if enemy["HP"] <= 0:
                    print("You won, good job!")
                    break
                print(f"\nThe {enemyName.lower()}'s turn")
                atk()
            else:
                print("You lost...")
        else:
            print("You lost...")
    again = input("\nGo again? (Y/N) ")
    again = again.upper()
    if again == "N":
        break
    elif again == "Y":
        continue
    else:
        print("Invalid")