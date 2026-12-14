# Program: Running Totals and Accumulators
# Purpose: Practice accumulating values across loop iterations
#          and calculate the sum of integers from 1 to 100.
# Concepts: Variables, for loops, range(), iteration,
#           accumulators, augmented assignment, indentation,
#           and f-strings.

# ----------------------------------------
# Guided Practice
# ----------------------------------------

# Example 1: Basic accumulator
print("Example 1: Basic accumulator")

total = 0

for number in range(1, 6):
    total += number

print(total)

# Calculation trace:
# 0 + 1 = 1
# 1 + 2 = 3
# 3 + 3 = 6
# 6 + 4 = 10
# 10 + 5 = 15

# ----------------------------------------
# Prediction Practice
# ----------------------------------------

# Example 2: Initialize the accumulator at zero
print("\nExample 2: Starting at zero")

total = 0

for number in range(1, 4):
    total += number

print(total)

# Calculation trace:
# 0 + 1 = 1
# 1 + 2 = 3
# 3 + 3 = 6

# Example 3: Initialize the accumulator at ten
print("\nExample 3: Starting at ten")

total = 10

for number in range(1, 4):
    total += number

print(total)

# Calculation trace:
# 10 + 1 = 11
# 11 + 2 = 13
# 13 + 3 = 16

# Example 4: Demonstrate resetting inside the loop
print("\nExample 4: Resetting the accumulator")

for number in range(1, 4):
    total = 0
    total += number

print(total)

# Calculation trace:
# 0 + 1 = 1
# 0 + 2 = 2
# 0 + 3 = 3

# ----------------------------------------
# Independent Challenge
# ----------------------------------------

# Requirements:
# Write a rough plan in comments.
# Initialize the accumulator before the loop.
# Use for and range() to include 1 through 100.
# Update the accumulator using +=.
# Display the final total using an f-string.
# Print a completion message.

print("\nIndependent Challenge: Running Totals")

total_sum = 0

for number in range(1, 101):
    total_sum += number

print(f"The sum of numbers from 1 to 100 is {total_sum}.")
print("Calculation complete!")