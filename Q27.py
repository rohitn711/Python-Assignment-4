# Question 27: Write a function that accepts three numbers and returns the greatest number.


def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

result = greatest_of_three(num1, num2, num3)
print(f"Greatest number is {result}")
