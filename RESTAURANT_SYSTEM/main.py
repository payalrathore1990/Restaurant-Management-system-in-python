import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from authentication.authentication import signin, signup
from billing.billing import generate_bill
from booking.booking import book_table
from inventory.inventory import show_stock, update_stock
from menu.menu import add_menu, show_menu
from order.order import take_order

while True:
    print("\n=== RESTAURANT MANAGEMENT SYSTEM ===")
    print("1. Signup")
    print("2. Signin")
    print("3. Exit")
    ch = input("Choice: ")

    if ch == "1":
        signup()
    elif ch == "2":
        if signin():
            while True:
                print("\n=== MENU OPTIONS ===")
                print("1. Show Menu")
                print("2. Add Menu")
                print("3. Book Table")
                print("4. Take Order")
                print("5. Generate Bill")
                print("6. Show Stock")
                print("7. Update Stock")
                print("8. Logout")

                ch = input(" choose Option: ")

                if ch == "1":
                    show_menu()
                elif ch == "2":
                    add_menu()
                elif ch == "3":
                    book_table()
                elif ch == "4":
                    take_order()
                elif ch == "5":
                    generate_bill()
                elif ch == "6":
                    show_stock()
                elif ch == "7":
                    update_stock()
                elif ch == "8":
                    break
                else:
                    print(" incorrect option!")
    elif ch == "3":
        print("completed")
        break
    else:
        print("wrong choice!")