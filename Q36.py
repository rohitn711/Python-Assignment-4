# Question 36: Write a program to demonstrate the use of local variables inside a function.


def calculate_discount():
    price = 500
    discount_rate = 0.10
    final_price = price - (price * discount_rate)
    print(f"Inside function -> Price: {price}, Final price: {final_price}")


calculate_discount()
# 'price' and 'final_price' only exist inside calculate_discount()
