import json

with open("students.json", "r") as file:
    students = json.load(file)

student_id = input("Enter your student ID: ")
name = input("Enter your name: ")

students[student_id] = {
    "name": name,
    "grades": {}
}

with open("students.json", "w") as file:
    json.dump(students, file, indent=4)

print(f"Student {name} with ID {student_id} has been added.")