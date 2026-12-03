# Question 42: Write a program to create a module containing functions for addition, subtraction, multiplication and division.

import arithmetic_module

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print(f"Addition       : {arithmetic_module.add(num1, num2)}")
print(f"Subtraction    : {arithmetic_module.subtract(num1, num2)}")
print(f"Multiplication : {arithmetic_module.multiply(num1, num2)}")

quotient = arithmetic_module.divide(num1, num2)
if quotient is None:
    print("Division       : Error (cannot divide by zero)")
else:
    print(f"Division       : {quotient:.4f}")
