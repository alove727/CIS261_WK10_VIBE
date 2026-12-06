#Angelica Love
#CIS261
#WK10 VIBE Coding

import os
import sys


FILE_NAME = "student_grades.txt"


class Student:
    def __init__(self, name, student_id, test_scores):
        self.name = name
        self.id = student_id
        self.test_scores = test_scores
        self.average = sum(test_scores) / len(test_scores)
        self.grade = self.calculate_grade()

    def calculate_grade(self):
        if self.average >= 90:
            return "A"
        if self.average >= 80:
            return "B"
        if self.average >= 70:
            return "C"
        if self.average >= 60:
            return "D"
        return "F"


def load_students():
    students = []
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                try:
                    scores = [float(fields[index]) for index in range(2, 5)]
                    if not all(0 <= score <= 100 for score in scores):
                        raise ValueError("scores must be between 0 and 100")
                    students.append(Student(fields[0], fields[1], scores))
                except ValueError:
                    print(f"Skipping invalid record on line {line_number}.")
    except FileNotFoundError:
        print(f"No saved records found. They will be created in {FILE_NAME}.")
    except (OSError, UnicodeError) as error:
        print(f"Could not load student records: {error}")
    return students


def save_students(students):
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            for student in students:
                scores = "|".join(f"{score:.2f}" for score in student.test_scores)
                file.write(
                    f"{student.name}|{student.id}|{scores}|"
                    f"{student.average:.2f}|{student.grade}\n"
                )
        print(f"Saved {len(students)} student records to {FILE_NAME}.")
        return True
    except (OSError, UnicodeError) as error:
        print(f"Could not save student records: {error}")
        return False


def get_nonempty_text(prompt, field_name):
    while True:
        value = input(prompt).strip()
        if not value:
            print(f"{field_name} cannot be blank.")
        elif "|" in value or "\n" in value or "\r" in value:
            print(f"{field_name} cannot contain a pipe or newline.")
        else:
            return value


def get_test_score(test_number):
    while True:
        try:
            score = float(input(f"Enter Test {test_number} score (0-100): "))
            if 0 <= score <= 100:
                return score
            print("Score must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def add_student(students):
    print("\nAdd Student")
    name = get_nonempty_text("Enter student name: ", "Name")
    student_id = get_nonempty_text("Enter student ID: ", "ID")
    scores = [get_test_score(number) for number in range(1, 4)]
    student = Student(name, student_id, scores)
    students.append(student)
    print(
        f"\n    Added Student: {student.name} ({student.id})\n"
        f"    Average: {student.average:.2f} | Grade: {student.grade}\n"
    )
    #save_students(students)


def display_students(students):
    if not students:
        print("\nNo student records to display.")
        return

    name_width = max(22, max(len(student.name) for student in students))
    id_width = max(14, max(len(student.id) for student in students))
    print("\n" + "=" * (name_width + id_width + 44))
    print("ALL STUDENT RECORDS")
    print("=" * (name_width + id_width + 44) + "\n")
    print(
        f"{'Name':<{name_width}} {'ID':<{id_width}} {'Test 1':>8} {'Test 2':>8} "
        f"{'Test 3':>8} {'Average':>9} {'Grade':>5}"
    )
    print("-" * (name_width + id_width + 44))
    for student in students:
        print(
            f"{student.name:<{name_width}} {student.id:<{id_width}} "
            f"{student.test_scores[0]:>8.2f} {student.test_scores[1]:>8.2f} "
            f"{student.test_scores[2]:>8.2f} {student.average:>9.2f} "
            f"{student.grade:>5}"
        )


def display_statistics(students):
    if not students:
        print("\nClass statistics are unavailable: no student records.")
        return

    averages = [student.average for student in students]
    highest_student = max(students, key=lambda student: student.average)
    lowest_student = min(students, key=lambda student: student.average)
    print("\n" + "=" * 50)
    print("CLASS STATISTICS")
    print("=" * 50)
    print(f"Class average:   {sum(averages) / len(averages):.2f}")
    print(f"Highest average: {highest_student.average:.2f} ({highest_student.name})")
    print(f"Lowest average:  {lowest_student.average:.2f} ({lowest_student.name})")

    grade_counts = {grade: 0 for grade in ("A", "B", "C", "D", "F")}
    for student in students:
        grade_counts[student.grade] += 1
    print("\nClass Distribution:")
    for grade, count in grade_counts.items():
        print(f"    {grade}: {count} students")

def search_student(students):
    if not students:
        print("\nNo student records to search.")
        return

    print("\n" + "=" * 50)
    print("SEARCH STUDENT")
    print("=" * 50)
    name = input("Enter the student name to search for: ").strip()
    matches = [
        student for student in students
        if student.name.casefold() == name.casefold()
    ]
    if not matches:
        print(f"No student found with the name: {name}")
        return

    print("\nFound Student:")
    for student in matches:
        print(f"    Name: {student.name}")
        print(f"    ID: {student.id}")
        for test_number, score in enumerate(student.test_scores, start=1):
            print(f"    Test {test_number}: {score:.2f}")
        print(f"    Average: {student.average:.2f}")
        print(f"    Grade: {student.grade}\n")


def read_menu_choice():
    print("\n" + "=" * 50)
    print("STUDENT GRADE CALCULATOR")
    print("=" * 50)
    print(
        "1. Add a student\n"
        "2. Display all students\n"
        "3. Search by student name\n"
        "4. Display class statistics\n"
        "5. Save and exit (or press ESC)"
    )

    prompt = "\nSelect an option (1-5) or ESC to exit:  "
    if not sys.stdin.isatty():
        return input(prompt).strip()

    print(prompt, end="", flush=True)
    if os.name == "nt":
        import msvcrt

        key = msvcrt.getwch()
    else:
        import termios
        import tty

        terminal = sys.stdin.fileno()
        previous_settings = termios.tcgetattr(terminal)
        try:
            tty.setraw(terminal)
            key = sys.stdin.read(1)
        finally:
            termios.tcsetattr(terminal, termios.TCSADRAIN, previous_settings)

    print("ESC" if key == "\x1b" else key)
    return key

def main():
    print("=" * 50)
    print("WELCOME TO THE STUDENT GRADE CALCULATOR")
    print("=" * 50)
    students = load_students()
    while True:
        choice = read_menu_choice().casefold()
        if choice in ("5", "\x1b", "esc"):
            print("\nSaving records...")
            save_students(students)
            print("Thank you for using The Student Grade Calculator, Goodbye!")
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_statistics(students)
        else:
            print("Invalid option. Choose 1-5 or press ESC to exit.")


if __name__ == "__main__":
    main()