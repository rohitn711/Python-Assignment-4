# Question 9: Write a program to calculate the value of sine, cosine and tangent for a given angle.

import math

angle_degrees = float(input("Enter an angle in degrees: "))
angle_radians = math.radians(angle_degrees)

sine_val = math.sin(angle_radians)
cosine_val = math.cos(angle_radians)

print(f"Angle in radians: {angle_radians:.6f}")
print(f"sin({angle_degrees}°) = {sine_val:.6f}")
print(f"cos({angle_degrees}°) = {cosine_val:.6f}")

if abs(cosine_val) < 1e-12:
    print(f"tan({angle_degrees}°) is undefined (cosine is 0).")
else:
    tangent_val = math.tan(angle_radians)
    print(f"tan({angle_degrees}°) = {tangent_val:.6f}")
