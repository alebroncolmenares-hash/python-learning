# Program: Basic Lists
# Purpose: Store and display pirate crew roles using a list.
# Concepts: Variables, strings, lists, positive indexing,
#           negative indexing, len(), for loops, iteration,
#           and f-strings.

# ----------------------------------------
# Independent Challenge: Pirate Crew
# ----------------------------------------

# Requirements:
# Write a rough plan in comments.
# Create a list containing all four crew roles.
# Display the ship name.
# Display the first role using positive indexing.
# Display the last role using negative indexing.
# Display the total number of roles using len().
# Iterate through the list using a for loop.
# Print a completion message.

# ----------------------------------------
# Initialize Variables
# ----------------------------------------

ship_name = "Wayward Tide"
crew_roles = ["Captain", "Swordsman", "Navigator", "Doctor"]

# ----------------------------------------
# Display Ship Information
# ----------------------------------------

print(f"Ship: {ship_name}")

# ----------------------------------------
# Positive Indexing
# ----------------------------------------

# Access the first crew role.
print(f"First role: {crew_roles[0]}")

# Index trace:
# crew_roles[0] = Captain

# ----------------------------------------
# Negative Indexing
# ----------------------------------------

# Access the last crew role.
print(f"Last role: {crew_roles[-1]}")

# Index trace:
# crew_roles[-1] = Doctor

# ----------------------------------------
# List Length
# ----------------------------------------

# Count the number of crew roles.
print(f"Total crew roles: {len(crew_roles)}")

# Expected output: Total crew roles: 4

# ----------------------------------------
# List Iteration
# ----------------------------------------

# Display each crew role using a for loop.
print("\nCrew Roles:")

for role in crew_roles:
    print(role)

# Iteration trace:
# Iteration 1: Captain
# Iteration 2: Swordsman
# Iteration 3: Navigator
# Iteration 4: Doctor

# ----------------------------------------
# Program Completion
# ----------------------------------------

print("\nCrew list complete!")