# Program: Personal profile
# Week 1: Python fundamentals
# Purpose: Collect several pieces of information and print a profile summary
# Concepts: input(), strings, concatenation (+)
# Note: input() always returns a string, so age stays text here

name = input("Enter your name: ")
age = input("Enter your age: ")
college = input("Enter your college: ")
major = input("Enter your major: ")
favorite_film = input("Enter your favorite film: ")

print("Hello, " + name)
print("You are " + age + " years old.")
print("You are attending " + college)
print("You are studying " + major)
print("Your favorite film is " + favorite_film)