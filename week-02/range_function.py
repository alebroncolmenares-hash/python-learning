# Program: Range Function
# Purpose: Generate sequences of numbers and control loop
#          iterations using the range() function.
# Concepts: Variables, for loops, range(), iteration,
#           start, stop, step, and indentation.

# Guided Practice

# Example 1: Generate numbers from 0 to 4
print("Example 1:")
for number in range(5):
    print(number)

# Example 2: Generate numbers from 1 to 5
print("\nExample 2:")
for number in range(1, 6):
    print(number)

# Example 3: Generate even numbers from 2 to 10
print("\nExample 3:")
for number in range(2, 11, 2):
    print(number)

# Example 4: Count backward from 5 to 1
print("\nExample 4:")
for number in range(5, 0, -1):
    print(number)

print("Countdown complete!")

# Reinforcement - Range Predictions

# Example 5: Default start and excluded stop
# Expected output: 0, 1, 2, 3
print("\nExample 5:")
for number in range(4):
    print(number)

# Example 6: Specified start and stop
# Expected output: 3, 4, 5, 6, 7
print("\nExample 6:")
for number in range(3, 8):
    print(number)

# Example 7: Positive step of 3
# Expected output: 2, 5, 8, 11
print("\nExample 7:")
for number in range(2, 12, 3):
    print(number)

# Example 8: Negative step of -2
# Expected output: 10, 8, 6, 4, 2
print("\nExample 8:")
for number in range(10, 0, -2):
    print(number)

# Example 9: Empty range
# Expected output: No numbers (zero iterations)
print("\nExample 9:")
for number in range(1, 1):
    print(number)