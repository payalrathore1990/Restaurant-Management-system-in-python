import json
import os
from inventory.inventory import show_stock, update_stock
from menu.menu import add_menu, delete_menu, search_menu, show_menu


def view_sales_report():
    if not os.path.exists("data"):
        print("\nAbhi tak koi bill pay nahi hua hai.")
        return

    f = open("data", "r")
    sales = json.load(f)
    f.close()

    total_earning = 0
    print("\n--- MANAGER SALES REPORT ---")
    for s in sales:
        print(s["date_time"], "|", s["table"], "| Rs.", s["amount"])
        total_earning = total_earning + s["amount"]

    print("----------------------------")
    print("Total Bills Paid :", len(sales))
    print("Total Revenue    : Rs.", round(total_earning, 2))


def best_selling_dish():
    if not os.path.exists("data"):
        print("\nAbhi tak koi sales data nahi hai.")
        return

    f = open("data", "r")
    sales = json.load(f)
    f.close()

    dish_count = {}
    for s in sales:
        for item in s.get("items", []):
            name = item["item"]
            qty = item["qty"]
            if name in dish_count:
                dish_count[name] = dish_count[name] + qty
            else:
                dish_count[name] = qty

    if len(dish_count) == 0:
        print("\nDish-wise record abhi available nahi hai.")
        return

    print("\n--- DISH-WISE SALES ---")
    top_dish = ""
    max_qty = 0
    for dish in dish_count:
        print(dish, ":", dish_count[dish], "plates sold")
        if dish_count[dish] > max_qty:
            max_qty = dish_count[dish]
            top_dish = dish

    print("-----------------------")
    print("Best-Selling Dish:", top_dish, "(", max_qty, "sold )")


def manager_panel():
    while True:
        print("\n=== MANAGER PANEL ===")
        print("1. Show Menu")
        print("2. Search Dish in Menu")
        print("3. Add New Dish in Menu")
        print("4. Delete Dish from Menu")
        print("5. Show Inventory Stock")
        print("6. Update / Restock Inventory")
        print("7. View Total Sales Report")
        print("8. View Best-Selling Dish")
        print("9. Logout")

        opt = input("Option chunein (1-9): ").strip()

        if opt == "1":
            show_menu()
        elif opt == "2":
            search_menu()
        elif opt == "3":
            add_menu()
        elif opt == "4":
            delete_menu()
        elif opt == "5":
            show_stock()
        elif opt == "6":
            update_stock()
        elif opt == "7":
            view_sales_report()
        elif opt == "8":
            best_selling_dish()
        elif opt == "9":
            print("Manager Logout!")
            break
        else:
            print("Error: Sahi option chunein (1-9).")