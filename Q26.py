# Question 26: Write a function that accepts two arguments and returns their product.


def multiply_numbers(first_num, second_num):
    return first_num * second_num


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

product = multiply_numbers(num1, num2)
print(f"Product of {num1} and {num2} is {product}")
