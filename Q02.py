# Question 2: Write a program to find the maximum and minimum values from a given collection using built-in functions.

raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    print("No numbers were entered.")
else:
    numbers = [float(item) for item in raw_input.split()]
    print("Numbers:", numbers)
    print("Maximum value:", max(numbers))
    print("Minimum value:", min(numbers))
