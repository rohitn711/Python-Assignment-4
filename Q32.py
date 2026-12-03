# Question 32: Write a function to demonstrate variable-length arguments using *args.


def sum_all(*args):
    total = 0
    for value in args:
        total += value
    return total


print("Sum of 2 numbers (10, 20):", sum_all(10, 20))
print("Sum of 4 numbers (5, 10, 15, 20):", sum_all(5, 10, 15, 20))
print("Sum of 0 numbers:", sum_all())
