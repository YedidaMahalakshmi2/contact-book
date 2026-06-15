contacts = {}

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contacts[name] = {
            "phone": phone,
            "email": email,
            "address": address
        }

        print("Contact added successfully!")

    elif choice == "2":
        if contacts:
            for name, details in contacts.items():
                print("\nName:", name)
                print("Phone:", details["phone"])
                print("Email:", details["email"])
                print("Address:", details["address"])
        else:
            print("No contacts found")

    elif choice == "3":
        search = input("Enter name to search: ")

        if search in contacts:
            print(contacts[search])
        else:
            print("Contact not found")

    elif choice == "4":
        name = input("Enter contact name to update: ")

        if name in contacts:
            phone = input("New phone: ")
            email = input("New email: ")
            address = input("New address: ")

            contacts[name] = {
                "phone": phone,
                "email": email,
                "address": address
            }

            print("Contact updated!")
        else:
            print("Contact not found")

    elif choice == "5":
        name = input("Enter contact name to delete: ")

        if name in contacts:
            del contacts[name]
            print("Contact deleted!")
        else:
            print("Contact not found")

    elif choice == "6":
        print("Exiting Contact Book...")
        break

    else:
        print("Invalid choice")