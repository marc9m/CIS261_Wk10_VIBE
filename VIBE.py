#Marcello Martinez
#CIS261
#WK10 VIBE Coding

FILENAME = "student_grades.txt"
ESC = "\x1b"


def is_escape(text):
    """Return True if the text is the Escape key or the word ESC."""
    return ESC in text or text.strip().upper() == "ESC"


def calculate_average(test1, test2, test3):
    """Return the average of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


def load_students():
    """Load student records from the file. Returns a list of dictionaries."""
    students = []
    try:
        with open(FILENAME, "r") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if line == "":
                    continue
                parts = line.split("|")
                if len(parts) != 7:
                    print(f"Warning: Skipping line {line_number} (wrong number of fields).")
                    continue
                try:
                    student = {
                        "name": parts[0],
                        "id": parts[1],
                        "test1": float(parts[2]),
                        "test2": float(parts[3]),
                        "test3": float(parts[4]),
                        "average": float(parts[5]),
                        "grade": parts[6],
                    }
                    students.append(student)
                except ValueError:
                    print(f"Warning: Skipping line {line_number} (invalid number).")
        print(f"Loaded {len(students)} student record(s) from {FILENAME}.")
    except FileNotFoundError:
        print(f"No existing file named {FILENAME} found. Starting with an empty list.")
    except IOError as error:
        print(f"Error reading file: {error}")
    return students


def save_students(students):
    """Save all student records to the file. Returns True if successful."""
    try:
        with open(FILENAME, "w") as file:
            for s in students:
                line = (f"{s['name']}|{s['id']}|{s['test1']:.2f}|{s['test2']:.2f}|"
                        f"{s['test3']:.2f}|{s['average']:.2f}|{s['grade']}\n")
                file.write(line)
        print(f"Saved {len(students)} student record(s) to {FILENAME}.")
        return True
    except IOError as error:
        print(f"Error saving file: {error}")
        return False


def get_score(prompt):
    """Prompt until the user enters a valid score from 0 to 100.
    Returns the score, or None if the user chose to escape."""
    while True:
        entry = input(prompt).strip()
        if is_escape(entry):
            return None
        try:
            score = float(entry)
            if 0 <= score <= 100:
                return score
            print("Error: Score must be between 0 and 100.")
        except ValueError:
            print("Error: Please enter a valid number.")


def add_student(students):
    """Add one or more students. Returns False if the user chose to escape."""
    while True:
        print("\n--- Add New Student (type ESC or press Escape, then Enter, to save and exit) ---")

        name = input("Enter student name: ").strip()
        if is_escape(name):
            return False
        if name == "" or "|" in name:
            print("Error: Name cannot be empty or contain the '|' character.")
            continue

        student_id = input("Enter student ID: ").strip()
        if is_escape(student_id):
            return False
        if student_id == "" or "|" in student_id:
            print("Error: ID cannot be empty or contain the '|' character.")
            continue

        test1 = get_score("Enter Test 1 score: ")
        if test1 is None:
            return False
        test2 = get_score("Enter Test 2 score: ")
        if test2 is None:
            return False
        test3 = get_score("Enter Test 3 score: ")
        if test3 is None:
            return False

        average = calculate_average(test1, test2, test3)
        grade = calculate_grade(average)

        student = {
            "name": name,
            "id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": grade,
        }
        students.append(student)
        print(f"Student added: {name} - Average: {average:.2f}, Grade: {grade}")

        again = input("Add another student? (y/n): ").strip().lower()
        if is_escape(again):
            return False
        if again != "y":
            return True


def print_table(student_list):
    """Print a list of students in a formatted table."""
    print(f"\n{'Name':<20}{'ID':<12}{'Test 1':>8}{'Test 2':>8}{'Test 3':>8}{'Average':>9}{'Grade':>7}")
    print("-" * 72)
    for s in student_list:
        print(f"{s['name']:<20}{s['id']:<12}{s['test1']:>8.2f}{s['test2']:>8.2f}"
              f"{s['test3']:>8.2f}{s['average']:>9.2f}{s['grade']:>7}")


def display_students(students):
    """Display all students in a table."""
    if len(students) == 0:
        print("\nNo student records to display.")
        return
    print_table(students)


def show_statistics(students):
    """Display highest, lowest, and overall class average."""
    if len(students) == 0:
        print("\nNo student records available for statistics.")
        return

    highest = students[0]
    lowest = students[0]
    total = 0.0
    for s in students:
        if s["average"] > highest["average"]:
            highest = s
        if s["average"] < lowest["average"]:
            lowest = s
        total += s["average"]
    class_average = total / len(students)

    print("\n--- Class Statistics ---")
    print(f"Number of students: {len(students)}")
    print(f"Highest average:    {highest['average']:.2f} ({highest['name']})")
    print(f"Lowest average:     {lowest['average']:.2f} ({lowest['name']})")
    print(f"Class average:      {class_average:.2f}")


def search_students(students):
    """Search for students by name (case-insensitive, partial match).
    Returns False if the user chose to escape, otherwise True."""
    if len(students) == 0:
        print("\nNo student records to search.")
        return True

    search_name = input("\nEnter name to search for (or ESC to save and exit): ").strip()
    if is_escape(search_name):
        return False

    search_name = search_name.lower()
    if search_name == "":
        print("Error: Please enter a name to search.")
        return True

    matches = []
    for s in students:
        if search_name in s["name"].lower():
            matches.append(s)

    if len(matches) == 0:
        print("No students found matching that name.")
    else:
        print(f"\nFound {len(matches)} matching student(s):")
        print_table(matches)
    return True


def display_menu():
    """Display the main menu."""
    print("\n===== Student Grade Calculator =====")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search students by name")
    print("4. View class statistics")
    print("5. Save and exit")
    print("(Type ESC or press Escape, then Enter, at any prompt to save and exit)")


def main():
    students = load_students()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if is_escape(choice) or choice == "5":
            save_students(students)
            print("Goodbye!")
            break
        elif choice == "1":
            keep_going = add_student(students)
            if not keep_going:
                save_students(students)
                print("Goodbye!")
                break
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            keep_going = search_students(students)
            if not keep_going:
                save_students(students)
                print("Goodbye!")
                break
        elif choice == "4":
            show_statistics(students)
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


main()