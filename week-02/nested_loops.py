# Program: Nested Loops and Triangle Patterns
# Purpose: Use nested loops to generate number sequences,
#          rectangular patterns, and triangle patterns.
# Concepts: Variables, for loops, range(), nested loops,
#           outer and inner loops, print(), end parameter,
#           indentation, incrementing, decrementing

# ----------------------------------------
# Guided Practice
# ----------------------------------------

# Example 1: Execution order
print("Example 1:")
for x in range(1, 3):
    for y in range(1, 4):
        print(x, y)

# Trace
# 1 1
# 1 2
# 1 3
# 2 1
# 2 2
# 2 3

# Example 2: Rectangular pattern
print("Example 2:")
for row in range(4):
    for column in range(3):
        print("*", end="")

    print()

# Trace
# ***
# ***
# ***
# ***

# Example 3: Increasing triangle 
print("Example 3:")
for row in range(1, 5):
    for column in range(row):
        print("#", end="")

    print()

# Trace
# #
# ##
# ###
# ####

# Example 4: Decreasing triangle
print("Example 4:")
for row in range(4, 0, -1):
    for column in range(row):
        print("*", end="")

    print()

# Trace
# ****
# ***
# **
# *

# Example 5: Identation - Single line hash pattern
print("Example 5:")
for row in range(4):
    for column in range(3):
        print("#", end="")

print()

# Trace
# ############

# Example 6: Identation - Single line star pattern
print("Example 6:")
for row in range(2):
    for column in range(4):
        print("*", end="")

print()

# Trace
# ********

# ------------------------------------------------------
# Independent Challenge: Pirate Sail Pattern Generator
# ------------------------------------------------------

# Requirements:
# Continue in nested_loops.py under an Independent Practice section.
# Print an introductory message.
# Use nested loops to generate an increasing triangle of five rows.
# Use nested loops to generate a decreasing triangle of five rows.
# Use the end parameter correctly.
# Place empty print() statements at the correct indentation level.
# Print a completion message.
# Include descriptive comments and a rough plan.

# Implementation:

# Print introductory message
print("Preparing sails aboard the Wayward Tide...")

# Increasing triangle pattern
print("\nIncreasing Sail Pattern:")
for row in range(1, 6):
    for column in range(row):
        print("*", end="")
    print()  # Move to the next line after each row

# Decreasing triangle pattern
print("\nDecreasing Sail Pattern:")
for row in range(5, 0, -1):
    for column in range(row):
        print("*", end="")
    print()  # Move to the next line after each row

# Print completion message
print("\nSail preparation complete!")