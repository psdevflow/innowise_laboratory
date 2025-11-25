students = []


def add_student():
    name = input("Enter student name: ")

    for student in students:
        if student["name"] == name:
            print(f"Student '{name}' already exists.")
            return

    students.append({"name": name, "grades": []})


def add_grades():
    name = input("Enter student name: ")

    found_student = None
    for student in students:
        if student["name"] == name:
            found_student = student
            break

    if found_student:
        while True:
            grade_input = input("Enter a grade (or 'done' to finish): ")

            if grade_input.lower() == 'done':
                break

            try:
                grade = int(grade_input)
                found_student["grades"].append(grade)
            except ValueError:
                print("Invalid input. Please enter a number.")
    else:
        print(f"Student '{name}' not found.")


def show_report():
    if len(students) == 0:
        print("No students in the system.")
        return

    print("--- Student Report ---")

    max_avg = None
    min_avg = None
    total = 0
    count = 0

    for student in students:
        if len(student["grades"]) == 0:
            print(f"{student['name']}'s average grade is N/A.")
        else:
            try:
                avg = sum(student["grades"]) / len(student["grades"])
                print(f"{student['name']}'s average grade is {avg:.1f}.")

                total += avg
                count += 1

                if max_avg is None or avg > max_avg:
                    max_avg = avg
                if min_avg is None or avg < min_avg:
                    min_avg = avg
            except ZeroDivisionError:
                print(f"{student['name']}'s average grade is N/A.")

    if count > 0:
        print("-" * 27)
        print(f"Max Average: {max_avg:.1f}")
        print(f"Min Average: {min_avg:.1f}")
        print(f"Overall Average: {total / count:.1f}")
    else:
        print("No grades available.")


def find_top_performer():
    students_with_grades = [s for s in students if len(s["grades"]) > 0]

    if len(students_with_grades) == 0:
        print("No students added or no grades added.")
    else:
        top = max(students_with_grades, key=lambda s: sum(s["grades"]) / len(s["grades"]))
        top_avg = sum(top["grades"]) / len(top["grades"])
        print(f"The student with the highest average is {top['name']} with a grade of {top_avg:.1f}.")


while True:
    try:
        print("--- Student Grade Analyzer ---")
        print("1. Add a new student")
        print("2. Add grades for a student")
        print("3. Generate a full report")
        print("4. Find the top student")
        print("5. Exit program")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            add_grades()
        elif choice == "3":
            show_report()
        elif choice == "4":
            find_top_performer()
        elif choice == "5":
            print("Exiting program.")
            break

    except:
        print("An error occurred. Please try again.")