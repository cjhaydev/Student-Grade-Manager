import json

with open("students.json", "r") as file:
    students = json.load(file)

def add_student():
    student_id = input("Enter your student ID: ")
    name = input("Enter your name: ")

    if student_id in students:
        print("Student ID already exists. Please try again.")
        return
    if name in [student["name"] for student in students.values()]:
        print("Name already exists. Please try again.")
        return
    
    students[student_id] = {
        "name": name,
        "grades": {}
    }
    
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    print(f"Student {name} with ID {student_id} has been added.")

def view_students():
    pass

def main_menu():
    while True:
        print("\nMain Menu:")
        print("1. Add Student")
        print("2. View Students")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()