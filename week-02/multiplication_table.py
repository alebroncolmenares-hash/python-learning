# ------------------------------------------------------
# Independent Challenge: Multiplication Table Generator
# -------------------------------------------------------

# Program: Multiplication Table
# Purpose: Generate and display a multiplication table for numbers 1–10.
# Concepts: Variables, for loops, nested loops, range(), arithmetic operations,
#           f-strings, and indentation.

# Requirements:
# Print an introductory message.
# Use an outer loop to iterate through numbers 1–10.
# Use an inner loop to iterate through numbers 1–10.
# Calculate the product of both numbers.
# Display each multiplication equation using an f-string.
# Separate each multiplication table with a blank line.
# Print a completion message.
# Run and verify the program.

print("Multiplication Table Generator\n")

for x in range(1, 11):
    for y in range(1, 11):
        print(f"{x} x {y} = {x * y}")

    print()

print("Multiplication table complete!")
