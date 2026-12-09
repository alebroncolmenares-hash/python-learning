# Program: Girl Scouts Cookie Sales Calculator
# Purpose: Calculate cookie sales and display a receipt
# Concepts: Variables, input, type conversion,
# arithmetic operators, and f-strings

cookie_name = input("Enter the name of the cookie: ")
cookie_price = float(input("Enter the price of the cookie: "))
quantity = int(input("Enter the quantity of cookies sold: "))
total_cost = cookie_price * quantity

print(f"Cookie: {cookie_name}")
print(f"Price per box: ${cookie_price:.2f}")
print(f"Quantity: {quantity}")
print(f"Total cost: ${total_cost:.2f}")
