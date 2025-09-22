import json
import os

CONTACT_FILE = "contacts.json"

# ---------------------- Utility Functions ----------------------

def load_contacts():
    if not os.path.exists(CONTACT_FILE):
        return []
    with open(CONTACT_FILE, "r") as file:
        return json.load(file)

def save_contacts(contacts):
    with open(CONTACT_FILE, "w") as file:
        json.dump(contacts, file, indent=4)

# ---------------------- CRUD Functions ----------------------

def add_contact():
    name = input("Enter name: ").strip()
    phone = input("Enter phone: ").strip()
    email = input("Enter email: ").strip()

    if not name or not phone:
        print("❌ Name and phone number are required.")
        return

    contacts = load_contacts()
    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("✅ Contact added successfully.")

def view_contacts():
    contacts = load_contacts()
    if not contacts:
        print("📭 No contacts found.")
        return
    print("\n📇 Contact List:")
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c['name']} | 📞 {c['phone']} | 📧 {c['email']}")

def search_contacts():
    query = input("🔍 Enter name or phone to search: ").strip().lower()
    contacts = load_contacts()
    found = [c for c in contacts if query in c['name'].lower() or query in c['phone']]
    
    if not found:
        print("❌ No matching contact found.")
        return
    
    print("\n🔎 Search Results:")
    for i, c in enumerate(found, 1):
        print(f"{i}. {c['name']} | 📞 {c['phone']} | 📧 {c['email']}")

def delete_contact():
    view_contacts()
    contacts = load_contacts()
    try:
        index = int(input("Enter contact number to delete: ")) - 1
        if 0 <= index < len(contacts):
            removed = contacts.pop(index)
            save_contacts(contacts)
            print(f"🗑️ Contact '{removed['name']}' deleted.")
        else:
            print("❌ Invalid contact number.")
    except ValueError:
        print("❌ Please enter a valid number.")

# ---------------------- Menu ----------------------

def show_menu():
    print("\n📒 CONTACT BOOK MENU")
    print("1. View contacts")
    print("2. Add contact")
    print("3. Search contacts")
    print("4. Delete contact")
    print("0. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter choice (0-4): ").strip()
        
        if choice == "1":
            view_contacts()
        elif choice == "2":
            add_contact()
        elif choice == "3":
            search_contacts()
        elif choice == "4":
            delete_contact()
        elif choice == "0":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
