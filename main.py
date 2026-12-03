
import json
import os

FILE_NAME = "students.json"


# Load student records
def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)


# Save student records
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add a student
def add_student():
    students = load_students()

    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    department = input("Enter department: ")

    for student in students:
        if student["roll"] == roll:
            print("Roll number already exists!")
            return

    new_student = {
        "name": name,
        "roll": roll,
        "department": department
    }

    students.append(new_student)
    save_students(students)

    print("Student added successfully!")


# Display all students
def display_students():
    students = load_students()

    if not students:
        print("No student records found.")
        return

    print("\n--- STUDENT DETAILS ---")

    for student in students:
        print("Name:", student["name"])
        print("Roll Number:", student["roll"])
        print("Department:", student["department"])
        print("-----------------------")


# Search for a student
def search_student():
    students = load_students()
    roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll"] == roll:
            print("Student found!")
            print("Name:", student["name"])
            print("Roll:", student["roll"])
            print("Department:", student["department"])
            return

    print("Student not found.")


# Delete a student
def delete_student():
    students = load_students()
    roll = input("Enter roll number to delete: ")

    updated_students = [
        student for student in students
        if student["roll"] != roll
    ]

    if len(updated_students) == len(students):
        print("Student not found.")
    else:
        save_students(updated_students)
        print("Student deleted successfully!")


# Main menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        delete_student()
    elif choice == "5":
        print("Thank you for using the system!")
        break
    else:
        print("Invalid choice. Try again.")
