# Program: Even and Odd Numbers
# Purpose: Classify integers as even or odd using a for loop
#          and conditional statements.
# Concepts: Variables, for loops, range(), modulus operator,
#           comparison operators, conditionals, and f-strings.

# Write a program that classifies integers from 1 to 20 as even or odd.
print("Classifying integers from 1 to 20 as even or odd:")
for number in range(1, 21):
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")

print("Classification complete!")