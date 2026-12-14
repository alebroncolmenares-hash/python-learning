# Program: Password Strength Checker
# Purpose: Evaluate and classify a password's strength based on
#          its character length.
# Concepts: Variables, strings, user input, len(), f-strings,
#           comparison operators, and conditional statements (if, elif, else).

# Prompt the user to enter a password
password = input("Enter a password: ")

# Calculate the password length
password_length = len(password)

# Classify the password strength
if password_length >= 12:
    print("Strong password")
elif password_length >= 8:
    print("Moderate password")
else:
    print("Weak password")

# Display the password length
print(f"Password length: {password_length}")

