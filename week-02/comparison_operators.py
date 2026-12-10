# Program: Comparison Operators
# Purpose: Practice comparing numerical values
# Concepts: ==, !=, >, <, >=, <=

x = 6
y = 15

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

# Independent Challenge: Cookie Sales Goal
boxes_sold = 83
sales_goal = 64

# Expected output
print(f"Boxes sold: {boxes_sold}")
print(f"Sales goal: {sales_goal}")

# Goal reached: False
# Goal exceeded: False
# Below goal: True
# Exactly met goal: False

# Requirements
# - Use f-strings.
# - Use comparison operators.
# - Do not use if, elif or else.
# - Include documentation comments.
# - Test all three scenarios.

print(f"Goal reached: {boxes_sold >= sales_goal}")
print(f"Goal exceeded: {boxes_sold > sales_goal}")
print(f"Below goal: {boxes_sold < sales_goal}")
print(f"Exactly met goal: {boxes_sold == sales_goal}")