# Program: Type Conversion
# Purpose: Convert values between Python data types
# Concepts: int(), float(), str(), bool(), type()

# Experiment: Boolean Conversion
# Only empty or zero values convert to False
print("Boolean Conversion Experiment")

print(bool("False"))
print(bool(""))
print(bool(0))
print(bool(1))
print(bool(False))

# Basic Type Conversion
x = "25"
y = "4.50"
z = 100

print(int(x))
print(float(y))
print(str(z))
print(bool(z))

# Verify Data Types
print(type(int(x)))
print(type(float(y)))
print(type(str(z)))
print(type(bool(z)))

# Practical Exercise: Girl Scouts Cookie Sales
cookie_price = "4.50"
quantity = "8"
budget = "50"

total_cost = float(cookie_price) * int(quantity)

print("Total Cost:", total_cost)
print("Remaining Budget:", float(budget) - total_cost)
print("How many cookie boxes can I buy with my budget?", int(float(budget) // float(cookie_price)))