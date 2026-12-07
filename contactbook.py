import json

FILE_NAME = "contacts.json"


def load_contacts():
    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


    if not isinstance(data, list):
        return []
    return data


def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


def show_contact(number, contact):
    print(str(number) + ". " + contact["name"] + " | " + contact["phone"] + " | " + contact["email"])


def add_contact(contacts):
    name = input("Name: ").strip()
    if name == "":
        print("Name cannot be empty. Contact not added.")
        return
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    save_contacts(contacts)
    print("Contact added.")


def list_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts yet.")
        return
    print()
    print("----- All contacts -----")
    number = 1
    for contact in contacts:
        show_contact(number, contact)
        number += 1


def search_contacts(contacts):
    text = input("Search name: ").strip().lower()
    matches = []
    for i in range(len(contacts)):
        
        if text in contacts[i]["name"].lower():
            matches.append(i)

    if len(matches) == 0:
        print("No contact found.")
    else:
        print()
        print("Found " + str(len(matches)) + " contact(s):")
        for i in matches:
            show_contact(i + 1, contacts[i])
    return matches


def ask_for_number(contacts):
    
    try:
        number = int(input("Enter the contact number: "))
    except ValueError:
        print("That is not a number.")
        return -1
    if number < 1 or number > len(contacts):
        print("No contact with that number.")
        return -1
    return number - 1


def edit_contact(contacts):
    if len(contacts) == 0:
        print("No contacts to edit.")
        return
    list_contacts(contacts)
    position = ask_for_number(contacts)
    if position == -1:
        return

    contact = contacts[position]
    print("Press Enter to keep the old value.")
    new_name = input("Name [" + contact["name"] + "]: ").strip()
    new_phone = input("Phone [" + contact["phone"] + "]: ").strip()
    new_email = input("Email [" + contact["email"] + "]: ").strip()

    if new_name != "":
        contact["name"] = new_name
    if new_phone != "":
        contact["phone"] = new_phone
    if new_email != "":
        contact["email"] = new_email

    save_contacts(contacts)
    print("Contact updated.")


def delete_contact(contacts):
    if len(contacts) == 0:
        print("No contacts to delete.")
        return
    list_contacts(contacts)
    position = ask_for_number(contacts)
    if position == -1:
        return

    sure = input("Delete " + contacts[position]["name"] + "? (y/n): ").strip().lower()
    if sure == "y":
        contacts.pop(position)
        save_contacts(contacts)
        print("Contact deleted.")
    else:
        print("Cancelled.")


def main():
    contacts = load_contacts()
    print("=== Contact Book ===")

    while True:
        print()
        print("1. Add contact")
        print("2. List contacts")
        print("3. Search contacts")
        print("4. Edit contact")
        print("5. Delete contact")
        print("6. Quit")
        choice = input("Choose 1-6: ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            list_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            edit_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Please enter a number from 1 to 6.")


main()