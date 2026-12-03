# Question 22: Write a function to find the largest element in a list.


def find_largest(numbers):
    if not numbers:
        return None
    largest = numbers[0]
    for num in numbers[1:]:
        if num > largest:
            largest = num
    return largest


raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    print("The list is empty.")
else:
    num_list = [float(item) for item in raw_input.split()]
    print("Largest element:", find_largest(num_list))
