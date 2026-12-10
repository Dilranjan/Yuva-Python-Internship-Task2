import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "students.json"


class Student:
    def __init__(self, student_id, name, marks):
        self.student_id = str(student_id)
        self.name = name.strip()
        self.marks = marks

    def total(self):
        return sum(self.marks.values())

    def average(self):
        return self.total() / len(self.marks) if self.marks else 0

    def grade(self):
        avg = self.average()
        if avg >= 90: return "A+"
        if avg >= 80: return "A"
        if avg >= 70: return "B"
        if avg >= 60: return "C"
        if avg >= 40: return "D"
        return "F"

    def to_dict(self):
        return {"student_id": self.student_id, "name": self.name, "marks": self.marks}

    @classmethod
    def from_dict(cls, data):
        return cls(data["student_id"], data["name"], data["marks"])


def load_students():
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return [Student.from_dict(item) for item in json.load(file)]
    except (json.JSONDecodeError, KeyError, TypeError):
        print("Warning: invalid data file; starting with no records.")
        return []


def save_students(students):
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump([s.to_dict() for s in students], file, indent=4)


def get_marks():
    marks = {}
    for subject in ["Python", "DBMS", "Software Engineering"]:
        while True:
            try:
                score = float(input(f"Enter {subject} marks (0-100): "))
                if 0 <= score <= 100:
                    marks[subject] = score
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter a valid number.")
    return marks


def add_student(students):
    sid = input("Student ID: ").strip()
    if not sid or any(s.student_id == sid for s in students):
        print("ID is empty or already exists.")
        return
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    students.append(Student(sid, name, get_marks()))
    save_students(students)
    print("Student record saved.")


def display_students(students):
    if not students:
        print("No records found.")
        return
    print("\nID | Name | Total | Average | Grade")
    for s in students:
        print(f"{s.student_id} | {s.name} | {s.total():.1f} | {s.average():.2f} | {s.grade()}")


def search_student(students):
    sid = input("Enter student ID: ").strip()
    for s in students:
        if s.student_id == sid:
            print(f"Name: {s.name}\nMarks: {s.marks}\nTotal: {s.total():.1f}")
            print(f"Average: {s.average():.2f}\nGrade: {s.grade()}")
            return
    print("Student not found.")


def main():
    students = load_students()
    while True:
        print("\nSTUDENT PERFORMANCE MANAGEMENT")
        print("1. Add student\n2. Display students\n3. Search student\n4. Exit")
        choice = input("Choose (1-4): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Choose 1-4.")


if __name__ == "__main__":
    main()

