# Question 14: Write a function to find the square and cube of a given number.


def find_square_and_cube(number):
    square = number ** 2
    cube = number ** 3
    return square, cube


num = float(input("Enter a number: "))
sq, cb = find_square_and_cube(num)
print(f"Square of {num} = {sq}")
print(f"Cube of {num}   = {cb}")
