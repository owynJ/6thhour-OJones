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

hero = input("Pick your hero (Laezel, Shadowheart, Gale, or Astarion): ")

print(f"{hero}'s stats:"
      f"\nHp: {partyDict[hero]["HP"]}"
      f"\nInitiative: {partyDict[hero]["Init"]}"
      f"\nAC: {partyDict[hero]["AC"]}"
      f"\nAtkMod: {partyDict[hero]["AtkMod"]}"
      f"\nDamage: {partyDict[hero]["Damage"]}")

randomEnemy = random.randint(1, 5)
enemies = ["Goblin", "Orc", "Troll", "Mindflayer", "Dragon"]
enemy = enemies[randomEnemy-1]
print(f"\nYou have to fight... ", end="")
time.sleep(1)
print(f"{enemy}")
time.sleep(0.5)
print(f"{enemy}'s stats:"
      f"\nHp: {enemyDict[enemy]["HP"]}"
      f"\nInitiative: {enemyDict[enemy]["Init"]}"
      f"\nAC: {enemyDict[enemy]["AC"]}"
      f"\nAtkMod: {enemyDict[enemy]["AtkMod"]}"
      f"\nDamage: {enemyDict[enemy]["Damage"]}\n")

heroInit = random.randint(1, 20) + partyDict[hero]["Init"]
enemyInit = random.randint(1, 20) + enemyDict[enemy]["Init"]
if heroInit > enemyInit:
    print("You go first")
    heroTurn = True
elif heroInit < enemyInit:
    print("Enemy goes first")
    heroTurn = False
else:
    print("You go first")
    heroTurn = True

def hit(damagemod):
    time.sleep(0.75)
    if heroTurn:
        damage = partyDict[hero]["Damage"]
        damage *= damagemod
        enemyDict[enemy]["HP"] -= damage
        print(f"You did {damage} damage, enemy is now at {enemyDict[enemy]["HP"]} Hp")
    else:
        damage = enemyDict[enemy]["Damage"]
        damage *= damagemod
        partyDict[hero]["HP"] -= damage
        print(f"They did {damage} damage, you are now at {partyDict[hero]["HP"]} Hp")

def hero_atk():
    time.sleep(0.75)
    atkRoll = random.randint(1, 20)
    atk = atkRoll + partyDict[hero]["AtkMod"]
    if atkRoll == 20:
        print("Critical hit")
        hit(2)
    elif atkRoll == 1:
        print("Critical miss")
    elif atk >= enemyDict[enemy]["AC"]:
        print("Hit")
        hit(1)
    else:
        print("Miss")
    global heroTurn
    heroTurn = not heroTurn
    time.sleep(0.75)
def enemy_atk():
    time.sleep(0.75)
    atkRoll = random.randint(1, 20)
    atk = atkRoll + enemyDict[enemy]["AtkMod"]
    if atkRoll == 20:
        print("Critical hit")
        hit(2)
    elif atkRoll == 1:
        print("Critical miss")
    elif atk >= partyDict[hero]["AC"]:
        print("Hit")
        hit(1)
    else:
        print("Miss")
    global heroTurn
    heroTurn = not heroTurn
    time.sleep(0.75)

if heroTurn:
    hero_atk()
    if enemyDict[enemy]["HP"] > 0:
        while enemyDict[enemy]["HP"] > 0:
            print("Enemy's turn")
            enemy_atk()
            if partyDict[hero]["HP"] <= 0:
                print("You lost...")
                break
            print("Your turn")
            hero_atk()
        else:
            print("You won, good job!")
    else:
        print("You won, good job!")
else:
    enemy_atk()
    if partyDict[hero]["HP"] > 0:
        while partyDict[hero]["HP"] > 0:
            print("Your turn")
            hero_atk()
            if enemyDict[enemy]["HP"] <= 0:
                print("You won, good job!")
                break
            print("Enemy's turn")
            enemy_atk()
        else:
            print("You lost...")
    else:
        print("You lost...")