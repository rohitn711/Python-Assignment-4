# Question 49: Write a program to create a user-defined module for student marks calculation and use it in another Python program.

import student_marks

student_name = input("Enter student name: ").strip()
raw_marks = input("Enter marks in subjects separated by spaces: ").strip()

if not raw_marks:
    print("No marks entered.")
else:
    marks_list = [float(mark) for mark in raw_marks.split()]
    total = student_marks.calculate_total(marks_list)
    average = student_marks.calculate_average(marks_list)
    grade = student_marks.calculate_grade(average)

    print(f"\n--- Result for {student_name or 'Student'} ---")
    print(f"Marks   : {marks_list}")
    print(f"Total   : {total:.2f}")
    print(f"Average : {average:.2f}")
    print(f"Grade   : {grade}")
