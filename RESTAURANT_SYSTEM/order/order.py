from datetime import datetime
import json
import os
from inventory.inventory import get_stock
from menu.menu import get_menu, show_menu


def take_order():
    if not os.path.exists("data"):
        os.mkdir("data")

    menu = get_menu()
    stock = get_stock()

    # 1. Table number lena (try-except ke saath)
    try:
        table_no = int(input("\nTable number (1-5) ya Takeaway ke liye 0: "))
    except ValueError:
        print("Invalid input. Please enter a valid table number.")
        return

    if table_no < 0 or table_no > 5:
        print("Invalid table number. Please enter a number between 0 and 5.")
        return

    # 2. Purane orders load karna (try-except ke saath)
    orders = []
    if os.path.exists("data/orders.json"):
        try:
            f = open("data/orders.json", "r")
            orders = json.load(f)
            f.close()
        except Exception:
            orders = []

    now = datetime.now()
    order_time = now.strftime("%d-%m-%Y %I:%M %p")
    cart = []

    # 3. Ek saath kai items order karne ke liye loop
    while True:
        show_menu()

        try:
            item_id = int(input("Item ID : "))
            qty = int(input("Quantity: "))
        except ValueError:
            print("Invalid input. Please enter valid numbers for Item ID and Quantity.")
            continue

        if qty <= 0:
            print("Invalid quantity. Please enter a number greater than 0.")
            continue

        # Menu mein item dhundhna
        selected = None
        for m in menu:
            if m["id"] == item_id:
                selected = m
                break

        if selected is None:
            print("Incorrect ID.")
            continue

        dish_name = selected["name"]

        # Stock check karna
        if stock.get(dish_name, 0) < qty:
            print("Low Stock! Available:", stock.get(dish_name, 0))
            continue

        # Stock kam karna
        stock[dish_name] = stock[dish_name] - qty
        total = selected["price"] * qty

        # Order list mein jodna
        order_data = {
            "table": table_no,
            "item": dish_name,
            "price": selected["price"],
            "qty": qty,
            "total": total,
            "order_time": order_time
        }
        orders.append(order_data)
        cart.append(order_data)

        print("Added:", dish_name, "x", qty)

        more = input("add more dish ? (y/n): ").strip().lower()
        if more != "y":
            break

    if len(cart) == 0:
        print("order not found.")
        return

    # 4. Files save karna (try-except ke saath)
    try:
        f = open("data/inventory.json", "w")
        json.dump(stock, f, indent=4)
        f.close()

        f = open("data/orders.json", "w")
        json.dump(orders, f, indent=4)
        f.close()
    except Exception as e:
        print("Error saving files:", e)
        return

    # 5. Simple aur saaf Order Summary dikhana
    print("\n==============================")
    print("       ORDER SUMMARY          ")
    print("==============================")
    print("Table No :", table_no)
    print("Time     :", order_time)
    print("------------------------------")

    grand_total = 0
    for item in cart:
        print(item["item"], "x", item["qty"], "= Rs.", item["total"])
        grand_total = grand_total + item["total"]

    print("------------------------------")
    print("Total Amount : Rs.", grand_total)
    print("==============================")
    print("Order Saved Successfully!\n")