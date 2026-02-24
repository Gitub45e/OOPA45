# ============================================================
#  U3B1 — OOP Intro Activity: RPG Guild Manager
#  Principles of Computing | Unit 03 - OOP Foundations
# ============================================================
#  In this activity, you'll build an RPG Guild Management
#  system from scratch using classes, __init__, and self.
#
#  TOTAL: 15 points (7 tasks)
#
#  HOW TO TEST: Run your file after each task. Compare your
#  output to the expected output shown in the comments.
#  Your output should match EXACTLY.
# ============================================================


# ============================================================
# TASK 1: Create the Hero class (2 pts)
# ============================================================
# Define a class called Hero with an __init__ that takes:
#   Parameters: name, role, level, hp
#   Default attributes:
#     - xp = 0
#     - is_alive = True
#
# Then create these 4 heroes and print each one's info:
#   - "Aria",    "Mage",     5,  80
#   - "Kael",    "Warrior",  7,  150
#   - "Mira",    "Healer",   4,  90
#   - "Dax",     "Rogue",    6,  100
#
# Print format for each: "name (role) — Lv.level | HP: hp | XP: xp"

print("=" * 55)
print("TASK 1: Heroes")
print("=" * 55)

# YOUR CODE HERE
class Hero:
    def __init__(self, name, role, level, hp):
        self.name = name
        self.role = role
        self.level = level
        self.hp = hp
        self.xp = 0
        self.is_alive = True
aria = Hero ("aria",  "Mage", 5, 80)
kael = Hero ("Kael",    "Warrior",  7,  150)
mira = Hero ("Mira", "Healer", 4, 90)
dax = Hero ("Dax", "Rogue", 6, 100)
print(f"{aria.name} {aria.role} - Lv.{aria.level}  HP: {aria.hp} Xp: {aria.xp}")
print(f"{kael.name} {kael.role} - Lv. {kael.level}, - HP:{kael.hp} Xp: {kael.xp}")
print(f"{mira.name} {mira.role} - Lv.{mira.level}, - HP:{mira.hp} Xp: {mira.xp}")
print(f"{dax.name} {dax.role} - Lv.{dax.level}, - Hp:{dax.hp} Xp: {dax.xp}")



# Expected Output:
# =======================================================
# TASK 1: Heroes
# =======================================================
# Aria (Mage) — Lv.5 | HP: 80 | XP: 0
# Kael (Warrior) — Lv.7 | HP: 150 | XP: 0
# Mira (Healer) — Lv.4 | HP: 90 | XP: 0
# Dax (Rogue) — Lv.6 | HP: 100 | XP: 0


# ============================================================
# TASK 2: Create the Weapon class (2 pts)
# ============================================================
# Define a class called Weapon with an __init__ that takes:
#   Parameters: name, damage, weapon_type
#   Default attributes:
#     - is_enchanted = False
#     - enchant_level = 0
#
# Then create these 4 weapons and print each one's info:
#   - "Flame Sword",    45, "Melee"
#   - "Frost Staff",    60, "Magic"
#   - "Shadow Dagger",  35, "Melee"
#   - "Thunder Bow",    50, "Ranged"
#
# Print format: "name (weapon_type) — damage DMG | Enchanted: is_enchanted"

print("\n" + "=" * 55)
print("TASK 2: Weapons")
print("=" * 55)

# YOUR CODE HERE
class Weapons:
    def __init__ (self,name, damage, weapon_type):
        self.name = name
        self.damage = damage
        self.weapon_type = weapon_type
        self.is_enchanted = False
W1 = Weapons("Flame Sword",    45, "Melee")
W2 = Weapons("Frost Staff",    60, "Magic")
W3 = Weapons("Shadow Dagger",  35, "Melee")
W4 = Weapons( "Thunder Bow", 50, "Ranged")
print(f"{W1.name}  - {W1.weapon_type} {W1.damage}")
print(f"{W2.name}  - {W2.weapon_type} {W2.damage}")
print(f"{W3.name}  - {W3.weapon_type} {W3.damage}")
print(f"{W4.name} - {W4.weapon_type} {W4.damage}")
# Expected Output:
# =======================================================
# TASK 2: Weapons
# =======================================================
# Flame Sword (Melee) — 45 DMG | Enchanted: False
# Frost Staff (Magic) — 60 DMG | Enchanted: False
# Shadow Dagger (Melee) — 35 DMG | Enchanted: False
# Thunder Bow (Ranged) — 50 DMG | Enchanted: False


# ============================================================
# TASK 3: Create the Potion class (2 pts)
# ============================================================
# Define a class called Potion with an __init__ that takes:
#   Parameters: name, effect, potency
#   Default attributes:
#     - quantity = 1
#
# Create these 3 potions:
#   - "Elixir of Life",   "heal",   50
#   - "Mana Surge",       "mana",   30
#   - "Berserk Brew",     "attack", 20
#
# After creating them, set the Elixir's quantity to 3
# and the Mana Surge's quantity to 5.
#
# Print format: "name (quantity) — effect +potency"

print("\n" + "=" * 55)
print("TASK 3: Potions")
print("=" * 55)

# YOUR CODE HERE
class Potions:
    def __init__ (self,name, damage, potion_type):
        self.name = name
        self.damage = damage
        self.potion_type = potion_type
        self.is_enchanted = False
P1 = Potions("Elixir of Life",   "heal",   50)
P2 = Potions("Mana Surge",       "mana",   30)
P3 = Potions( "Berserk Brew",     "attack", 20)
print(f"{P1.name}  - {P1.damage} {P1.potion_type}")
print(f"{P2.name}  - {P2.damage} {P2.potion_type}")
print(f"{P3.name}  - {P3.damage} {P3.potion_type}")




# Expected Output:
# =======================================================
# TASK 3: Potions
# =======================================================
# Elixir of Life (x3) — heal +50
# Mana Surge (x5) — mana +30
# Berserk Brew (x1) — attack +20


# ============================================================
# TASK 4: Party Roster — Objects in Lists (2 pts)
# ============================================================
# Using the 4 heroes you created in Task 1:
#
# a) Store all 4 heroes in a list called 'party'
#
# b) Loop through the party and print each hero
#    Format: "  [number] name — role (Lv.level)"
#    Number starts at 1
#
# c) Find and print the hero with the HIGHEST hp
#    Format: "Tank: name with hp"
#
# d) Calculate and print the total HP of the entire party
#    Format: "Total Party HP: total"

print("\n" + "=" * 55)
print("TASK 4: Party Roster")
print("=" * 55)

# YOUR CODE HERE
party = [ aria, kael, mira, dax]

for index, hero in enumerate(party):
    print(f"{aria.name} - {aria.hp}")
    print(f"{kael.name} - {kael.hp}")
    print(f"{mira.name} - {mira.hp}")
    print(f"{dax.name} - {dax.hp}")


hero_with_max = max(party, key=lambda hero: hero.hp)
print(hero_with_max.name)

total_hp = 0
for hero in party:
    total_hp += hero.hp
    print(f"{hero.name} - {hero.hp}")