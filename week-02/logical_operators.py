# Program: Logical Operators
# Purpose: Practice logical operators and evaluate purchase eligibility
#          based on price, budget, and membership status.
# Concepts: Variables, Boolean values, f-strings, comparison operators,
#           logical operators (and, or, not), conditional statements,
#           and test cases.

# ----------------------------------------
# Guided Practice
# ----------------------------------------

# Initialize variables
price = 25
budget = 50
is_member = False

# Display initial values
print("Initial Values:")
print(f"Price: {price}")
print(f"Budget: {budget}")
print(f"Is member: {is_member}")

# ----------------------------------------
# AND Operator
# ----------------------------------------

# Both conditions must be True.
print("\nExample 1: AND Operator")

print(price < budget and price > 10)
# True and True
# Expected output: True

print(price < budget and price > 30)
# True and False
# Expected output: False

# ----------------------------------------
# OR Operator
# ----------------------------------------

# At least one condition must be True.
print("\nExample 2: OR Operator")

print(price < budget or is_member)
# True or False
# Expected output: True

print(price > budget or is_member)
# False or False
# Expected output: False


# ----------------------------------------
# NOT Operator
# ----------------------------------------

# Reverse the Boolean value.
print("\nExample 3: NOT Operator")

print(not is_member)
# not False
# Expected output: True

print(not (price < budget))
# not True
# Expected output: False

# ----------------------------------------
# Purchase Eligibility Practice
# ----------------------------------------

# Requirements:
# Initialize price, budget, and membership variables.
# Demonstrate the AND operator.
# Demonstrate the OR operator.
# Demonstrate the NOT operator.
# Use conditional statements to evaluate purchases.
# Evaluate membership eligibility.
# Include four purchase eligibility test cases.
# Include a boundary test where price equals budget.

print("\nPurchase Eligibility Tests")

# ----------------------------------------
# Test 1: Affordable Purchase — Non-Member
# ----------------------------------------

print("\nTest 1: Affordable Purchase — Non-Member")

price = 25
budget = 50
is_member = False

if price <= budget and is_member:
    print("Purchase approved with member discount")
elif price <= budget:
    print("Purchase approved")
else:
    print("Insufficient budget")

# Condition trace:
# 25 <= 50 and False
# True and False = False
# 25 <= 50 = True

# ----------------------------------------
# Test 2: Affordable Purchase — Member
# ----------------------------------------

print("\nTest 2: Affordable Purchase — Member")

price = 25
budget = 50
is_member = True

if price <= budget and is_member:
    print("Purchase approved with member discount")
elif price <= budget:
    print("Purchase approved")
else:
    print("Insufficient budget")

# Condition trace:
# 25 <= 50 and True
# True and True = True

# ----------------------------------------
# Test 3: Insufficient Budget
# ----------------------------------------

print("\nTest 3: Insufficient Budget")

price = 75
budget = 50
is_member = False

if price <= budget and is_member:
    print("Purchase approved with member discount")
elif price <= budget:
    print("Purchase approved")
else:
    print("Insufficient budget")

# Condition trace:
# 75 <= 50 and False
# False and False = False
# 75 <= 50 = False

# ----------------------------------------
# Test 4: Boundary Test — Price Equals Budget
# ----------------------------------------

print("\nTest 4: Boundary Test — Price Equals Budget")

price = 50
budget = 50
is_member = True

if price <= budget and is_member:
    print("Purchase approved with member discount")
elif price <= budget:
    print("Purchase approved")
else:
    print("Insufficient budget")

# Condition trace:
# 50 <= 50 and True
# True and True = True
