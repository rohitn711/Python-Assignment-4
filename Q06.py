# Question 6: Write a program to calculate the square root of a number using the math module.

import math

number = float(input("Enter a non-negative number: "))

if number < 0:
    print("Error: Cannot calculate the real square root of a negative number.")
else:
    result = math.sqrt(number)
    print(f"Square root of {number} is {result:.4f}")
