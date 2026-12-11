# Program: Conditional Statements
# Purpose: Practice decision-making in Python
# Concepts: if, elif, else, comparison operators

score = 93

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")

# Independent Challenge: Girl Scouts Sales Performance
# Purpose: Classify cookie sales performance
# Concepts: input(), int(), f-strings, if, elif, else

boxes_sold = int(input("Enter the number of boxes sold: "))

# Sales performance criteria
# 100 or more: Outstanding
# 75–99: Excellent
# 50–74: Goal achieved
# 25–49: Needs improvement
# Below 25: Below expectations

if boxes_sold >= 100:
    print(f"Performance: Outstanding! You sold {boxes_sold} boxes.")
elif boxes_sold >= 75:
    print(f"Performance: Excellent! You sold {boxes_sold} boxes.")
elif boxes_sold >= 50:
    print(f"Performance: Goal achieved! You sold {boxes_sold} boxes.")
elif boxes_sold >= 25:
    print(f"Performance: Needs improvement! You sold {boxes_sold} boxes.")
else:
    print(f"Performance: Below expectations! You sold {boxes_sold} boxes.")