# Question 48: Write a program to use the math module to calculate the value of a mathematical expression.

import math

# Expression: result = sqrt(a^2 + b^2) + cos(radians(angle))
a = float(input("Enter value of a: "))
b = float(input("Enter value of b: "))
angle = float(input("Enter angle in degrees: "))

hypotenuse = math.sqrt(math.pow(a, 2) + math.pow(b, 2))
result = hypotenuse + math.cos(math.radians(angle))

print(f"Value of sqrt({a}^2 + {b}^2) + cos({angle}°) = {result:.4f}")
