import json
import os
import csv
import re

DATA_FILE = "contacts_data.json"

contacts = {}


# ----------------------------
# File Operations
# ----------------------------

def load_contacts():
    global contacts
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            try:
                contacts = json.load(file)
            except json.JSONDecodeError:
                contacts = {}
    else:
        contacts = {}


def save_contacts():
    with open(DATA_FILE, "w") as file:
        json.dump(contacts, file, indent=4)


# ----------------------------
# Validation Functions
# ----------------------------

def valid_name(name):
    return bool(re.fullmatch(r"[A-Za-z ]{2,50}", name.strip()))


def valid_phone(phone):
    return bool(re.fullmatch(r"\d{10}", phone))


def valid_email(email):
    return bool(re.fullmatch(r"[\w\.-]+@[\w\.-]+\.\w+", email))


# ----------------------------
# Add Contact
# ----------------------------

def add_contact():
    name = input("Enter Name: ").title().strip()

    if not valid_name(name):
        print("Invalid name.")
        return

    if name in contacts:
        print("Contact already exists.")
        return

    phone = input("Enter Phone: ")

    if not valid_phone(phone):
        print("Invalid phone number.")
        return

    email = input("Enter Email: ")

    if not valid_email(email):
        print("Invalid email.")
        return

    address = input("Enter Address: ")

    group = input("Enter Group: ").title()

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address,
        "group": group
    }

    save_contacts()
    print("Contact Added Successfully.")


# ----------------------------
# Search Contact
# ----------------------------

def search_contact():
    keyword = input("Enter Name: ").lower()

    found = False

    for name, details in contacts.items():
        if keyword in name.lower():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])
            print("Address:", details["address"])
            print("Group:", details["group"])
            found = True

    if not found:
        print("No contact found.")


# ----------------------------
# Update Contact
# ----------------------------

def update_contact():
    name = input("Enter Contact Name: ").title()

    if name not in contacts:
        print("Contact not found.")
        return

    phone = input("New Phone: ")

    if phone:
        if valid_phone(phone):
            contacts[name]["phone"] = phone
        else:
            print("Invalid phone.")
            return

    email = input("New Email: ")

    if email:
        if valid_email(email):
            contacts[name]["email"] = email
        else:
            print("Invalid email.")
            return

    address = input("New Address: ")

    if address:
        contacts[name]["address"] = address

    group = input("New Group: ")

    if group:
        contacts[name]["group"] = group.title()

    save_contacts()

    print("Contact Updated.")


# ----------------------------
# Delete Contact
# ----------------------------

def delete_contact():
    name = input("Enter Contact Name: ").title()

    if name not in contacts:
        print("Contact not found.")
        return

    choice = input("Delete Contact? (Y/N): ").upper()

    if choice == "Y":
        del contacts[name]
        save_contacts()
        print("Deleted Successfully.")
    else:
        print("Cancelled.")


# ----------------------------
# Display All Contacts
# ----------------------------

def display_contacts():

    if not contacts:
        print("No Contacts Available.")
        return

    print("\n------ CONTACT LIST ------")

    for name, info in contacts.items():
        print(f"""
Name    : {name}
Phone   : {info['phone']}
Email   : {info['email']}
Address : {info['address']}
Group   : {info['group']}
-----------------------------
""")


# ----------------------------
# Export CSV
# ----------------------------

def export_csv():

    with open("contacts.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(["Name", "Phone", "Email", "Address", "Group"])

        for name, info in contacts.items():
            writer.writerow([
                name,
                info["phone"],
                info["email"],
                info["address"],
                info["group"]
            ])

    print("Contacts Exported Successfully.")


# ----------------------------
# Statistics
# ----------------------------

def statistics():
    print("\nTotal Contacts:", len(contacts))


# ----------------------------
# Main Menu
# ----------------------------

def menu():

    load_contacts()

    while True:

        print("""
========= CONTACT MANAGER =========

1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. Display Contacts
6. Export CSV
7. Statistics
0. Exit

==================================
""")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_contact()

        elif choice == "2":
            search_contact()

        elif choice == "3":
            update_contact()

        elif choice == "4":
            delete_contact()

        elif choice == "5":
            display_contacts()

        elif choice == "6":
            export_csv()

        elif choice == "7":
            statistics()

        elif choice == "0":
            save_contacts()
            print("Thank You!")
            break

        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    menu()