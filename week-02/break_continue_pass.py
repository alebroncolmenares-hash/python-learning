# Program: Break, Continue, and Pass
# Purpose: Demonstrate the use of break, continue,
#          and pass statements in loops.
# Concepts: Variables, for loops, while loops, range(),
#           comparisons, conditionals, modulus,
#           break, continue, pass, indentation

# ----------------------------------------
# Guided Practice
# ----------------------------------------

# Example 1: Break statement
print("Example 1: Break statement")
for number in range(1, 8):
    if number == 4:
        break

    print(number)

# Example 2: Continue statement
print("Example 2: Continue statement")
for number in range(1, 7):
    if number % 2 == 0:
        continue

    print(number)

# Example 3: Pass statement
print("Example 3: Pass statement")

for number in range(1, 5):
    if number == 2:
        pass

    print(number)

# Example 4: Break statement in a while loop
print("Example 4: Break statement")
number = 5

while number > 0:
    if number == 2:
        break

    print(number)
    number -= 1

# ------------------------------------------------
# Independent Challenge: Pirate Cargo Inspection
# ------------------------------------------------

# Requirements
# Display the inspection preparation message.
# Use a for loop and range() to represent crates 1–10.
# Use continue to skip crate 3.
# Use pass when inspecting crate 5.
# Ensure crate 5 is still inspected.
# Use break to stop at crate 8.
# Display inspected crate numbers using an f-string.
# Display the completion message outside the loop.

# Display the inspection preparation message.
print("Beginning cargo inspection aboard the Wayward Tide...")

# Use a for loop and range() to represent crates 1–10.
for crate in range(1, 11):
    # Check if the crate number is 3. If so, use continue to skip it.
    if crate == 3:
        continue

    # Use pass as a placeholder for a future inspection procedure.
    if crate == 5:
        pass

    # Check if the crate number is 8. If so, use break to stop the loop.
    if crate == 8:
        break

    # For all other crate numbers, display the inspected crate number using an f-string.
    print(f"Inspecting crate {crate}")

# Display the completion message.
print("Cargo inspection complete!")