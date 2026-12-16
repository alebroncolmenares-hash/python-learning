# Program: While Loops
# Purpose: Generate sequences of numbers and control loop
#          iterations using while statements.
# Concepts: Variables, while loops, comparisons, decrementing, indentation

# ----------------------------------------
# Guided Practice
# ----------------------------------------

# Example 1: Count from 1 to 3
print("Example 1:")
number = 1

while number <= 3:
    print(number)
    number += 1

# Trace
# 1 2 3

# Example 2: Count down from 5 to 1
print("Example 2:")
number = 5

while number > 0:
    print(number)
    number -= 1

# Trace
# 5 4 3 2 1

# Example 3: Print even numbers from 2 to 10
print("Example 3:")
number = 2

while number <= 10:
    print(number)
    number += 2

# Trace
# 2 4 6 8 10

# Example 4: Initially false condition
print("Example 4:")
number = 10

while number < 5:
    print(number)
    number += 1

# Trace
# No output, as the condition is false from the start

# ------------------------------------------------
# Independent Challenge: Pirate Ship Countdown
# ------------------------------------------------

# Requirements
# Display the departure preparation message.
# Initialize a countdown variable at 10.
# Use a while loop.
# Display every integer from 10 down to 1.
# Decrease the variable during each iteration.
# Do not display zero.
# Display the final departure message outside the loop.

# Program: Pirate Ship Countdown
print("Preparing the Wayward Tide for departure...")
countdown = 10

while countdown > 0:
    print(countdown)
    countdown -= 1

print("The Wayward Tide is ready to sail!")

