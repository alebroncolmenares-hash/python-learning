# Program: Wayward Tide Cargo Inspector
# Purpose: Collect five valid cargo shipments between 1 and 100, classify each
#          shipment by size, and display the final shipment count, total cargo,
#          and average cargo quantity.
# Concepts: while loops, input(), .strip(), .isascii(), .isdigit(), int(),
#           if/elif/else, comparison operators, logical operators (or, not),
#           continue, counters, accumulators, and f-strings.

# Requirements:
# - Include documentation: purpose, concepts, requirements, and rough plan.
# - Display a pirate-themed welcome message.
# - Initialize a valid shipment counter and cargo total before the loop.
# - Use a while loop to collect exactly five valid shipments.
# - Clean user input using .strip().
# - Reject non-numeric input before integer conversion.
# - Convert valid numeric text into an integer.
# - Accept cargo quantities between 1 and 100 inclusive.
# - Use continue to skip invalid entries without updating the counter or total.
# - Increment the shipment counter for every valid shipment.
# - Accumulate the total cargo quantity.
# - Classify each valid shipment using if/elif/else.
# - Calculate the average cargo quantity outside the loop.
# - Display the final shipment count, total cargo, and average using f-strings.
# - Display a completion message outside the loop.

# Rough Plan:
# 1. Print a pirate-themed welcome message and initialize total_cargo and
#    attempts to 0 before starting the loop.
# 2. Run a while loop until 5 valid shipments have been recorded.
# 3. Read user input, strip surrounding spaces, and reject non-numeric text
#    using isascii() and isdigit() with continue.
# 4. Convert valid text to int() and reject numbers outside 1-100 with continue.
# 5. Classify each valid shipment (Exceptional, Large, Standard, or Small)
#    using if/elif/else, then add to total_cargo and increment attempts.
# 6. Outside the loop, calculate the average cargo, print the final cargo
#    report formatted to two decimal places, and display a completion message.

print("Welcome to the Wayward Tide Cargo Inspector!")

total_cargo = 0
attempts = 0

while attempts < 5:
    value = input("\nEnter cargo quantity: ").strip()

    if not (value.isascii() and value.isdigit()):
        print("Invalid input. Enter a whole number.")
        continue

    quantity = int(value)

    if quantity < 1 or quantity > 100:
        print("Enter a quantity between 1 and 100.")
        continue

    if quantity >= 80:
        print("Exceptional shipment")
    elif quantity >= 50:
        print("Large shipment")
    elif quantity >= 25:
        print("Standard shipment")
    else:
        print("Small shipment")

    total_cargo += quantity
    attempts += 1

average_cargo = total_cargo / attempts

print("\n--- Final Cargo Report ---")
print(f"Shipments inspected: {attempts}")
print(f"Total cargo: {total_cargo}")
print(f"Average cargo: {average_cargo:.2f}")
print("\nCargo inspection complete!")
