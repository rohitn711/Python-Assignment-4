# Question 15: Write a function to check whether a number is even or odd.


def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"


num = int(input("Enter an integer: "))
result = check_even_odd(num)
print(f"{num} is {result}.")
