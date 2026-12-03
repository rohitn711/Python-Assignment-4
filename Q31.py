# Question 31: Write a function to demonstrate default arguments.


def greet_user(name, greeting="Hello"):
    print(f"{greeting}, {name}!")


# Uses the default value for greeting
greet_user("Ananya")

# Overrides the default value with a custom greeting
greet_user("Kabir", "Good morning")
