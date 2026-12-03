# Question 41: Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.

import square_module

num = float(input("Enter a number: "))
result = square_module.square(num)
print(f"The square of {num} is {result}")
