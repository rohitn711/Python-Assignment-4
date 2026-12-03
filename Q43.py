# Question 43: Write a program to import the math module and calculate the square root and factorial of a number.

import math

num = int(input("Enter a non-negative integer: "))

if num < 0:
    print("Error: Square root and factorial are not defined for negative numbers.")
else:
    print(f"Square root of {num} = {math.sqrt(num):.4f}")
    print(f"Factorial of {num}   = {math.factorial(num)}")
