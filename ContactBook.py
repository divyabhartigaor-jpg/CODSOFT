import json
import os

DATA_FILE = "contacts_data.json"


def load_contacts():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_contacts(contacts):
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)


def display_menu():
    print("\n===== CONTACT BOOK MENU =====")
    print("1. Add Contact")
    print("2. View Contact List")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")


def add_contact(contacts):
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    address = input("Enter address: ").strip()

    if not name or not phone:
        print("Name and phone number are required.")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address,
    })
    save_contacts(contacts)
    print(f"Contact '{name}' added.")


def view_contacts(contacts):
    if not contacts:
        print("No contacts saved yet.")
        return
    print("\n--- CONTACT LIST ---")
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} - {c['phone']}")


def view_full_contact(contact):
    print(f"Name:    {contact['name']}")
    print(f"Phone:   {contact['phone']}")
    print(f"Email:   {contact['email']}")
    print(f"Address: {contact['address']}")


def search_contact(contacts):
    if not contacts:
        print("No contacts saved yet.")
        return
    query = input("Search by name or phone number: ").strip().lower()
    results = [
        c for c in contacts
        if query in c["name"].lower() or query in c["phone"]
    ]
    if not results:
        print("No matching contacts found.")
        return
    print("\n--- SEARCH RESULTS ---")
    for c in results:
        print("-" * 30)
        view_full_contact(c)


def update_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return
    try:
        idx = int(input("Enter contact number to update: ")) - 1
        if 0 <= idx < len(contacts):
            c = contacts[idx]
            print("Leave a field blank to keep it unchanged.")
            name = input(f"New name [{c['name']}]: ").strip()
            phone = input(f"New phone [{c['phone']}]: ").strip()
            email = input(f"New email [{c['email']}]: ").strip()
            address = input(f"New address [{c['address']}]: ").strip()

            if name:
                c["name"] = name
            if phone:
                c["phone"] = phone
            if email:
                c["email"] = email
            if address:
                c["address"] = address

            save_contacts(contacts)
            print("Contact updated.")
        else:
            print("Invalid contact number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return
    try:
        idx = int(input("Enter contact number to delete: ")) - 1
        if 0 <= idx < len(contacts):
            removed = contacts.pop(idx)
            save_contacts(contacts)
            print(f"Contact '{removed['name']}' deleted.")
        else:
            print("Invalid contact number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    contacts = load_contacts()
    while True:
        display_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()