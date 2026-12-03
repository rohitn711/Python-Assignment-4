# Question 35: Write a function that returns both the sum and product of two numbers.


def sum_and_product(first_num, second_num):
    total = first_num + second_num
    product = first_num * second_num
    return total, product


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

total_val, product_val = sum_and_product(num1, num2)
print(f"Sum     = {total_val}")
print(f"Product = {product_val}")
