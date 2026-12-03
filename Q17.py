# Question 17: Write a function to calculate the factorial of a number.


def calculate_factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


num = int(input("Enter a non-negative integer: "))
factorial_val = calculate_factorial(num)

if factorial_val is None:
    print("Error: Factorial is not defined for negative numbers.")
else:
    print(f"Factorial of {num} is {factorial_val}")
