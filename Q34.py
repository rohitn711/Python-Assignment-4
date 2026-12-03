# Question 34: Write a function that accepts a string and returns the number of uppercase and lowercase characters.


def count_case_characters(text):
    upper_count = 0
    lower_count = 0
    for char in text:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
    return upper_count, lower_count


user_text = input("Enter a string: ")
upper, lower = count_case_characters(user_text)
print(f"Uppercase characters: {upper}")
print(f"Lowercase characters: {lower}")
