# Question 29: Write a function to demonstrate positional arguments.


def display_student_info(name, age, course):
    print(f"Name: {name}, Age: {age}, Course: {course}")


# Arguments are matched to parameters strictly by their position
display_student_info("Aarav", 20, "Computer Science")
display_student_info("Priya", 21, "Data Science")
