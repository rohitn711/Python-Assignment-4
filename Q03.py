# Question 3: Write a program to calculate the sum of elements in a list using sum().

raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    numbers = []
    print("The list is empty. Sum = 0")
else:
    numbers = [float(item) for item in raw_input.split()]
    total = sum(numbers)
    print("List:", numbers)
    print("Sum of elements:", total)
