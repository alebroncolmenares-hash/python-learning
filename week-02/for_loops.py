# Program: For Loops
# Purpose: Practice repeating instructions and iterating
#          through strings using for loops.
# Concepts: Variables, strings, for loops, iteration,
#           indentation, and f-strings.

# Iterate through each character
for letter in "Python":
    print(letter)

# Iterate through the captain's name
captain = "Cross"

for letter in captain:
    print(letter)

# Display each character with a message
word = "Code"

for letter in word:
    print(f"Current letter: {letter}")

# Demonstrate the difference between instructions inside
# and outside a for loop.
for letter in "RPG":
    print(letter)
    print("Inside the loop")

print("Outside the loop")