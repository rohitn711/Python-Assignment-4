# Question 38: Write a program to demonstrate the difference between local and global variables having the same name.

message = "I am the GLOBAL variable."


def show_message():
    message = "I am the LOCAL variable."
    print("Inside function :", message)


show_message()
print("Outside function:", message)
