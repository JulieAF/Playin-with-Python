import random
import time

available_adventurers = {
    "Knight": {
        "role": "Tank",
        "health": 120,
        "attack": 18,
        "defense": 15,
    },
    "Wizard": {
        "role": "Mage",
        "health": 70,
        "attack": 28,
        "defense": 5,
    },
    "Ranger": {
        "role": "Scout",
        "health": 90,
        "attack": 20,
        "defense": 10,
    },
    "Cleric": {
        "role": "Healer",
        "health": 95,
        "attack": 12,
        "defense": 12,
    },
    "Rogue": {
        "role": "Stealth",
        "health": 80,
        "attack": 24,
        "defense": 8,
    },
}

quests = [
    "Slay the Dragon",
    "Rescue the Prince",
    "Explore the Haunted Ruins",
    "Recover the Lost Relic",
    "Defend the Village",
]

# Give every adventurer a random level and bonus stats
for stats in available_adventurers.values():
    level = random.randint(1, 5)

    stats["level"] = level
    stats["health"] += level * 8
    stats["attack"] += level * 3
    stats["defense"] += level * 2

party = []

print("=== Available Adventurers ===")

for name, stats in available_adventurers.items():
    print(f"\n{name}")
    print(f" Role: {stats['role']}")
    print(f" Level: {stats['level']}")
    print(f" HP: {stats['health']}")
    print(f" ATK: {stats['attack']}")
    print(f" DEF: {stats['defense']}")

    answer = input("Recruit this adventurer? (y/n): ").lower()

    if answer == "y":
        party.append((name, stats))

print("\n=== Quest Party ===")

if len(party) == 0:
    print("No one joined your quest!")
else:
    for name, stats in party:
        print(f"{name} (Level {stats['level']} {stats['role']})")

total_health = sum(stats["health"] for _, stats in party)
total_attack = sum(stats["attack"] for _, stats in party)
total_defense = sum(stats["defense"] for _, stats in party)

print("\n=== Party Stats ===")
print(f"Health : {total_health}")
print(f"Attack : {total_attack}")
print(f"Defense: {total_defense}")

power = total_health + total_attack + total_defense

print(f"\nParty Power: {power}")

if power >= 500:
    print("Legendary party assembled!")
elif power >= 350:
    print("A strong group of adventurers.")
elif power > 0:
    print("Your party may struggle on difficult quests.")

if len(party) >= 3:
    quest = random.choice(quests)

    print("\n=== Quest Assigned ===")
    print(f"Mission : {quest['name']}")
    print(f"Terrain: {quest['terrain']}")
else:
    print("\nYou need at least 3 adventurers before beginning the quest.")
    {"name": "Slay the Dragon", "terrain": "Volcanic Mountains"},
    {"name": "Rescue the Prince", "terrain": "Dark Forest"},
    {"name": "Explore the Haunted Ruins", "terrain": "Ancient Desert"},
    {"name": "Recover the Lost Relic", "terrain": "Crystal Caves"},
    {"name": "Defend the Village", "terrain": "Rolling Plains"},
weather_events = [
    {
        "name": "The Whispering Fog",
        "description": "A thick gray mist crawls across the land. Something moves just beyond sight...",
        "effect": "Visibility reduced. Monsters gain +10 stealth.",
        "danger": 3,
    },
    {
        "name": "Blood Moon Storm",
        "description": "The sky turns crimson as thunder shakes the forgotten valleys.",
        "effect": "Enemies become stronger under the blood moon.",
        "danger": 5,
    },
    {
        "name": "The Hollow Wind",
        "description": "Cold winds howl through empty forests, carrying voices of the lost.",
        "effect": "Travel speed reduced. Morale decreases.",
        "danger": 2,
    },
    {
        "name": "Black Rain",
        "description": "Dark droplets fall from the sky. The earth beneath your feet begins to rot.",
        "effect": "Plants become corrupted. Poison chance increases.",
        "danger": 4,
    },
    {
        "name": "Ghostly Snowfall",
        "description": "Frozen flakes drift downward, glowing with pale spirits.",
        "effect": "Ancient ruins become visible.",
        "danger": 3,
    },
    {
        "name": "Silent Thunder",
        "description": "Lightning flashes across the sky, but no sound follows...",
        "effect": "Rare creatures appear.",
        "danger": 5,
    },
    {
        "name": "Normal Night",
        "description": "The stars shine sparkly above the wilderness.",
        "effect": "Safe travel.",
        "danger": 0,
    },
]


