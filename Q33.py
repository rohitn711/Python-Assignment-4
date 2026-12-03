# Question 33: Write a function that accepts a list as an argument and returns its largest element.


def get_largest_element(items):
    if not items:
        return None
    largest = items[0]
    for element in items[1:]:
        if element > largest:
            largest = element
    return largest


raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    print("The list is empty.")
else:
    numbers = [float(item) for item in raw_input.split()]
    largest_val = get_largest_element(numbers)
    print(f"List: {numbers}")
    print(f"Largest element returned: {largest_val}")
