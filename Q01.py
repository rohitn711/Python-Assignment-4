# Question 1: Write a program to demonstrate the use of abs(), round() and pow() functions.

num = float(input("Enter a number (can be negative or decimal): "))
decimals = int(input("Enter number of decimal places to round to: "))
base = float(input("Enter the base number for power: "))
exponent = float(input("Enter the exponent: "))

print(f"abs({num}) = {abs(num)}")
print(f"round({num}, {decimals}) = {round(num, decimals)}")
print(f"pow({base}, {exponent}) = {pow(base, exponent)}")
