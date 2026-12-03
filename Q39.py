# Question 39: Write a program to modify a global variable inside a function using the global keyword.

counter = 0


def increment_counter():
    global counter
    counter += 1
    print(f"Inside function -> counter = {counter}")


print(f"Before calling function -> counter = {counter}")
increment_counter()
increment_counter()
print(f"After calling function  -> counter = {counter}")
