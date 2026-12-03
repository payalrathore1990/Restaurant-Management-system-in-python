from billing.billing import generate_bill
from booking.booking import book_table
from menu.menu import show_menu
from order.order import take_order


def staff_panel():
    while True:
        print("\n=== STAFF PANEL ===")
        print("1. Show Menu")
        print("2. Book Table")
        print("3. Take Customer Order")
        print("4. Generate Bill")
        print("5. Logout")

        opt = input("Option chunein (1-5): ").strip()

        if opt == "1":
            show_menu()
        elif opt == "2":
            book_table()
        elif opt == "3":
            take_order()
        elif opt == "4":
            generate_bill()
        elif opt == "5":
            print("Staff Logout!")
            break
        else:
            print("choose coreect option (1-5).")