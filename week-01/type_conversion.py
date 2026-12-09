# Program: Type Conversion
# Purpose: Convert values between Python data types
# Concepts: int(), float(), str(), bool(), type()

x = "25"
y = "4.50"
z = 100

print(int(x))
print(float(y))
print(str(z))
print(bool(z))

print(type(int(x)))
print(type(float(y)))
print(type(str(z)))
print(type(bool(z)))

cookie_price = "4.50"
quantity = "8"
budget = "50"

total_cost = float(cookie_price) * int(quantity)
print("Total Cost:", total_cost)
print("Remaining Budget:", float(budget) - total_cost)
print("How many cookie boxes can I buy with my budget?", int(float(budget) // float(cookie_price)))