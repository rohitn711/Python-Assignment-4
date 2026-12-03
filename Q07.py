# Question 7: Write a program to calculate the factorial of a number using the math module.

import math

number = int(input("Enter a non-negative integer: "))

if number < 0:
    print("Error: Factorial is not defined for negative numbers.")
else:
    result = math.factorial(number)
    print(f"Factorial of {number} is {result}")
