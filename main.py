from customer import Customer
from booking_manager import BookingManager


manager = BookingManager()


while True:

    print("\n========== EASYBOOK ==========")
    print("1. Add Booking")
    print("2. View Bookings")
    print("3. Cancel Booking")
    print("4. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        name = input("Enter customer name: ")
        email = input("Enter customer email: ")
        date = input("Enter booking date (DD-MM-YYYY): ")
        time = input("Enter booking time (e.g. 10:00 AM): ")

        customer = Customer(name, email)

        manager.add_booking(customer, date, time)

    elif choice == "2":

        manager.view_bookings()

    elif choice == "3":

        try:
            booking_id = int(input("Enter booking ID to cancel: "))
            manager.cancel_booking(booking_id)

        except ValueError:
            print("\nPlease enter a valid booking ID.")

    elif choice == "4":

        print("\nThank you for using EasyBook!")
        break

    else:

        print("\nInvalid choice! Please try again.")