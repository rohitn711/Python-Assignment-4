# Question 40: Write a program to demonstrate how local variables behave when two different functions use variables with the same name.


def first_function():
    value = 100
    print("Inside first_function(), value =", value)


def second_function():
    value = 250
    print("Inside second_function(), value =", value)


first_function()
second_function()
# Calling first_function() again confirms its local 'value' is independent
first_function()
