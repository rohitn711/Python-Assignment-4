# Question 24: Write a function to count vowels in a given string.


def count_vowels(text):
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count


user_text = input("Enter a string: ")
print(f"Number of vowels in '{user_text}': {count_vowels(user_text)}")
