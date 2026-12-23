students = {}

def add_student():
    roll = input("Enter Roll Number: ")

    if roll in students:
        print("Student already exists!")
        return

    name = input("Enter Student Name: ")
    age = int(input("Enter Age: "))
    marks = []

    for i in range(3):
        mark = float(input(f"Enter subject {i+1} marks: "))
        marks.append(mark)

    students[roll] = {
        "name": name,
        "age": age,
        "marks": marks
    }

    print("Student added successfully!")


def display_students():
    if not students:
        print("No student records found.")
        return

    for roll, details in students.items():
        print("\n------------------------")
        print("Roll Number:", roll)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Marks:", details["marks"])
        print("Total:", sum(details["marks"]))
        print("Average:", sum(details["marks"]) / 3)


def search_student():
    roll = input("Enter Roll Number to search: ")

    if roll in students:
        print("Student Found!")
        print(students[roll])
    else:
        print("Student not found!")


def update_student():
    roll = input("Enter Roll Number to update: ")

    if roll in students:
        name = input("Enter New Name: ")
        age = int(input("Enter New Age: "))

        students[roll]["name"] = name
        students[roll]["age"] = age

        print("Student details updated!")
    else:
        print("Student not found!")


def delete_student():
    roll = input("Enter Roll Number to delete: ")

    if roll in students:
        del students[roll]
        print("Student deleted successfully!")
    else:
        print("Student not found!")


def find_topper():
    if not students:
        print("No student records available.")
        return

    topper = max(
        students.items(),
        key=lambda item: sum(item[1]["marks"])
    )

    print("Class Topper:", topper[1]["name"])
    print("Total Marks:", sum(topper[1]["marks"]))


while True:

    print("\n====== STUDENT MANAGEMENT SYSTEM ======")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Find Class Topper")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        find_topper()

    elif choice == "7":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid Choice! Try Again.")