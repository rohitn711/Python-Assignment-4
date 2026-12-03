# Question 8: Write a program to calculate the GCD and LCM of two numbers using mathematical functions.

import math

first_num = int(input("Enter the first integer: "))
second_num = int(input("Enter the second integer: "))

gcd_value = math.gcd(first_num, second_num)
lcm_value = math.lcm(first_num, second_num)

print(f"GCD of {first_num} and {second_num} is {gcd_value}")
print(f"LCM of {first_num} and {second_num} is {lcm_value}")
