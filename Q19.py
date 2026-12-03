# Question 19: Write a function to check whether a string is a palindrome.


def is_palindrome(text):
    cleaned = text.lower()
    return cleaned == cleaned[::-1]


user_text = input("Enter a string: ")

if not user_text:
    print("Empty string entered.")
elif is_palindrome(user_text):
    print(f"'{user_text}' is a palindrome.")
else:
    print(f"'{user_text}' is not a palindrome.")
