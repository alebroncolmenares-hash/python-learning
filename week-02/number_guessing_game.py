# Program: Number Guessing Game
# Purpose: Generate a random secret number, validate player guesses,
#          provide feedback, and track valid attempts until the player wins.
# Concepts: random.randint(), while loops, input(), strip(), isascii(),
#           isdigit(), int(), if/elif/else, comparison operators,
#           logical operators, continue, break, counters, and f-strings.

import random

# Random integer
print("Example 1:")

number = random.randint(1, 10)
print(f"Random number: {number}")

# Validate numeric input
print("\nExample 2:")

value = input("Enter a whole number: ").strip()

if value.isascii() and value.isdigit():
    number = int(value)
    print(f"Valid number: {number}")
else:
    print("Invalid input.")

# Validate a range
print("\nExample 3:")

number = 75

if number < 1 or number > 100:
    print("Number is outside the valid range.")
else:
    print("Number is within the valid range.")

# Exit a loop
print("\nExample 4:")

while True:
    command = input("Type exit to stop: ").strip()

    if command == "exit":
        break

    print(f"You entered: {command}")

print("Loop complete!")

# Count valid entries
print("\nExample 5:")

attempts = 0

while attempts < 3:
    value = input("Enter a whole number: ").strip()

    if not (value.isascii() and value.isdigit()):
        print("Invalid input.")
        continue

    attempts += 1
    print(f"Valid entry: {value}")
    print(f"Attempts: {attempts}")

print("Practice complete!")

# Compare numbers
print("\nExample 6:")

target = 50
number = 35

if number < target:
    print("Too low!")
elif number > target:
    print("Too high!")
else:
    print("Correct!")

# Semi-Guided Practice: The Pirate's Lock

secret_number = random.randint(1, 25)
attempts = 0

while True:

    guess = input("Guess a number between 1 and 25: ").strip()

  
    if not (guess.isascii() and guess.isdigit()):
        print("Invalid input.")
        continue

    guess = int(guess)

    
    if guess < 1 or guess > 25:
        print("Number is outside the valid range.")
        continue

    attempts += 1

    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Correct! You unlocked the treasure chest!")
        break

print(f"Total attempts: {attempts}")
print("Quest complete!")


# Independent Challenge: Pirate's Secret Number Game

# Program: Pirate's Secret Number Game
# Purpose: Generate a secret number between 1 and 100, validate player guesses
#          for numeric format and range, give high/low hints, and display
#          the secret number and total valid attempts upon winning.
# Concepts: random.randint(), while True, input(), .strip(), .isascii(),
#           .isdigit(), int(), if/elif/else, logical operators (or, not),
#           continue, break, counters, and f-strings.

# Requirements:
# - Complete the documentation: purpose, concepts, requirements, and rough plan.
# - Display a pirate-themed welcome message and instructions.
# - Generate one random secret number between 1 and 100 before the loop.
# - Initialize an attempts counter.
# - Use a while loop to repeatedly request guesses.
# - Clean input and reject invalid numeric text before conversion.
# - Convert valid numeric input into an integer.
# - Reject numbers outside the range of 1–100.
# - Skip invalid guesses without incrementing attempts.
# - Increment the counter for every valid guess.
# - Use if/elif/else to provide comparison feedback and break when correct.
# - Display the secret number and total attempts using f-strings.
# - Display a completion message outside the loop.

print("Welcome to the Pirate's Secret Number Game!\n")
print("A mysterious treasure chest has been discovered aboard the Wayward Tide.\n")
print("Guess the secret number between 1 and 100.")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    guess_input = input("\nEnter your guess: ").strip()

    if not (guess_input.isascii() and guess_input.isdigit()):
        print("Invalid input. Enter a whole number.")
        continue

    guess = int(guess_input)

    if guess < 1 or guess > 100:
        print("Enter a number between 1 and 100.")
        continue

    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Correct! You unlocked the treasure chest!")
        break

print(f"\nSecret number: {secret_number}")
print(f"Total attempts: {attempts}")

print("\nNumber guessing game complete!")

