# Question 23: Write a function to calculate the average of a list of numbers.


def calculate_average(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


raw_input = input("Enter numbers separated by spaces: ").strip()

if not raw_input:
    print("Cannot calculate average of an empty list.")
else:
    num_list = [float(item) for item in raw_input.split()]
    avg = calculate_average(num_list)
    print(f"Average: {avg:.2f}")
