class Booking:

    def __init__(self, booking_id, customer, date, time):
        self.booking_id = booking_id
        self.customer = customer
        self.date = date
        self.time = time

    def display_booking(self):
        print("\nBooking ID:", self.booking_id)
        print("Customer:", self.customer.name)
        print("Email:", self.customer.email)
        print("Date:", self.date)
        print("Time:", self.time)