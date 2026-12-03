# Question 37: Write a program to demonstrate the use of global variables inside a function.

institution_name = "National Tech Institute"


def show_welcome():
    # Reading a global variable inside a function without modifying it
    print(f"Welcome to {institution_name}!")


show_welcome()
print(f"Outside function -> Institution: {institution_name}")