def generate_weather():
    return random.choice(weather_events)


def display_weather(weather):
    print("\n🌩️ TERRAIN QUEST WEATHER REPORT 🌩️")
    print("-" * 35)
    time.sleep(1)

    print(f"☁️ Event: {weather['name']}")
    time.sleep(0.5)

    print(f"\n{weather['description']}")
    time.sleep(0.5)

    print(f"\n⚔️ Effect: {weather['effect']}")
    print(f"☠️ Danger Level: {weather['danger']}/5")


def weather_roll():
    weather = generate_weather()
    display_weather(weather)

    if weather["danger"] >= 4:
        print("\n⚠️ Warning: Something dangerous approaches...")
    elif weather["danger"] == 0:
        print("\n✨ The land feels strangely peaceful...")


# Run weather system
weather_roll()
print("🧙 Potion Quest")
print("You need to gather ingredients for a healing potion.")

ingredients = []
print("Your ingredient bag is empty.")
print("🧙 Potion Quest")
print("You need to gather ingredients for a healing potion.")

ingredients = []

print("🌸 You found a Moonflower!")
ingredients.append("Moonflower")

print("Ingredients:", ingredients)
print("🧙 Potion Quest")
print("You need to gather ingredients for a healing potion.")

ingredients = []

print("🌸 You found a Moonflower!")
ingredients.append("Moonflower")

print("💧 You collected Crystal Water from a nearby spring!")
ingredients.append("Crystal Water")

print("Ingredients:", ingredients)
print("🧙 Potion Quest")
print("You need to gather ingredients for a healing potion.")

ingredients = []

print("🌸 You found a Moonflower!")
ingredients.append("Moonflower")

print("💧 You collected Crystal Water from a nearby spring!")
ingredients.append("Crystal Water")

print("🐉 You discovered a Dragon Scale!")
ingredients.append("Dragon Scale")

print("Ingredients:", ingredients)
print("🧙 Potion Quest")
print("You need to gather ingredients for a healing potion.")

ingredients = []

print("🌸 You found a Moonflower!")
ingredients.append("Moonflower")

print("💧 You collected Crystal Water from a nearby spring!")
ingredients.append("Crystal Water")

print("🐉 You discovered a Dragon Scale!")
ingredients.append("Dragon Scale")

required_ingredients = ["Moonflower", "Crystal Water", "Dragon Scale"]

print("\n🧪 Checking ingredients...")

if all(item in ingredients for item in required_ingredients):
    print("✨ You have everything you need!")
    print("🧪 The healing potion is ready to brew!")
else:
    print("❌ You're still missing an ingredient.")

print("\nYour ingredients:")
for ingredient in ingredients:
    print(f"- {ingredient}")
potions = []

print("🧪 Brewing a Mana Potion...")
potions.append("Mana Potion")

print("Potions:", potions)
potions = []

print("🧪 Brewing a Mana Potion...")
potions.append("Mana Potion")

print("🧪 Brewing a Strength Potion...")
potions.append("Strength Potion")

print("Potions:", potions)
potions = []

print("🧪 Brewing a Mana Potion...")
potions.append("Mana Potion")

print("🧪 Brewing a Strength Potion...")
potions.append("Strength Potion")

print("🧪 Brewing a Protection Potion...")
potions.append("Protection Potion")

print("\nPotions:", potions)
potions = []

print("🧪 Brewing a Mana Potion...")
potions.append("Mana Potion")

print("🧪 Brewing a Strength Potion...")
potions.append("Strength Potion")

print("🧪 Brewing a Protection Potion...")
potions.append("Protection Potion")

required_potions = ["Mana Potion", "Strength Potion", "Protection Potion"]

print("\n🔮 Checking your potion collection...")

if all(potion in potions for potion in required_potions):
    print("✨ You have collected all the required potions!")
    print("🧙 You may visit the Wizard.")
else:
    print("❌ You don't have enough potions.")
    potions = []

print("🧪 Brewing a Mana Potion...")
potions.append("Mana Potion")

print("🧪 Brewing a Strength Potion...")
potions.append("Strength Potion")

print("🧪 Brewing a Protection Potion...")
potions.append("Protection Potion")

required_potions = ["Mana Potion", "Strength Potion", "Protection Potion"]

print("\n🔮 Checking your potion collection...")

