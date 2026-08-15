import json

with open("students.json", "r") as file:
    students = json.load(file)

def add_student():
    student_id = input("Enter your student ID: ")
    name = input("Enter your name: ").capitalize()

    if student_id in students:
        print("Student ID arnlready exists. Please try again.")
        return
    if name in [student["name"] for student in students.values()]:
        print("Name already exists. Please try again.")
        return
    
    students[student_id] = {
        "name": name,
        "average grade": {},
        "subjects_grades": {
    "Mathematics in the Modern World": None,
    "Filipinohiya at Pambansang Kaunlaran": None,
    "Calculus 1": None,
    "Introduction to Industrial Engineering": None,
    "Computer Fundamentals and Programming": None,
    "Chemistry for Engineers": None,
    "Physical Activity Towards Health and Fitness 1": None,
    "Civic Welfare Training Service 1": None,
    "Reserved Officer Training Corps 1": None
},
    }
    
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

    print(f"Student {name} with ID {student_id} has been added.")

#OUTPUT SHOULD LOOK LIKE THIS:

#Student ID: Name: Student
#Average Grade:
#Grade: 98
#----------------------------------------
def view_students():
    output = []

    for student_id, values in students.items():
        name = values['name']
        grade = values['grades']

        output.append(
        f"ID: {student_id}\n"
        f"Name: {name}\n"
        f"Average Grades: {grade}")
    return print(f"{'\n\n'.join(output)}")

#Student: Juan
#Subject: Mathematics
#Grade: 92
def add_edit_grades():
    
    subjects = ['Math', 'Filipino', 'English']
    output = []
    for student_id, values in students.items():
        student_id = input("Enter your student ID: ")
        
        name = students[student_id]['name']
    
        output.append(
            f'Student: {name}\n'
        )
        choice = input(f'Add or update grades of {name}?: (y/n) ')

        if choice == 'y':
            subjects_grades = students[student_id]['subjects_grades']
            print(subjects_grades)



def main_menu():
    while True:
        print("\nMain Menu:")
        print("1. Add Student")
        print("2. View Students")
        print("3. Add/Edit Grades")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            add_edit_grades()
        elif choice == "4":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()