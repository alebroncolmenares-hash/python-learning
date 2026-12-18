#  Week 2 — Day 3 Recall Quiz
import random

### Question 1 — Modules

# What is the purpose of the `random` module in Python, and how do you import it?
# Python's random module is part of the standard library, so you don't have to install anything extra. Just use 'import random' to give your program access to functions that create pseudorandom numbers.

### Question 2 — Random numbers

# Write a single line of Python code that generates a random number of gold coins between 10 and 100, including both endpoints. Store it in a variable called `gold`.

gold = random.randint(10, 100)
print(f"Gold coins collected: {gold}")

### Question 3 — Random selection

# Given the following list,

#```python
#treasures = ["Gold", "Diamond", "Emerald", "Ruby"]
#```

# Write a line of code that randomly selects one treasure and stores it in a variable called `reward`.

treasures = ["Gold", "Diamond", "Emerald", "Ruby"]
reward = random.choice(treasures)

print(reward)

### Question 4 — Understanding functions

# What is the difference between these two functions?


# - `random.randint()`: This one’s all about generating a random integer.

# - `random.choice()`: The `choice()` function picks a random item from a non-empty list, tuple, or string.

# Here’s how you might use each:

# - `random.randint()`: Use this to decide how many attacks it takes to knock out a treasure lord in a pirate RPG.

# - `random.choice()`:  Use this for picking ingredients from a list of options to make a cake sweet and yummy.


### Question 5 — Independent coding challenge

# Create a mini Magic 8 Ball program that:

# - Imports the required module.
# - Creates a list containing four possible responses.
# - Asks the user a yes-or-no question.
# - Randomly selects a response.
# - Displays the response using an f-string.


# 1. Display a welcome message
print("\nWelcome to the Magic 8 Ball!\n")

# Four possible responses
responses = [
    "Yes, definitely.",
    "Most likely.",
    "Don't count on it.",
    "Not likely.",
]

# 3. Ask the user to enter a question
question = input("Enter your question: ")

selected_response = random.choice(responses)
print(f"Your question: {question}")
print(f"Magic 8 Ball says: {selected_response}")