if all(potion in potions for potion in required_potions):
    print("✨ You have collected all the required potions!")
    print("🧙 You may visit the Wizard.")

    print("\n🏰 You arrive at the Wizard's tower.")
    print("🧙‍♂️ Wizard: 'Ah! You have brought the potions I requested.'")
    print("🧙‍♂️ Wizard: 'I have something important to tell you...'")
else:
    print("❌ You don't have enough potions.")
    print("🚫 The Wizard will not see you yet.")
print("🏰 You enter the Wizard's tower.")
print("The room is filled with glowing books and bubbling cauldrons.")
print("🧙‍♂️ A mysterious wizard approaches you.")

wizard_met = True

if wizard_met:
    print("✨ You have met the Wizard!")
print("🏰 You enter the Wizard's tower.")
print("The room is filled with glowing books and bubbling cauldrons.")

wizard_met = True

if wizard_met:
    print("✨ You have met the Wizard!")
    print("🧙‍♂️ Wizard: Welcome, brave adventurer.")
    print("🧙‍♂️ Wizard: I have been expecting you.")
wizard_name = "Eldrin"

print("🏰 You enter the Wizard's tower.")
print("The room is filled with glowing books and bubbling cauldrons.")

wizard_met = True

if wizard_met:
    print(f"✨ You have met Wizard {wizard_name}!")
    print(f"🧙‍♂️ {wizard_name}: Welcome, brave adventurer.")
    print(f"🧙‍♂️ {wizard_name}: I have been expecting you.")
wizard_name = "Eldrin"

print("🏰 You enter the Wizard's tower.")

wizard_met = True

if wizard_met:
    print(f"✨ You have met Wizard {wizard_name}!")
    print(f"🧙‍♂️ {wizard_name}: Welcome, brave adventurer.")
    print(f"🧙‍♂️ {wizard_name}: I have been expecting you.")
    print(f"🧙‍♂️ {wizard_name}: The forest has become dangerous.")
    print(f"🧙‍♂️ {wizard_name}: I need you to investigate what is happening.")
wizard_name = "Eldrin"

print("🏰 You enter the Wizard's tower.")

wizard_met = True
quest_accepted = False

if wizard_met:
    print(f"✨ You have met Wizard {wizard_name}!")
    print(f"🧙‍♂️ {wizard_name}: Welcome, brave adventurer.")
    print(f"🧙‍♂️ {wizard_name}: I have a quest for you.")
    print(f"🧙‍♂️ {wizard_name}: The forest has become dangerous.")

    quest_accepted = True

if quest_accepted:
    print("\n📜 QUEST ACCEPTED!")
    print("Investigate the mysterious forest.")
print("You walk confidently into the forest...")
print("CRACK!")
print("You fall into a hidden pitfall.")
health = 100

print("The fall hurts!")
health -= 15

print(f"Health: {health}")
import time

print("You find a quiet clearing and decide to rest.")
time.sleep(3)
print("You wake up feeling slightly better.")
stamina = 100

print("The journey has been exhausting.")
stamina -= 30

print(f"Stamina remaining: {stamina}")
directions = ["north", "south", "east", "west"]

print("You check your map.")
print("Unfortunately, the map is upside down.")
print("You have no idea where you are.")
print("You discover a mysterious trail.")
print("A sign reads: 'SHORTCUT - probably safe.'")
print("You decide to take your chances.")
print("The shortcut seemed like a good idea...")
print("It was not.")
print("You step on a pressure plate.")
health = 85

potion = 20
health += potion

print("You drink a healing potion.")
print(f"Health restored to {health}.")
print("Night falls.")
print("You build a small campfire and make camp.")

time.sleep(2)

print("The fire keeps the creatures away.")
print("You wake up at sunrise.")
print("You survived the night.")
print("Your quest continues.")


class Witch:
    def __init__(self, name):
        self.name = name


witch = Witch("Morrigan")

print(f"You meet a mysterious witch named {witch.name}.")


class Hero:
    def __init__(self, name):
        self.name = name


hero = Hero("Adventurer")

print(f"{hero.name} is on a dangerous quest.")


def offer_help(self):
    print(f"{self.name}: 'I can give you everything you need to finish your quest.'")


witch.offer_help()


def give_gift(self, gift):
    print(f"{self.name} gives you {gift}.")


witch.give_gift("an enchanted lantern")


def accept_gift(self, gift):
    print(f"{self.name} accepts {gift}.")


hero.accept_gift("the enchanted lantern")
witch.give_gift("a silver sword")
hero.accept_gift("the silver sword")


