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
    if not student:
        return

    grades = [grade for grade in student["subjects_grades"].values() if grade is not None]
    average = sum(grades) / len(grades) if grades else None

    student["average_grade"] = average
    
def refresh_average():
    for student_id in students:
        average_grades(student_id)
    save()

def add_student():
    pattern_of_id = r"^ST-\d{4}-\d{5}$"
    student_id = input("Enter student ID (e.g., ST-2024-12345): ").strip()

    if not re.fullmatch(pattern_of_id, student_id):
        print("Error: Invalid Student ID format. Example of valid format: ST-2024-12345")
        return False

    pattern_of_name = r"^[A-Za-z-]+(?:\s[A-Za-z.-]+)+$"
    name = input("Enter full name: ").strip().title()

    if not re.fullmatch(pattern_of_name, name):
        print("Error: Invalid name format. Please enter a valid first and last name using letters, spaces, or hyphens.")
        return False 
    
    if student_id in students:
        print(f"Error: Record already exists. Student ID '{student_id}' is already registered.")
        return False

    if name in [student["name"] for student in students.values()]:
        print(f"Error: Record already exists. A student named '{name}' is already registered.")
        return False
    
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
    
    save()
    print(f"Success: Student '{name}' (ID: {student_id}) has been added successfully.")

def view_students():
    if not students:
        print("Notice: No student records found.")
        return

    output = []
    for student_id, values in students.items():
        name = values['name']
        grade = values['average_grade']
        grade_str = f"{grade:.2f}" if grade is not None else "No grades entered yet"
        
        output.append(
            f"ID: {student_id}\n"
            f"Name: {name}\n"
            f"Average Grade: {grade_str}\n"
            "----------------------------------------"
        )
    print("\n" + "\n".join(output))

def add_edit_grades():
    pattern_of_id = r"^ST-\d{4}-\d{5}$"
    student_id = input("Enter student ID: ").strip()

    if not re.fullmatch(pattern_of_id, student_id):
        print("Error: Invalid ID format. Expected format: ST-YYYY-XXXXX (e.g., ST-2024-12345).")
        return False

    if student_id not in students:
        print(f"Error: Student with ID '{student_id}' was not found in the database.")
        return False

    name = students[student_id]['name']
    subject_and_grades = students[student_id]['subjects_grades']

    print(f"\nStudent Selected: {name}")
    choice = input(f"Do you want to add or update grades for {name}? (y/n): ").strip().lower()

    if choice == 'y':
        print("\n--- Enrolled Subjects ---")
        subjects = list(subject_and_grades.keys())
        for index, (subject, grade) in enumerate(subject_and_grades.items(), 1):
            grade_display = grade if grade is not None else "Not Graded"
            print(f"{index}. {subject}: {grade_display}")

        try:
            update_grades = int(input("\nEnter the subject number to update: "))
        except ValueError:
            print("Error: Invalid input. Please enter a valid menu number.")
            return

        if update_grades < 1 or update_grades > len(subjects):
            print(f"Error: Selection out of range. Please choose a number between 1 and {len(subjects)}.")
            return

        key = subjects[update_grades - 1]

        try:
            new_grade = float(input(f"Enter new grade for '{key}' (0.00 - 5.00): "))
        except ValueError:
            print("Error: Invalid grade value. Please enter a numeric grade (e.g., 1.25, 88.5, etc.).")
            return

        if new_grade > 5.0 or new_grade < 0.0:
            print("Error: Grade out of bounds. Enter a grade between 0.00 and 5.00.")
        else:
            subject_and_grades[key] = new_grade
            print(f"Success: '{key}' updated to {new_grade}.")
            save()
    elif choice == 'n':
        print("Operation canceled.")
    else:
        print("Error: Invalid input. Please enter 'y' for yes or 'n' for no.")

def search_student():
    pattern_of_id = r"^ST-\d{4}-\d{5}$"
    student_id = input("Enter student ID to search: ").strip()
    
    if not re.fullmatch(pattern_of_id, student_id):
        print("Error: Invalid ID format. Expected format: ST-YYYY-XXXXX (e.g., ST-2024-12345).")
        return False

    student = students.get(student_id)
    
    if student:
        print(f"\nStudent Found: {student['name']}")
        print("Enrolled Subjects:")
        for i, (subject, grade) in enumerate(student['subjects_grades'].items(), 1):
            grade_display = grade if grade is not None else "N/A"
            print(f"  {i}. {subject} - Grade: {grade_display}")
    else:
        print(f"Error: No student record found matching ID '{student_id}'.")

def main_menu():
    while True:
        refresh_average()
        print("\n==============================")
        print("      STUDENT SYSTEM MENU     ")
        print("==============================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Add/Edit Grades")
        print("4. Search Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            add_edit_grades()
        elif choice == "4":
            search_student()
        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Error: Invalid selection. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main_menu()