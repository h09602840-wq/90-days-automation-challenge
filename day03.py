''' fruits = ["apple", "banana", "mango"]

for fruit in fruits:
    print(f"Mujhe {fruit} pasand hai")

for i in range(1, 6):      # 1 se 5 tak
    print(i) 
password = ""
while password != "python123":
    password = input("Password? ")
print("Andar aa gaye!") 

student = {
    "name": "Ali",
    "age": 20,
    "city": "Faisalabad"
}

print(student["name"])            # Ali
student["age"] = 21               # badlo
student["email"] = "ali@mail.com" # naya jodo

for key, value in student.items():
    print(f"{key}: {value}")

print(student.get("phone", "nahi mila"))   # key na ho to error nahi, default '''


contacts = []

while True:
    print("\n===== CONTACT MANAGER =====")
    print("1. Contact add karo")
    print("2. Sab contacts dekho")
    print("3. Contact search karo")
    print("4. Exit")

    choice = input("Apni choice select karo: ")

    # Contact Add
    if choice == "1":
        name = input("Contact ka naam likho: ")
        phone = input("Phone number likho: ")

        contact = {
            "name": name,
            "phone": phone
        }

        contacts.append(contact)

        print("Contact successfully add ho gaya!")

    # All Contacts Dekho
    elif choice == "2":
        if len(contacts) == 0:
            print("Abhi koi contact nahi hai.")
        else:
            print("\n===== ALL CONTACTS =====")

            for contact in contacts:
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])
                print("-------------------")

    # Contact Search
    elif choice == "3":
        search_name = input("Search karne ke liye naam likho: ")

        found = False

        for contact in contacts:
            if contact["name"].lower() == search_name.lower():
                print("Contact mil gaya!")
                print("Name:", contact["name"])
                print("Phone:", contact["phone"])

                found = True
                break

        if found == False:
            print("Contact not found!")

    # Exit
    elif choice == "4":
        print("Contact Manager band ho raha hai. Allah Hafiz!")
        break

    else:
        print("Invalid choice! 1 se 4 tak select karo.")
