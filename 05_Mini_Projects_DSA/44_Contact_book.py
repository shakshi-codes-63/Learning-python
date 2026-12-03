# Day 44 - Project 5: Contact Book
# 100 Days of Code Challenge

contacts = {}

def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    contacts[name] = phone
    print(f"✅ {name} added successfully!")

def view_contacts():
    if not contacts:
        print("📭 Contact Book is empty!")
    else:
        print("\n--- All Contacts ---")
        for name, phone in contacts.items():
            print(f"👤 {name}: {phone}")

def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"🔍 Found: {name} - {contacts[name]}")
    else:
        print("❌ Contact not found!")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print(f"🗑️ {name} deleted successfully!")
    else:
        print("❌ Contact not found!")

def update_contact():
    name = input("Enter name to update: ")
    if name in contacts:
        new_phone = input("Enter new phone number: ")
        contacts[name] = new_phone
        print(f"✏️ {name}'s number updated!")
    else:
        print("❌ Contact not found!")

while True:
    print("\n===== 📒 CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Update Contact")
    print("6. Exit")

    choice = input("\nChoose an option (1-6): ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        update_contact()
    elif choice == "6":
        print("👋 Goodbye!")
        break
    else:
        print("⚠️ Invalid choice! Please select 1-6.")
