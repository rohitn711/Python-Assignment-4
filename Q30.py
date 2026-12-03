# Question 30: Write a function to demonstrate keyword arguments.


def book_ticket(passenger_name, destination, seat_class):
    print(f"Passenger: {passenger_name} | Destination: {destination} | Class: {seat_class}")


# Arguments can be passed in any order using parameter names
book_ticket(passenger_name="Rohan", destination="Delhi", seat_class="Economy")
book_ticket(seat_class="Business", passenger_name="Meera", destination="Mumbai")
