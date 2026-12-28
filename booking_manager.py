
import json

from booking import Booking
from customer import Customer


class BookingManager:

    def __init__(self):
        self.bookings = []
        self.booking_counter = 1

        self.load_bookings()

    # Save bookings into JSON file
    def save_bookings(self):

        data = []

        for booking in self.bookings:

            record = {
                "booking_id": booking.booking_id,
                "name": booking.customer.name,
                "email": booking.customer.email,
                "date": booking.date,
                "time": booking.time
            }

            data.append(record)

        with open("bookings.json", "w") as file:
            json.dump(data, file, indent=4)

    # Load bookings from JSON file
    def load_bookings(self):

        try:
            with open("bookings.json", "r") as file:
                data = json.load(file)

            for record in data:

                customer = Customer(
                    record["name"],
                    record["email"]
                )

                booking = Booking(
                    record["booking_id"],
                    customer,
                    record["date"],
                    record["time"]
                )

                self.bookings.append(booking)

            if self.bookings:
                self.booking_counter = max(
                    booking.booking_id for booking in self.bookings
                ) + 1

        except FileNotFoundError:
            self.save_bookings()

    # Add booking
    def add_booking(self, customer, date, time):

        for booking in self.bookings:

            if booking.date == date and booking.time == time:
                print("\nSorry! This time slot is already booked.")
                return

        new_booking = Booking(
            self.booking_counter,
            customer,
            date,
            time
        )

        self.bookings.append(new_booking)

        self.save_bookings()

        print("\nBooking successful!")
        print("Your Booking ID is:", self.booking_counter)

        self.booking_counter += 1

    # View bookings
    def view_bookings(self):

        if len(self.bookings) == 0:
            print("\nNo bookings available.")
            return

        print("\n----- ALL BOOKINGS -----")

        for booking in self.bookings:
            booking.display_booking()

    # Cancel booking
    def cancel_booking(self, booking_id):

        for booking in self.bookings:

            if booking.booking_id == booking_id:

                self.bookings.remove(booking)

                self.save_bookings()

                print("\nBooking cancelled successfully!")
                return

        print("\nBooking ID not found.")
