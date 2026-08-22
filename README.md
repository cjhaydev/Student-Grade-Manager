# Student Grade Manager

A simple Python-based Student Grade Manager that allows users to manage student records, enrolled subjects, and grades using a JSON file for persistent data storage.

---

## 📋 Features

- **Add New Students**: Register new student records seamlessly.
- **Data Validation (Regex)**:
  - Validates **Student ID** format.
  - Validates **Student Names** (supports letters, spaces, periods, and hyphens).
- **Duplicate Prevention**: Prevents adding duplicate Student IDs or student names.
- **View Records**: Display all registered students along with their average grades.
- **Grade Management**: Add or update subject grades for individual students.
- **Automatic Grade Calculation**: Computes the student's average grade automatically based only on graded subjects.
- **Student Search**: Search for existing records quickly using Student ID.
- **Persistent Data Storage**: Uses JSON to save and load data automatically across sessions.
- **Robust Error Handling**: Built-in input validation to prevent crashes and ensure data integrity.

---

## 🛠️ Technologies Used

- **Python 3**: Core application logic.
- **JSON**: Lightweight local data storage.
- **Regex (`re`)**: Pattern matching for input validation.

---

## 📂 Project Structure

```text
Student-Grade-Manager/
│
├── main.py          # Main application file containing menu logic & core functions
├── students.json    # JSON file for persistent data storage (auto-generated)
└── README.md        # Project documentation
```

---

## 📑 Data Formats & Rules

### 🆔 Student ID Format
The system strictly enforces the following Student ID format:
- `ST-YYYY-XXXXX`
- **Examples**: `ST-2024-12345`, `ST-2025-54321`

### 👤 Name Format
Names may contain standard alphabetical characters, spaces, periods, and hyphens.
- **Examples**: `Juan D. Cruz`, `Maria A. Santos`, `C-jhay N. Zamudio`

### 📚 Enrolled Subjects
Each student is registered with the following default subjects:
1. Mathematics in the Modern World
2. Filipinohiya at Pambansang Kaunlaran
3. Calculus 1
4. Introduction to Industrial Engineering
5. Computer Fundamentals and Programming
6. Chemistry for Engineers
7. Physical Activity Towards Health and Fitness 1
8. Civic Welfare Training Service 1
9. Reserved Officer Training Corps 1

### 📊 Grading System
- **Grade Range**: `0.00` – `5.00`
- **Average Calculation**: Calculated **only** from subjects with entered grades (non-`null` values).

> **Example Calculation:**  
> - Calculus 1: `1.50`  
> - Chemistry for Engineers: `2.00`  
> - Other subjects: *Not Graded (`null`)*  
>  
> $$	ext{Average} = rac{1.50 + 2.00}{2} = 1.75$$

---

## 🚀 How to Run

1. **Prerequisites**: Ensure [Python 3](https://www.python.org/downloads/) is installed on your system.
2. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/Student-Grade-Manager.git
   cd Student-Grade-Manager
   ```
3. **Run the application**:
   ```bash
   python main.py
   ```

### 🖥️ Main Menu Interface
Upon launching, the interactive menu will be displayed:

```text
==============================
      STUDENT SYSTEM MENU
==============================
1. Add Student
2. View All Students
3. Add/Edit Grades
4. Search Student
5. Exit
```

---

## 💾 Data Storage

Student records are stored locally in `students.json`. The program automatically initializes this file if it does not exist.

### Sample JSON Structure
```json
{
    "ST-2024-12345": {
        "name": "Juan D. Cruz",
        "average_grade": 1.75,
        "subjects_grades": {
            "Mathematics in the Modern World": null,
            "Filipinohiya at Pambansang Kaunlaran": null,
            "Calculus 1": 1.50,
            "Introduction to Industrial Engineering": null,
            "Computer Fundamentals and Programming": null,
            "Chemistry for Engineers": 2.00,
            "Physical Activity Towards Health and Fitness 1": null,
            "Civic Welfare Training Service 1": null,
            "Reserved Officer Training Corps 1": null
        }
    }
}
```
*Note: A `null` value indicates that no grade has been recorded yet.*

---

## 💡 Concepts Practiced

This project was built to apply key fundamental Python programming concepts:

- **Variables & Data Types**
- **Control Flow**: Conditional statements (`if-elif-else`) and loops (`while`, `for`)
- **Functions & Modularization**
- **Data Structures**: Lists, Dictionaries, and Nested Dictionaries
- **List Comprehensions**
- **File I/O & JSON Processing**
- **Regular Expressions (`re`)**
- **Exception & Error Handling** (`try-except`)
- **CRUD Operations** (Create, Read, Update)

---

## 🔮 Future Improvements

Planned features and enhancements for future releases:

- [ ] Delete student records
- [ ] Edit existing student information (e.g., name updates)
- [ ] Compute highest and lowest grades across subjects/students
- [ ] Sort students by average grade or name
- [ ] Search students by name or partial string
- [ ] Flexible / configurable grading scales
- [ ] Graphical User Interface (GUI) using Tkinter or PySide
- [ ] Database integration using SQLite
- [ ] Export student records to CSV/PDF reports

---

## 👨‍💻 Author

**C-jhay Zamudio**  
*BS Industrial Engineering Student*  
Polytechnic University of the Philippines – Sto. Tomas Campus