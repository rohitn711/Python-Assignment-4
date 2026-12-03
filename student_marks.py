# User-defined module for Question 49: student marks calculation.


def calculate_total(marks):
    return sum(marks)


def calculate_average(marks):
    if not marks:
        return 0.0
    return sum(marks) / len(marks)


def calculate_grade(average):
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"
