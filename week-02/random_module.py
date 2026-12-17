# ----------------------------------------
# Guided Practice
# ----------------------------------------

import random

print("Example 1:")
number = random.randint(2, 9)

print(number)

print("\nExample 2:")

cookies = ["Thin Mints", "Samoas", "Tagalongs"]

selected_cookie = random.choice(cookies)

print(selected_cookie)

print("\nExample 3:")

crew = ["Captain", "Swordsman", "Navigator", "Doctor"]

selected = random.choice(crew)

print(f"Selected crew member: {selected}")

print("\nExample 4:")

for attempt in range(1, 6):
    number = random.randint(1, 10)
    print(f"Attempt {attempt}: {number}")

print("Generation complete!")

print("\nExample 5:")
for i in range(3):
    n = random.randint(1, 6)
    print(n)

print("\nExample 6:")
n = random.randint(1, 6)

for i in range(3):
    print(n)

# -----------------------------------------------------------
# Independent Challenge: Pirate Treasure Discovery Generator
# -----------------------------------------------------------

# Program:
# Random module

# Purpose:
# Simulate a treasure discovery aboard the Wayward Tide by randomly selecting
# a crew member, treasure type, and coin count (1–100), then classifying the haul.

# Concepts: 
# Lists, random.choice(), random.randint(), f-strings, if, elif, else, comparison operators

# Requirements:
# 1. Set up: import random and make the two lists.
# 2. Generate: pick a crew member and treasure, then roll the coins.
# 3. Report: print the results, then classify from highest to lowest.

# Introductory message
print("\nSearching for treasure aboard the Wayward Tide...\n")

# Lists for crew and treasure types
crew = ["Captain", "Swordsman", "Navigator", "Doctor"]
selected_crew = random.choice(crew)

print(f"Discoverer: {selected_crew}")

treasure = ["Gold Coins", "Silver Coins", "Emeralds", "Diamonds", "Ancient Relics"]
selected_treasure = random.choice(treasure)

print(f"Treasure: {selected_treasure}")

# Generate and display a random number of gold coins (1–100)
number = random.randint(1, 100)
print(f"Gold coins collected: {number}")

print()

# Classify discovery
if number >= 80:
    print("Legendary discovery!")
elif number >= 50:
    print("Rare discovery!")
elif number >= 25:
    print("Valuable discovery!")
else:
    print("Common discovery!")

# Completion message
print("\nTreasure discovery complete!")
