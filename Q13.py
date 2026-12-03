# Question 13: Write a function to calculate the area of a circle.

import math


def area_of_circle(radius):
    return math.pi * radius * radius


radius_input = float(input("Enter the radius of the circle: "))

if radius_input < 0:
    print("Error: Radius cannot be negative.")
else:
    area = area_of_circle(radius_input)
    print(f"Area of the circle with radius {radius_input} is {area:.2f}")
