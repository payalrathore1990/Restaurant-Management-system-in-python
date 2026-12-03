import json
import os


def get_stock():
    if os.path.exists("data/inventory.json"):
        f = open("data/inventory.json", "r")
        data = json.load(f)
        f.close()
        return data
    else:
        default = {
            "Paneer Tikka": 20,
            "Veg Spring Roll": 25,
            "Chilli Potato": 30,
            "Shahi Paneer": 20,
            "Dal Makhani": 25,
            "Mix Veg": 20,
            "Butter Naan": 60,
            "Tandoori Roti": 80,
            "Veg Biryani": 25,
            "Cold Coffee": 30,
            "Masala Chai": 50,
            "Gulab Jamun": 40,
        }
        f = open("data/inventory.json", "w")
        json.dump(default, f, indent=4)
        f.close()
        return default


def show_stock():
    stock = get_stock()
    print("\n====== INVENTORY STOCK======")
    for item in stock:
        print(item, ":", stock[item])


def update_stock():
    stock = get_stock()
    show_stock()

    name = input("\nenter item name:").strip()
    qty = input(" enter available stock: ").strip()

    if name == "" or not qty.isdigit() or int(qty) <= 0:
        print("please , enter correct name")
        return

    if name in stock:
        stock[name] = stock[name] + int(qty)
    else:
        stock[name] = int(qty)

    f = open("data/inventory.json", "w")
    json.dump(stock, f, indent=4)
    f.close()
    print("Stock updated")