
import csv
import os
from datetime import date

# Folder creation
os.makedirs("data", exist_ok=True)
os.makedirs("reports", exist_ok=True)

STUDENT_FILE = "data/students.csv"
ATTENDANCE_FILE = "data/attendance.csv"
RESULT_FILE = "data/results.csv"


# Create CSV files
def create_files():
    files = {
        STUDENT_FILE: ["ID", "Name", "Department"],
        ATTENDANCE_FILE: ["ID", "Date", "Status"],
        RESULT_FILE: ["ID", "Subject", "Marks", "Total"]
    }

    for filename, headers in files.items():
        if not os.path.exists(filename):
            with open(filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(headers)


# Add Student
def add_student():
    sid = input("Enter Student ID: ").strip()
    name = input("Enter Student Name: ").strip()
    department = input("Enter Department: ").strip()

    if not sid or not name or not department:
        print("All fields are required!")
        return

    with open(STUDENT_FILE, "r", newline="") as file:
        students = list(csv.DictReader(file))

    if any(s["ID"] == sid for s in students):
        print("Student ID already exists!")
        return

    with open(STUDENT_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([sid, name, department])

    print("Student added successfully!")


# View Students
def view_students():
    with open(STUDENT_FILE, "r", newline="") as file:
        students = csv.DictReader(file)

        print("\n--- STUDENT LIST ---")
        for student in students:
            print(
                student["ID"],
                student["Name"],
                student["Department"]
            )


# Mark Attendance
def mark_attendance():
    sid = input("Enter Student ID: ").strip()

    with open(STUDENT_FILE, "r", newline="") as file:
        students = list(csv.DictReader(file))

    if not any(s["ID"] == sid for s in students):
        print("Student not found!")
        return

    today = date.today().isoformat()

    with open(ATTENDANCE_FILE, "r", newline="") as file:
        records = list(csv.DictReader(file))

    if any(r["ID"] == sid and r["Date"] == today
           for r in records):
        print("Attendance already marked today!")
        return

    status = input("Enter P for Present or A for Absent: ").upper()

    if status not in ["P", "A"]:
        print("Invalid attendance status!")
        return

    with open(ATTENDANCE_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([sid, today, status])

    print("Attendance recorded successfully!")


# Attendance Report
def attendance_report():
    sid = input("Enter Student ID: ").strip()

    with open(ATTENDANCE_FILE, "r", newline="") as file:
        records = list(csv.DictReader(file))

    student_records = [r for r in records if r["ID"] == sid]

    if not student_records:
        print("No attendance records found!")
        return

    total = len(student_records)
    present = sum(1 for r in student_records
                  if r["Status"] == "P")

    percentage = (present / total) * 100

    print("\n--- ATTENDANCE REPORT ---")
    print("Student ID:", sid)
    print("Total Classes:", total)
    print("Present:", present)
    print("Absent:", total - present)
    print("Attendance Percentage:", round(percentage, 2), "%")


# Add Examination Marks
def add_result():
    sid = input("Enter Student ID: ").strip()

    with open(STUDENT_FILE, "r", newline="") as file:
        students = list(csv.DictReader(file))

    if not any(s["ID"] == sid for s in students):
        print("Student not found!")
        return

    subject = input("Enter Subject Name: ").strip()

    try:
        marks = float(input("Enter Obtained Marks: "))
        total = float(input("Enter Full Marks: "))

        if not subject or total <= 0 or marks < 0 or marks > total:
            print("Invalid subject or marks!")
            return

    except ValueError:
        print("Please enter valid numbers!")
        return

    with open(RESULT_FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([sid, subject, marks, total])

    print("Result saved successfully!")


# Result Report
def result_report():
    sid = input("Enter Student ID: ").strip()

    with open(RESULT_FILE, "r", newline="") as file:
        records = list(csv.DictReader(file))

    student_results = [r for r in records if r["ID"] == sid]

    if not student_results:
        print("No result records found!")
        return

    obtained = sum(float(r["Marks"]) for r in student_results)
    maximum = sum(float(r["Total"]) for r in student_results)

    percentage = (obtained / maximum) * 100

    if percentage >= 80:
        grade = "A+"
    elif percentage >= 70:
        grade = "A"
    elif percentage >= 60:
        grade = "B"
    elif percentage >= 50:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    print("\n--- RESULT REPORT ---")

    for r in student_results:
        print(r["Subject"], ":", r["Marks"], "/", r["Total"])

    print("Total Obtained:", obtained)
    print("Total Marks:", maximum)
    print("Percentage:", round(percentage, 2), "%")
    print("Grade:", grade)


# Main Menu
def main():
    create_files()

    while True:
        print("\n================================")
        print(" ATTENDANCE AND RESULT PROCESSOR")
        print("================================")
        print("1. Add Student")
        print("2. View Students")
        print("3. Mark Attendance")
        print("4. Attendance Report")
        print("5. Add Examination Result")
        print("6. Student Result Report")
        print("7. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            mark_attendance()

        elif choice == "4":
            attendance_report()

        elif choice == "5":
            add_result()

        elif choice == "6":
            result_report()

        elif choice == "7":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
