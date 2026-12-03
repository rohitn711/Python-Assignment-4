# Question 44: Write a program to demonstrate importing a specific function from a module.

from math import sqrt, pow

num = float(input("Enter a non-negative number for square root: "))
base = float(input("Enter base for power: "))
exp = float(input("Enter exponent: "))

if num < 0:
    print("Square root is not defined for negative numbers.")
else:
    print(f"sqrt({num}) = {sqrt(num):.4f}")

print(f"pow({base}, {exp}) = {pow(base, exp)}")
