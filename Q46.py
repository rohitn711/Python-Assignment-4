# Question 46: Write a program to demonstrate importing a module using an alias.

import math as m

radius = float(input("Enter radius of circle: "))

if radius < 0:
    print("Error: Radius cannot be negative.")
else:
    area = m.pi * m.pow(radius, 2)
    print(f"Area of circle = {area:.2f}")
