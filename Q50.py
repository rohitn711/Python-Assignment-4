# Question 50: Write a program to create a simple user-defined package containing two modules and import functions from both modules.

from mypackage.number_utils import cube, is_even, square
from mypackage.text_utils import count_words, reverse_text, to_uppercase

num = int(input("Enter an integer: "))
sentence = input("Enter a sentence: ")

print("\n--- Number Utilities ---")
print(f"{num} is even? : {is_even(num)}")
print(f"Square of {num} : {square(num)}")
print(f"Cube of {num}   : {cube(num)}")

print("\n--- Text Utilities ---")
print(f"Word count : {count_words(sentence)}")
print(f"Uppercase  : {to_uppercase(sentence)}")
print(f"Reversed   : {reverse_text(sentence)}")
