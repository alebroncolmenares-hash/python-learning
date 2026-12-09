# Program: F-strings
# Purpose: Format strings and numerical values
# Concepts: F-strings and decimal formatting

cookie_name = "Thin Mints"
cookie_price = 4.50
quantity = 8
total_cost = cookie_price * quantity

print(f"Cookie: {cookie_name}")
print(f"Price per box: ${cookie_price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total cost: ${total_cost:.2f}")

cookie_price = 4.50
quantity = 8
budget = 50
total_cost = cookie_price * quantity

print(f"Cookie price with two decimal places: ${cookie_price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total cost: ${total_cost:.2f}")
print(f"Remaining Budget: ${budget - total_cost:.2f}")
print(f"How many cookie boxes can I buy with my budget? {budget // cookie_price:.0f}")
print(f"How much money will I have left after buying cookie boxes? ${budget % cookie_price:.2f}")
