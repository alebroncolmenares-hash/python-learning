# ----------------------------------------
# Guided Practice
# ----------------------------------------

import random

print("Example 1:")

responses = ["Yes", "No", "Maybe"]

answer = random.choice(responses)

print(answer)

print("\nExample 2:")

question = input("Enter a question: ")

print(f"Your question: {question}")

print("\nExample 3:")

island = input("Enter an island name: ").strip()

print(f"Island: [{island}]")

print("\nExample 4:")

name = input("Enter your pirate name: ").strip()

if name == "":
    print("A pirate name is required.")
else:
    print(f"Welcome aboard, {name}!")

print("\nExample 5:")

islands = [
    "Driftwood Cay",
    "Serpent's Canopy",
    "Stormbreak Isle",
    "Ironclad Forge",
    "Dead Man's Crown"
]

captain = input("Enter the captain's name: ").strip()

if captain == "":
    print("A captain's name is required.")
else:
    destination = random.choice(islands)
    print(f"Captain: {captain}")
    print(f"Next destination: {destination}")

print("Destination selection complete!")

# ----------------------------------------
# Idependent Challenge - Magic 8  Ball
# ----------------------------------------

# Program: Magic 8 Ball

# Purpose: Prompt the user for a yes/no question, validate that the input is not empty,
#          and display a randomly selected Magic 8 Ball response using f-strings.

# Concepts: lists, input(), .strip(), random.choice(), f-strings, if, else

# Requirements:
# 1. Import the `random` module and show a welcome message.  
# 2. Put all nine responses you need into one list.  
# 3. Ask the user for a question and clean it up with `.strip()`.  
# 4. Use an if/else statement to check if the question is empty:  
#   - If it is, show an error message.  
#   - If it’s good to go, pick a random response and show both the question and the answer using f-strings.  
# 5. At the end, print a completion message no matter whether the input was valid or not.  

import random

# 1. Display a welcome message
print("\nWelcome to the Magic 8 Ball!\n")

# 2. Create a list containing all nine required responses
responses = [
    "Yes, definitely.",
    "It is certain.",
    "Most likely.",
    "Ask again later.",
    "Cannot predict now.",
    "Reply hazy, try again.",
    "My reply is no.",
    "Don't count on it.",
    "Very doubtful.",
]

# 3. Ask the user to enter a question and remove surrounding whitespace
question = input("Enter your question: ").strip()

# 4. Validate the question with if/else
if question == "":
    print("\nError: You didn't enter a question. Please try again.")
else:
    selected_response = random.choice(responses)
    print(f"\nYour question: {question}")
    print(f"Magic 8 Ball says: {selected_response}")

# 5. Display a completion message regardless of input validity
print("\nFortune telling complete!")
