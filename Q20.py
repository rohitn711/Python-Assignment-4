# Question 20: Write a function to reverse a given string.


def reverse_string(text):
    reversed_text = ""
    for char in text:
        reversed_text = char + reversed_text
    return reversed_text


user_text = input("Enter a string: ")

if not user_text:
    print("Empty string entered. Reversed string: ''")
else:
    print("Reversed string:", reverse_string(user_text))
