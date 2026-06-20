import os
import sys

DATA_FILE = "student_grades.txt"

# I prefer using a list of dictionaries for this program.
# Each record contains: name, id, test1, test2, test3, average, grade.

def calculate_average(test1, test2, test3):
    return round((test1 + test2 + test3) / 3.0, 2)


def calculate_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_records(filename):
    students = []
    if not os.path.exists(filename):
        return students

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Warning: skipping malformed line {line_number} in {filename}.")
                    continue

                name, student_id, test1, test2, test3, average, grade = parts
                try:
                    record = {
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    }
                except ValueError:
                    print(f"Warning: invalid numeric data on line {line_number} in {filename}. Skipping.")
                    continue

                students.append(record)
    except (OSError, IOError) as error:
        print(f"Error loading records from {filename}: {error}")

    return students


def save_records(filename, students):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|{student['test2']:.2f}|{student['test3']:.2f}|{student['average']:.2f}|{student['grade']}\n"
                )
    except (OSError, IOError) as error:
        print(f"Error saving records to {filename}: {error}")


def get_string_input(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be blank. Please try again.")


def get_float_input(prompt):
    while True:
        value = input(prompt).strip()
        if value.upper() == "ESC" or value == "\x1b":
            return None
        try:
            return float(value)
        except ValueError:
            print("Invalid number. Enter a numeric score like 87.5 or type ESC to cancel.")


def add_student(students):
    print("\nAdd New Student Record")
    print("Type ESC at any prompt to return to the main menu.")

    name = get_string_input("Student name: ")
    if name.upper() == "ESC":
        return

    student_id = get_string_input("Student ID: ")
    if student_id.upper() == "ESC":
        return

    test_scores = []
    for test_label in ["Test 1", "Test 2", "Test 3"]:
        score = get_float_input(f"{test_label} score: ")
        if score is None:
            print("Canceled adding student. Returning to main menu.")
            return
        test_scores.append(score)

    average = calculate_average(*test_scores)
    grade = calculate_grade(average)

    students.append({
        "name": name,
        "id": student_id,
        "test1": test_scores[0],
        "test2": test_scores[1],
        "test3": test_scores[2],
        "average": average,
        "grade": grade,
    })

    print(f"Added {name} with average {average:.2f} and grade {grade}.")


def display_students(students):
    if not students:
        print("\nNo student records available.")
        return

    print("\nStudent Records")
    print("--------------------------------------------------------------------------")
    print("Name                 ID         Test1   Test2   Test3   Average  Grade")
    print("--------------------------------------------------------------------------")
    for student in students:
        print(
            f"{student['name']:<20} {student['id']:<9} "
            f"{student['test1']:<7.2f} {student['test2']:<7.2f} {student['test3']:<7.2f} "
            f"{student['average']:<8.2f} {student['grade']}"
        )
    print("--------------------------------------------------------------------------")


def class_statistics(students):
    if not students:
        print("\nNo student records available to calculate statistics.")
        return

    averages = [student["average"] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_avg = round(sum(averages) / len(averages), 2)

    print("\nClass Statistics")
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Class average:   {class_avg:.2f}")


def search_student(students):
    if not students:
        print("\nNo student records available.")
        return

    query = input("\nEnter student name to search (case-insensitive): ").strip()
    if not query:
        print("Search query cannot be blank.")
        return
    if query.upper() == "ESC" or query == "\x1b":
        return

    matches = [s for s in students if query.lower() in s["name"].lower()]
    if not matches:
        print(f"No students found matching '{query}'.")
        return
        
#I love this layout and did not consider making the presentation so pretty for simple data reports,

    print(f"\nFound {len(matches)} matching student(s):")
    print("--------------------------------------------------------------------------")
    print("Name                 ID         Test1   Test2   Test3   Average  Grade")
    print("--------------------------------------------------------------------------")
    for student in matches:
        print(
            f"{student['name']:<20} {student['id']:<9} "
            f"{student['test1']:<7.2f} {student['test2']:<7.2f} {student['test3']:<7.2f} "
            f"{student['average']:<8.2f} {student['grade']}"
        )
    print("--------------------------------------------------------------------------")


def main_menu():
    students = load_records(DATA_FILE)
    if students:
        print(f"Loaded {len(students)} student record(s) from {DATA_FILE}.")
    else:
        print("No existing records found. Starting with an empty grade book.")

    while True:
        print("\nStudent Grade Calculator")
        print("1. Add new student record")
        print("2. Display all students")
        print("3. Show class statistics")
        print("4. Search student by name")
        print("5. Save records")
        print("ESC. Exit program")

        choice = input("Select an option: ").strip()
        if not choice:
            print("Please choose an option.")
            continue

        if choice.upper() == "ESC" or choice == "\x1b":
            print("Saving records and exiting...")
            save_records(DATA_FILE, students)
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            class_statistics(students)
        elif choice == "4":
            search_student(students)
        elif choice == "5":
            save_records(DATA_FILE, students)
            print(f"Saved {len(students)} record(s) to {DATA_FILE}.")
        else:
            print("Invalid selection. Please choose 1-5 or ESC.")


if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nInterrupted. Saving records before exit...")
        save_records(DATA_FILE, load_records(DATA_FILE))
        sys.exit(0)
