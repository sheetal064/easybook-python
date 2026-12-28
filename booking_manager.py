class BookingManager:

    def __init__(self):
        self.bookings = []
        self.booking_counter = 1

    # Add a new booking
    def add_booking(self, customer, date, time):

        # Check whether slot is already booked
        for booking in self.bookings:

            if booking.date == date and booking.time == time:
                print("\nSorry! This time slot is already booked.")
                return

        from booking import Booking

        new_booking = Booking(
            self.booking_counter,
            customer,
            date,
            time
        )

        self.bookings.append(new_booking)

        print("\nBooking successful!")
        print("Your Booking ID is:", self.booking_counter)

        self.booking_counter += 1

    # Display all bookings
    def view_bookings(self):

        if len(self.bookings) == 0:
            print("\nNo bookings available.")
            return

        print("\n----- ALL BOOKINGS -----")

        for booking in self.bookings:
            booking.display_booking()

    # Cancel a booking
    def cancel_booking(self, booking_id):

        for booking in self.bookings:

            if booking.booking_id == booking_id:

                self.bookings.remove(booking)

                print("\nBooking cancelled successfully!")
                return

        print("\nBooking ID not found.")