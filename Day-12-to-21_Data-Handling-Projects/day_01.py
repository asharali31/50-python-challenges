"""
Challenge 01: CLI Contact Book (CSV-Powered)

Create a terminal-based contact book tool that stores and manages contacts using a CSV file.

Your program should:
1. Ask the user to choose one of the following options:
   - Add a new contact
   - View all contacts
   - Search for a contact by name
   - Update an existing contact
   - Exit
2. Store contacts in a file called 'contacts.csv' with columns:
   - Name
   - Phone
   - Email
3. If the file doesn't exist, create it automatically.
4. Keep the interface clean and clear.
"""

import csv
import os

FILENAME = "contacts.csv"

if not os.path.exists(FILENAME):
    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Phone", "Email"])

def add_contact():
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    with open(FILENAME, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Name"].lower() == name.lower():
                print("\nContact name already exits")
                return
    
    with open(FILENAME, "a", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([name, phone, email])
        print("Contact added")

def view_contacts():
    with open(FILENAME, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        rows = list(reader)

        if len(rows) < 1:
            print("\nNo contacts found")
            return
        
        print("\nYour contacts: \n")

        for row in rows:
            print(f"{row[0]} | {row[1]} | {row[2]}")
        print()

def search_contact():
    term = input("\nEnter the name to search: ").strip().lower()
    found = False

    with open(FILENAME, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if term in row["Name"].lower():
                print(f"{row["Name"]} | {row["Phone"]} | {row["Email"]}")
                found = True

    if not found:
        print("\nMo matching contact found")

def update_contact():
    name = input("Enter the name of the contact to update: ").strip().lower()

    with open(FILENAME, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        contacts = [row for row in reader if row["Name"].lower() == name]

    if not contacts:
        print("\nContact not found")
        return

    contact = contacts[0]
    print(f"Current contact details for {contact['Name']}:")
    print(f"Name: {contact['Name']}")
    print(f"Phone: {contact['Phone']}")
    print(f"Email: {contact['Email']}")

    new_name = input("Enter the new name (or press Enter to keep the current name): ").strip()
    if new_name: contact["Name"] = new_name

    new_phone = input("Enter the new phone number (or press Enter to keep the current number): ").strip()
    if new_phone: contact["Phone"] = new_phone

    new_email = input("Enter the new email (or press Enter to keep the current email): ").strip()
    if new_email: contact["Email"] = new_email

    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=contact.keys())
        writer.writeheader()
        writer.writerow(contact)

    print(f"\nContact for {contact['Name']} updated successfully")

def delete_contact():
    name = input("Enter the name of the contact to delete: ").strip().lower()

    with open(FILENAME, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        contacts = [row for row in reader if row["Name"].lower() == name]

    if not contacts:
        print("\nContact not found")
        return

    contact = contacts[0]
    print(f"Current contact details for {contact['Name']}:")
    print(f"Name: {contact['Name']}")
    print(f"Phone: {contact['Phone']}")
    print(f"Email: {contact['Email']}")

    confirm = input("Are you sure you want to delete this contact? (y/n): ").strip().lower()
    if confirm != "y":
        print("\nDeletion cancelled")
        return

    with open(FILENAME, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    rows = [row for row in rows if row["Name"].lower() != name]

    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=contact.keys())
        writer.writeheader()
        writer.writerows(rows)

    print(f"\nContact for {contact['Name']} deleted successfully")

def main():
    while True:
        print("\n📕 Contact Book")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nChoose an option (1-6): ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("\nThanks for using our software")
            break
        else:
            print("Invalid choice of number")

if __name__ == "__main__":
    main() 