def question_witch(self):
    print(f"{self.name}: 'Why are you helping me?'")


hero.question_witch()


def reveal_condition(self):
    print(f"{self.name}: 'Of course, nothing is ever truly free.'")


witch.reveal_condition()
choice = input("Do you trust the witch? (yes/no): ").lower()

if choice == "yes":
    print("You follow the witch deeper into the forest.")
else:
    print("You leave the witch behind and continue the quest alone.")
print("\nThe hero looks at everything the witch has given them.")
print("She has given you exactly what you need.")
print("But you still don't know what she wants in return.")
hero = {"name": "Arin", "health": 100, "strength": 10, "discipline": 5}

print(f"{hero['name']} has arrived in the mountains.")
monk = {"name": "Master Ren", "wisdom": 100, "patience": 100}

print(f"{monk['name']} will train {hero['name']}.")
mountain = {"name": "Mount Kairo", "height": 12000, "temperature": 25}

print(f"{hero['name']} begins training on {mountain['name']}.")
mountain = {"name": "Mount Kairo", "height": 12000, "temperature": 25}

print(f"{hero['name']} begins training on {mountain['name']}.")


def train_strength(hero):
    hero["strength"] += 5
    print(f"{hero['name']} trains with heavy stones.")


train_strength(hero)


def climb_mountain(hero):
    hero["health"] -= 10
    hero["discipline"] += 3
    print(f"{hero['name']} climbs higher into the mountains.")


climb_mountain(hero)


def monk_lesson(monk, hero):
    hero["discipline"] += monk["wisdom"] // 20
    print(f"{monk['name']} teaches {hero['name']} the importance of patience.")


monk_lesson(monk, hero)


def spar(hero, monk):
    hero["health"] -= 5
    hero["strength"] += 3
    hero["discipline"] += 2
    print(f"{hero['name']} spars with {monk['name']}.")


spar(hero, monk)


def final_challenge(hero):
    required_strength = 20
    required_discipline = 15

    if (
        hero["strength"] >= required_strength
        and hero["discipline"] >= required_discipline
    ):
        print(f"{hero['name']} has passed the final challenge!")
    else:
        print(f"{hero['name']} must continue training.")


final_challenge(hero)
print("\n--- Training Complete ---")
print(f"Hero: {hero['name']}")
print(f"Health: {hero['health']}")
print(f"Strength: {hero['strength']}")
print(f"Discipline: {hero['discipline']}")
village = {
    "homes": 0,
    "well": False,
    "fields": False,
    "workshops": False,
    "roads": False,
    "meeting_hall": False,
    "gardens": False,
}

debris_cleared = True
village["homes"] = 5
village["well"] = True
village["fields"] = True
village["workshops"] = True
village["roads"] = True
village["meeting_hall"] = True
village["gardens"] = True
villagers_returned = True
village_rebuilt = all(
    [
        debris_cleared,
        village["homes"] > 0,
        village["well"],
        village["fields"],
        village["workshops"],
        village["roads"],
        village["meeting_hall"],
        village["gardens"],
        villagers_returned,
    ]
)

print("The village has been rebuilt:", village_rebuilt)
weapons = ["Sword", "Bow", "Battle Axe", "Spear", "Magic Staff"]

print("Welcome, brave hero!")
print("Available weapons:")

for weapon in weapons:
    print(weapon)
weapons = ["Sword", "Bow", "Battle Axe", "Spear", "Magic Staff"]

print("Choose your weapon:")

for number, weapon in enumerate(weapons, start=1):
    print(f"{number}. {weapon}")
weapons = {"Sword": 25, "Bow": 20, "Battle Axe": 35, "Spear": 22, "Magic Staff": 30}

for weapon, damage in weapons.items():
    print(f"{weapon} deals {damage} damage.")
weapons = ["Sword", "Bow", "Battle Axe", "Spear", "Magic Staff"]

choice = input("Choose your weapon: ").title()

if choice in weapons:
    print(f"You have chosen the {choice}!")
else:
    print("That weapon is not available.")
