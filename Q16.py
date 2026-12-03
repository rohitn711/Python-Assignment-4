# Question 16: Write a function to find the greatest among three numbers.


def find_greatest(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= a and b >= c:
        return b
    return c


num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

greatest = find_greatest(num1, num2, num3)
print(f"The greatest number is: {greatest}")
