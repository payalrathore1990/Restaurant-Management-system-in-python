import json
import os


def get_menu():
    if os.path.exists("data/menu.json"):
        f = open("data/menu.json", "r")
        data = json.load(f)
        f.close()
        return data
    else:
        default = [
            # Starters
            {
                "id": 1,
                "name": "Paneer Tikka",
                "category": "Starters",
                "price": 220,
            },
            {
                "id": 2,
                "name": "Veg Spring Roll",
                "category": "Starters",
                "price": 140,
            },
            {
                "id": 3,
                "name": "Chilli Potato",
                "category": "Starters",
                "price": 130,
            },
            # Main Course
            {
                "id": 4,
                "name": "Shahi Paneer",
                "category": "Main Course",
                "price": 260,
            },
            {
                "id": 5,
                "name": "Dal Makhani",
                "category": "Main Course",
                "price": 210,
            },
            {
                "id": 6,
                "name": "Mix Veg",
                "category": "Main Course",
                "price": 180,
            },
            # Breads & Rice
            {"id": 7, "name": "Butter Naan", "category": "Breads", "price": 45},
            {"id": 8, "name": "Tandoori Roti", "category": "Breads", "price": 20},
            {"id": 9, "name": "Veg Biryani", "category": "Rice", "price": 190},
            # Beverages & Dessert
            {
                "id": 10,
                "name": "Cold Coffee",
                "category": "Beverages",
                "price": 90,
            },
            {
                "id": 11,
                "name": "Masala Chai",
                "category": "Beverages",
                "price": 40,
            },
            {
                "id": 12,
                "name": "Gulab Jamun",
                "category": "Dessert",
                "price": 70,
            },
        ]
        f = open("data/menu.json", "w")
        json.dump(default, f, indent=4)
        f.close()
        return default


def show_menu():
    menu = get_menu()
    print("\n================ RESTAURANT MENU ================")
    for item in menu:
        print(
            item["id"],
            ".",
            item["name"],
            "(",
            item["category"],
            ") - Rs.",
            item["price"],
        )
    print("=================================================")


def add_menu():
    menu = get_menu()
    name = input("enter ner dish name: ").strip()
    category = input(
        "Category (Starters / Main Course / Breads / Beverages / Dessert): "
    ).strip()
    price = input("Dish ka price: ").strip()

    # Validation
    if name == "" or category == "" or not price.isdigit() or int(price) <= 0:
        print("please, enter correct namr, category and price.")
        return

    # Duplicate dish check
    for m in menu:
        if m["name"].lower() == name.lower():
            print("already available dish in menu.")
            return

    new_id = len(menu) + 1
    menu.append({
        "id": new_id,
        "name": name,
        "category": category,
        "price": int(price),
    })

    f = open("data/menu.json", "w")
    json.dump(menu, f, indent=4)
    f.close()
    print("Dish added in menu......")