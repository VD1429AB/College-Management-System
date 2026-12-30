
def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")

    with open("students.txt", "a") as f:
        f.write(f"Student ID: {sid}\n")
        f.write(f"Name: {name}\n")
        f.write(f"Course: {course}\n\n")

    print("Student Added Successfully!")

def view_students():
    with open("students.txt", "r") as f:
        print(f.read())

def search_student():
    sid = input("Enter Student ID to Search: ")
    with open("students.txt", "r") as f:
        data = f.read()

    if f"Student ID: {sid}" in data:
        print("Student Found!")
    else:
        print("Student Not Found!")

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        break
    else:
        print("Invalid Choice")
