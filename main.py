import json
import re

try:
    with open("students.json", "r") as file:
        students = json.load(file)
except FileNotFoundError:
    students = {}

    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

def save():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

def average_grades(student_id):
    student = students.get(student_id)

    grades = []

    for grade in student["subjects_grades"].values():
        if grade is not None:
            grades.append(grade)

    if grades:
        average = sum(grades) / len(grades)
    else:
        average = None

    student["average_grade"] = average

    save()

#AVERAGE GRADE ALL TIME REFRESHER
def refresh_average():
    for student_id in students:
        average_grades(student_id)


def add_student():
    pattern_of_id = r"^ST-\d{4}-\d{5}$"
    student_id = input("Enter your student ID: ")

    if not re.fullmatch(pattern_of_id, student_id):
        print("Invalid ID format.")
        return False

    pattern_of_name = r"^[A-Za-z-]+(?:\s[A-Za-z.-]+)+$"
    name = input("Enter your name: ").title()

    if not re.fullmatch(pattern_of_name, name):
        print("Invalid name format.")
        return False 
    
    if student_id in students:
        print("Student ID already exists. Please try again.")
        return
    if name in [student["name"] for student in students.values()]:
        print("Name already exists. Please try again.")
        return
    
    students[student_id] = {
        "name": name,
        "average_grade": None,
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
        grade = values['average_grade']
    
        output.append(
        f"ID: {student_id}\n"
        f"Name: {name}\n"
        f"Average Grades: {grade}")
    print(f"{'\n\n'.join(output)}")

#Student: Juan
#Subject: Mathematics
#Grade: 92
def add_edit_grades():
    pattern_of_id = r"^ST-\d{4}-\d{5}$"
    student_id = input("Enter your student ID: ")

    if not re.fullmatch(pattern_of_id, student_id):
        print("Invalid ID format.")
        return False

    if student_id not in students:
        print("Student not found")
        return False

    name = students[student_id]['name']
    subject_and_grades =  students[student_id]['subjects_grades']

    print(f"Student: {name}")
    choice = input(f'Add or update grades of {name}?: (y/n) ')

    if choice == 'y':
        for index, (subject, grade) in enumerate(subject_and_grades.items(), 1):
            print(str(f"{index}: {subject} - {grade}"))

        try:
            update_grades = int(input("Enter number to update the grade: "))
        except ValueError:
            print("Please enter a valid number.")
            return

        subjects = list(subject_and_grades.keys())

        if update_grades < 1 or update_grades > len(subjects):
            print("Invalid subject number.")
            return

        key = subjects[update_grades - 1]

        subjects = list(subject_and_grades.keys())
        key = (subjects[update_grades-1]) #Pangalan ng subject -> string siya

        try:
            new_grade = float(input(f'Enter grades of {key}: '))
        except ValueError:
            print("Grades should be a number")
            return

        if new_grade > 5.0:
                print("Invalid! Grade should not be greater than 5")
        elif new_grade < 0:
                print("Invalid! Grade should not be less than zero")
        else:
            subject_and_grades[key] = new_grade
            print(f"{key} has been updated successfully! New grade: {new_grade}")
            save()

def search_student():
    pattern_of_id = r"^ST-\d{4}-\d{5}$"
    student_id = input("Enter your student ID: ")
    
    if not re.fullmatch(pattern_of_id, student_id):
        print("Invalid ID format.")
        return False

    student = students.get(student_id)
    
    if student:
        print(f"Student: {student['name']}")
        print("Enrolled Subjects: ")
        for i, subject in enumerate(student['subjects_grades'], 1):
            print(f"{i}. {subject}")
    else:
        print("Student not found.")
    


def main_menu():
    while True:
        refresh_average()
        print("\nMain Menu:")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Add/Edit Grades")
        print("4. Search Students")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            add_edit_grades()
        elif choice == "4":
            search_student()
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()