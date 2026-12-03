import json
import os


def signup():
    if not os.path.exists("data"):
        os.mkdir("data")

    if os.path.exists("data/users.json"):
        f = open("data/users.json", "r")
        users = json.load(f)
        f.close()
    else:
        users = []

    uname = input("Username banayein: ").strip()
    email = input("Email dalein: ").strip().lower()
    pwd = input("Password banayein: ").strip()
    role = input("Role dalein (manager / staff): ").strip().lower()

    if uname == "" or email == "" or pwd == "":
        print("Error: Username, email aur password khali nahi ho sakte.")
        return

    if "@" not in email or "." not in email:
        print("Error: Sahi email dalein (jaise name@gmail.com).")
        return

    if role != "manager" and role != "staff":
        print("Error: Role sirf 'manager' ya 'staff' likhein.")
        return

    if role == "manager":
        code = input("Manager Secret Code dalein: ").strip()
        if code != "manager123":
            print("Error: Galat Secret Code!")
            return

    for u in users:
        if u["username"] == uname:
            print("Error: Ye username pehle se bana hai.")
            return
        if u.get("email") == email:
            print("Error: Ye email pehle se registered hai.")
            return

    users.append(
        {"username": uname, "email": email, "password": pwd, "role": role}
    )

    f = open("data/users.json", "w")
    json.dump(users, f, indent=4)
    f.close()
    print("Signup successful! Role:", role)


def signin():
    if not os.path.exists("data/users.json"):
        print("Error: Pehle Signup karein.")
        return None

    f = open("data/users.json", "r")
    users = json.load(f)
    f.close()

    uname = input("Username: ").strip()
    pwd = input("Password: ").strip()

    for u in users:
        if u["username"] == uname and u["password"] == pwd:
            print("Login successful! Welcome", uname, "(", u["role"], ")")
            return u["role"]

    print("Error: Galat username ya password.")
    return None