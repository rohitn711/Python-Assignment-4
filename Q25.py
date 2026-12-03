# Question 25: Write a function to find the length of a string without using the len() function.


def find_string_length(text):
    count = 0
    for _ in text:
        count += 1
    return count


user_text = input("Enter a string: ")
print(f"Length of '{user_text}' is {find_string_length(user_text)}")
