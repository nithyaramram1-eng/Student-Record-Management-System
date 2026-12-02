"""Student Record Management System - Codomax Internship Module 02."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT / "data"
CSV_FILE = DATA / "students.csv"
JSON_FILE = DATA / "students.json"
FIELDS = ["student_id", "name", "age", "course", "email"]


def setup_files():
    DATA.mkdir(exist_ok=True)
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()
    if not JSON_FILE.exists():
        JSON_FILE.write_text("[]", encoding="utf-8")


def validate_record(student_id, name, age, course, email):
    if not all(value.strip() for value in [student_id, name, age, course, email]):
        raise ValueError("All fields are required.")
    if not age.isdigit() or not 1 <= int(age) <= 120:
        raise ValueError("Age must be a number between 1 and 120.")
    if "@" not in email or "." not in email.split("@")[-1]:
        raise ValueError("Please enter a valid email.")
    return {"student_id": student_id.strip(), "name": name.strip(),
            "age": str(int(age)), "course": course.strip(), "email": email.strip()}


def load_json():
    setup_files()
    try:
        with JSON_FILE.open(encoding="utf-8") as f:
            records = json.load(f)
        return records if isinstance(records, list) else []
    except (OSError, json.JSONDecodeError) as error:
        print("JSON read error:", error)
        return []


def save_records(records):
    setup_files()
    try:
        with JSON_FILE.open("w", encoding="utf-8") as f:
            json.dump(records, f, indent=4)
        with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(records)
        return True
    except (OSError, csv.Error) as error:
        print("File save error:", error)
        return False


def add_student():
    records = load_json()
    try:
        record = validate_record(input("Student ID: "), input("Name: "),
            input("Age: "), input("Course: "), input("Email: "))
        if any(r["student_id"].lower() == record["student_id"].lower() for r in records):
            print("That student ID already exists.")
            return
        records.append(record)
        if save_records(records):
            print("Student added successfully.")
    except ValueError as error:
        print("Input error:", error)


def view_students():
    records = load_json()
    if not records:
        print("No student records found.")
        return
    print(f'{"ID":<12} {"NAME":<20} {"AGE":<5} {"COURSE":<18} EMAIL')
    print("-" * 75)
    for r in records:
        print(f'{r["student_id"]:<12} {r["name"]:<20} {r["age"]:<5} {r["course"]:<18} {r["email"]}')


def search_student():
    sid = input("Student ID to search: ").strip().lower()
    match = next((r for r in load_json() if r["student_id"].lower() == sid), None)
    if match:
        for key, value in match.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
    else:
        print("Student not found.")


def update_student():
    records = load_json()
    sid = input("Student ID to update: ").strip().lower()
    for index, old in enumerate(records):
        if old["student_id"].lower() == sid:
            try:
                updated = validate_record(old["student_id"],
                    input(f'Name [{old["name"]}]: ') or old["name"],
                    input(f'Age [{old["age"]}]: ') or old["age"],
                    input(f'Course [{old["course"]}]: ') or old["course"],
                    input(f'Email [{old["email"]}]: ') or old["email"])
                records[index] = updated
                if save_records(records):
                    print("Student updated successfully.")
            except ValueError as error:
                print("Input error:", error)
            return
    print("Student not found.")


def delete_student():
    records = load_json()
    sid = input("Student ID to delete: ").strip().lower()
    remaining = [r for r in records if r["student_id"].lower() != sid]
    if len(remaining) == len(records):
        print("Student not found.")
    elif save_records(remaining):
        print("Student deleted successfully.")


def main():
    setup_files()
    menu = {"1": add_student, "2": view_students, "3": search_student,
            "4": update_student, "5": delete_student}
    while True:
        print("\\n=== STUDENT RECORD MANAGEMENT SYSTEM ===")
        print("1 Add | 2 View | 3 Search | 4 Update | 5 Delete | 0 Exit")
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = menu.get(choice)
        if action:
            action()
        else:
            print("Invalid option. Choose 0 to 5.")


if __name__ == "__main__":
    main()
