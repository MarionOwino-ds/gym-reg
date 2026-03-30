# Simple Gym System

members = []

# -------- Add Member --------
def add_member():
    name = input("Name: ")
    phone = input("Phone: ")

    # Check if phone already exists
    for m in members:
        if m["phone"] == phone:
            print("Phone already exists!")
            return

    member = {
        "name": name,
        "phone": phone
    }

    members.append(member)
    print("Member added successfully!")


# -------- Search Member --------
def search_member():
    phone = input("Enter phone to search: ")

    for m in members:
        if m["phone"] == phone:
            print("Member Found!")
            print("Name:", m["name"])
            print("Phone:", m["phone"])
            return

    print("Member not found.")


# -------- Menu --------
while True:
    print("\n1. Add Member")
    print("2. Search Member")
    print("3. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_member()
    elif choice == "2":
        search_member()
    elif choice == "3":
        break
    else:
        print("Invalid choice")