weapons = ["Sword", "Bow", "Battle Axe", "Spear", "Magic Staff"] while True:    choice = input("Choose your weapon: ").strip().title()    if choice in weapons:        print(f"You equip the {choice}.")        break    else:        print("Invalid choice. Try again.")
enemies = {    "Goblin": "Sword",    "Dragon": "Spear",    "Skeleton": "Battle Axe",    "Dark Wizard": "Bow"}for enemy, weakness in enemies.items():    print(f"{enemy} is vulnerable to the {weakness}.")
enemy_weaknesses = {    "Goblin": "Sword",    "Dragon": "Spear",    "Skeleton": "Battle Axe",    "Dark Wizard": "Bow"}enemy = input("Which enemy do you face? ").strip().title()weapon = input("Which weapon will you use? ").strip().title()if enemy in enemy_weaknesses:    if weapon == enemy_weaknesses[enemy]:        print("Your weapon is effective! You have the advantage.")    else:        print("Your weapon is not ideal for this enemy.")else:    print("This enemy is unknown.")
enemy_weaknesses = {    "Goblin": "Sword",    "Dragon": "Spear",    "Skeleton": "Battle Axe",    "Dark Wizard": "Bow"}enemy = input("Which enemy are you preparing to fight? ").strip().title()if enemy in enemy_weaknesses:    recommended_weapon = enemy_weaknesses[enemy]    print(f"The best weapon against the {enemy} is the {recommended_weapon}.")else:    print("Scout the enemy before choosing your weapon.")
weapon_abilities = {    "Sword": "Power Strike",    "Bow": "Piercing Arrow",    "Battle Axe": "Cleave",    "Spear": "Dragon Piercer",    "Magic Staff": "Arcane Blast"}weapon = input("Choose your weapon: ").strip().title()if weapon in weapon_abilities:    ability = weapon_abilities[weapon]    print(f"You equipped the {weapon}!")    print(f"Special ability unlocked: {ability}")else:    print("You do not have that weapon.")
weapons = {    "Sword": {"damage": 25, "ability": "Power Strike"},    "Bow": {"damage": 20, "ability": "Piercing Arrow"},    "Battle Axe": {"damage": 35, "ability": "Cleave"},    "Spear": {"damage": 22, "ability": "Dragon Piercer"},    "Magic Staff": {"damage": 30, "ability": "Arcane Blast"}}enemies = {    "Goblin": {"health": 20, "weakness": "Sword"},    "Dragon": {"health": 40, "weakness": "Spear"},    "Skeleton": {"health": 25, "weakness": "Battle Axe"},    "Dark Wizard": {"health": 30, "weakness": "Bow"}}print("=== THE MEDIEVAL WEAPON QUEST ===")print("Enemies: Goblin, Dragon, Skeleton, Dark Wizard")enemy = input("Choose your enemy: ").strip().title()if enemy not in enemies:    print("That enemy does not exist.")else:    print("\nAvailable weapons:")    for weapon in weapons:        print(weapon)    choice = input("\nChoose your weapon: ").strip().title()    if choice not in weapons:        print("You do not have that weapon.")    else:        damage = weapons[choice]["damage"]        ability = weapons[choice]["ability"]        if choice == enemies[enemy]["weakness"]:            damage *= 2            print("\nYou chose the enemy's weakness!")        print(f"\nYou attack the {enemy}!")        print(f"You use {ability}!")        print(f"You deal {damage} damage.")        if damage >= enemies[enemy]["health"]:            print(f"You defeated the {enemy}!")        else:            print(f"The {enemy} survives with "                  f"{enemies[enemy]['health'] - damage} health.")        print("\nQuest complete!")
def choose_familiar():
    print("Choose your magical familiar:")
    familiars = ["Wolf", "Raven", "Cat"]

def show_familiars():
    for familiar in familiars:
        print(familiar)
        def choose_familiar():
    show_familiars()
    choice = input("Which familiar will you choose? ").capitalize()

    if choice in familiars:
        return choice
    else:
        print("That familiar is not available.")
        return None
    wolf = {
    "name": "Wolf",
    "ability": "Tracking",
    "description": "Can track enemies through the forest."
}
raven = {
    "name": "Raven",
    "ability": "Scouting",
    "description": "Can fly ahead and scout dangerous areas."
}
cat = {
    "name": "Cat",
    "ability": "Stealth",
    "description": "Can move silently and avoid detection."
}
def bond_with_familiar(familiar):
    print(f"The hero begins bonding with their {familiar}.")
    print("A magical connection begins to form!")
    def name_familiar():
    name = input("What would you like to name your familiar? ")
    print(f"Your familiar is now named {name}!")
    return name 
def display_familiar(familiar, name):
    print("\nYour Familiar")
    print(f"Type: {familiar}")
    print(f"Name: {name}")
    hero = {
    "name": "Hero",
    "familiar": None
}

