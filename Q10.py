# Question 10: Write a program to demonstrate the use of ceil(), floor() and sqrt() functions.

import math

number = float(input("Enter a number: "))

print(f"ceil({number})  = {math.ceil(number)}")
print(f"floor({number}) = {math.floor(number)}")

if number < 0:
    print("sqrt() is not defined for negative real numbers.")
else:
    print(f"sqrt({number})  = {math.sqrt(number):.4f}")
