# Question 12: Write a function to add two numbers and display their sum.


def add_and_display(first_num, second_num):
    total = first_num + second_num
    print(f"The sum of {first_num} and {second_num} is {total}")


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
add_and_display(num1, num2)