hero["familiar"] = {
    "type": choose_familiar(),
    "name": name_familiar()
}

print("Your familiar has been saved!")
print(hero)
sidekicks = ["Wizard", "Warrior", "Rogue"]

print("Choose a sidekick:")
for number, sidekick in enumerate(sidekicks, 1):
    print(f"{number}. {sidekick}")
    choice = int(input("Enter your choice: "))
chosen_sidekick = sidekicks[choice - 1]

print(f"You chose the {chosen_sidekick}!")
abilities = {
    "Wizard": "powerful magic",
    "Warrior": "strong attacks",
    "Rogue": "stealth and speed"
}

print(f"The {chosen_sidekick} has {abilities[chosen_sidekick]}.")
personalities = {
    "Wizard": "wise and mysterious",
    "Warrior": "brave and loyal",
    "Rogue": "clever and sneaky"
}

print(f"The {chosen_sidekick} is {personalities[chosen_sidekick]}.")
strengths = {
    "Wizard": 8,
    "Warrior": 10,
    "Rogue": 7
}

print(f"Strength rating: {strengths[chosen_sidekick]}/10")
weaknesses = {
    "Wizard": "low physical strength",
    "Warrior": "slow movement",
    "Rogue": "weak defense"
}

print(f"Weakness: {weaknesses[chosen_sidekick]}")
loyalty = {
    "Wizard": 7,
    "Warrior": 10,
    "Rogue": 6
}

print(f"Loyalty rating: {loyalty[chosen_sidekick]}/10")
print(f"\nThe {chosen_sidekick} faces a dangerous challenge!")
print("They must decide how to respond.")
print("1. Face the challenge")
print("2. Run away")

decision = input("Choose an option: ")

if decision == "1":
    print(f"The {chosen_sidekick} bravely faces the challenge!")
else:
    print(f"The {chosen_sidekick} runs away to safety.")
if decision == "1":
    print(f"The {chosen_sidekick} proves they are the perfect companion!")
else:
    print(f"The {chosen_sidekick} may need to earn your trust again.")


heroine = "who_she_was"
heroine.awaken()
print("Something inside her knows there is more.")
def break_the_old_self():
    identity = "everything_she_once_knew"
    identity = None
    return "The old version of her can no longer survive."
def death_of_the_old_self():
    past = ["fear", "doubt", "expectations", "limitations"]
    past.clear()
    return "She dies to the life that once defined her."
heroine = None
future = None

print("Between who she was and who she will become, there is darkness.")
while heroine.holds_on:
    heroine.release()

print("She stops fighting the inevitable.")
def transform(pain):
    strength = pain + courage
    wisdom = strength * experience
    return wisdom
heroine.power = heroine.take_back("herself")
heroine.voice = "unapologetic"
heroine.worth = float("inf")
class NewEvolution:
    def __init__(self):
        self.fear = 0
        self.potential = float("inf")
        self.identity = "self_defined"

heroine = NewEvolution()
while True:
    heroine.evolve()
    heroine.learn()
    heroine.expand()
    def next_evolution():
    return {
        "past_self": "honored",
        "old_limits": "transcended",
        "new_self": "unbound",
        "status": "REBORN"
    }

print("She did not return as who she was. She returned as who she was meant to become.")

next_hero = Hero(name="Unknown", potential="Limitless")
mentor = Hero(name="The Last Guardian", status="Retiring")
mentor.discover(next_hero)
next_hero.training.start()
next_hero.learn(["courage", "discipline", "sacrifice"])
next_hero.experience += 1
for lesson in mentor.lifetime_lessons:
    next_hero.learn(lesson)
try:
    next_hero.complete_trial()
except Failure:
    next_hero.gain_experience()
    next_hero.strengthen_resolve()
next_hero.unlock_abilities()
next_hero.confidence += 100
next_hero.ready = False  # Still more to learn.
next_hero.missions.assign("Protect the innocent")
next_hero.missions.assign("Stand against darkness")
next_hero.missions.assign("Lead without fear")
mentor.intervene = False
next_hero.take_command()
next_hero.make_own_choices()
next_hero.receive(mantle=mentor.legacy)
next_hero.receive(title="Guardian")
mentor.legacy_holder = next_hero
mentor.active = False
mentor.weapons.decommission()
mentor.final_message = "The future belongs to you."
next_hero.status = "Active"
next_hero.title = "The New Guardian"
next_hero.protect_the_world()
print("The hero is gone. Long live the hero.")