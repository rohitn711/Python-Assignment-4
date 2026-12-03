# Question 28: Write a function to calculate simple interest using arguments and a return statement.


def calculate_simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


p = float(input("Enter principal amount: "))
r = float(input("Enter annual interest rate (%): "))
t = float(input("Enter time (in years): "))

if p < 0 or r < 0 or t < 0:
    print("Error: Principal, rate, and time must be non-negative.")
else:
    interest = calculate_simple_interest(p, r, t)
    print(f"Simple Interest = {interest:.2f}")
