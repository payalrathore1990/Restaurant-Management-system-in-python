from datetime import datetime
import json
import os


def generate_bill():
    # 1. Orders file check aur load karna (try-except ke saath)
    if not os.path.exists("data/orders.json"):
        print("order not found.")
        return

    try:
        f = open("data/orders.json", "r")
        orders = json.load(f)
        f.close()
    except Exception:
        print("empty file.")
        return

    if len(orders) == 0:
        print("No pending orders.")
        return

    # 2. Table number lena (try-except ke saath)
    try:
        table = int(input("\nTable number (1-5) ya Takeaway ke liye 0: "))
    except ValueError:
        print("Invalid input. Please enter a valid table number.")
        return

    if table < 0 or table > 5:
        print("Invalid table number. Please enter a number between 0 and 5.")
        return

    # 3. Us table ke orders dhundhna
    subtotal = 0
    found = False
    remaining_orders = []
    sold_items = []

    for o in orders:
        if o["table"] == table:
            found = True
            subtotal = subtotal + o["total"]
            sold_items.append(o)
        else:
            remaining_orders.append(o)

    if not found:
        print("No orders found for the specified table.")
        return

    # 4. Payment Mode puchna
    print("\nPayment Mode: 1. Cash  2. UPI  3. Card")
    pay_choice = input("Choice: (1-3): ").strip()
    if pay_choice == "1":
        payment_mode = "Cash"
    elif pay_choice == "2":
        payment_mode = "UPI"
    elif pay_choice == "3":
        payment_mode = "Card"
    else:
        payment_mode = "Cash"

    # 5. Discount aur 5% GST calculate karna
    if subtotal >= 500:
        discount = round(subtotal * 0.10, 2)  # 10% discount
    else:
        discount = 0

    after_discount = subtotal - discount
    gst = round(after_discount * 0.05, 2)  # 5% GST
    grand_total = round(after_discount + gst, 2)

    now = datetime.now()
    bill_time = now.strftime("%d-%m-%Y %I:%M %p")
    label = "Takeaway" if table == 0 else "Table " + str(table)

    # 6. Bill ki lines taiyar karna
    lines = []
    lines.append("==========================================")
    lines.append("          FINAL BILL (" + label + ")          ")
    lines.append("==========================================")
    lines.append("Date & Time  : " + bill_time)
    lines.append("Payment Mode : " + payment_mode)
    lines.append("------------------------------------------")

    for item in sold_items:
        line_text = item["item"] + " x " + str(item["qty"]) + " = Rs." + str(item["total"])
        lines.append(line_text)

    lines.append("------------------------------------------")
    lines.append("Subtotal        : Rs." + str(subtotal))
    lines.append("Discount (10%)  : -Rs." + str(discount))
    lines.append("GST (5%)        : +Rs." + str(gst))
    lines.append("------------------------------------------")
    lines.append("GRAND TOTAL     : Rs." + str(grand_total))
    lines.append("==========================================")
    lines.append("      Thank You! Please Visit Again       ")
    lines.append("==========================================")

    # Screen par bill print karna
    print("")
    for line in lines:
        print(line)

    # 7. Receipt save karna aur paid orders hatana (try-except ke saath)
    try:
        f = open("data/receipt.txt", "w")
        for line in lines:
            f.write(line + "\n")
        f.close()

        f = open("data/orders.json", "w")
        json.dump(remaining_orders, f, indent=4)
        f.close()
    except Exception as e:
        print("File save error:", e)

    # 8. Table booking free karna
    if table != 0 and os.path.exists("data/bookings.json"):
        try:
            f = open("data/bookings.json", "r")
            bookings = json.load(f)
            f.close()

            new_bookings = []
            for b in bookings:
                if b["table"] != table:
                    new_bookings.append(b)

            f = open("data/bookings.json", "w")
            json.dump(new_bookings, f, indent=4)
            f.close()
        except Exception:
            pass

    print("\nBill generated and receipt saved!\n")