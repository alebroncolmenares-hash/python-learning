# Program: Temperature Conversion
# Purpose: Convert Fahrenheit to Celsius
# Concepts: Variables, input(), float(), arithmetic operators, f-strings

# Fixed value
fahrenheit = 45
celsius = (fahrenheit - 32) * 5 / 9
print(f"Temperature in Celsius: {celsius:.1f}°C")

# User input
fahrenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = (fahrenheit - 32) * 5 / 9
print(f"Temperature in Celsius: {celsius:.1f}°C")

# Reverse conversion: Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"Temperature in Fahrenheit: {fahrenheit:.1f}°F")