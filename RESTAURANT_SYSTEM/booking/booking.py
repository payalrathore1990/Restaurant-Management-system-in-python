from datetime import datetime
import json
import os


def book_table():
    if not os.path.exists("data"):
        os.mkdir("data")

    if os.path.exists("data/bookings.json"):
        f = open("data/bookings.json", "r")
        bookings = json.load(f)
        f.close()
    else:
        bookings = []

    table = input("enter Table number(1 se 5): ").strip()
    name = input("Customer name: ").strip()
    email = input("enter email:").strip()

    if not table.isdigit() or int(table) < 1 or int(table) > 5:
        print("---Enter Table number 1 to 5---")
        return

    if name == "":
        print("please enter customer name")
        return

    for booking in bookings:
        if booking["table"] == int(table):
            print("already booked")
            return

    # Current Date aur Time nikalna
    now = datetime.now()
    booking_time = now.strftime("%d-%m-%Y %I:%M %p")

    bookings.append(
        {"table": int(table), "customer": name,"email": email, "date_time": booking_time}
    )

    f = open("data/bookings.json", "w")
    json.dump(bookings, f, indent=4)
    f.close()

    print("\n--- TABLE BOOKING CONFIRMED ---")
    print("Table No :", table)
    print("Customer :", name)
    print("email:",email)
    print("Date/Time:", booking_time)