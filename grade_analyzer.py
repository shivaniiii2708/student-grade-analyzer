# Student Grade Analyzer

def get_valid_mark(subject_name):
    """Prompt the user until a valid mark between 0 and 100 is entered."""
    while True:
        try:
            mark = float(input(f"  Enter marks for {subject_name} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("  Invalid input. Marks must be between 0 and 100.")
        except ValueError:
            print("  Invalid input. Please enter a numeric value.")


def calculate_grade(average):
    """Determine letter grade based on average marks."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def determine_status(marks_dict, pass_mark=40):
    """Return 'Pass' only if the student passed every subject."""
    for mark in marks_dict.values():
        if mark < pass_mark:
            return "Fail"
    return "Pass"


def analyze_student(name, marks_dict):
    """Compute total, average, grade, and pass/fail status for one student."""
    total = sum(marks_dict.values())
    average = total / len(marks_dict)
    grade = calculate_grade(average)
    status = determine_status(marks_dict)

    return {
        "name": name,
        "marks": marks_dict,
        "total": total,
        "average": round(average, 2),
        "grade": grade,
        "status": status
    }


def display_report(students_data):
    """Display individual performance reports and a class summary."""
    print("\n" + "=" * 55)
    print("             STUDENT PERFORMANCE REPORT")
    print("=" * 55)

    for student in students_data:
        print(f"\nStudent Name : {student['name']}")
        print("Subject Marks:")
        for subject, mark in student["marks"].items():
            print(f"  - {subject}: {mark}")
        print(f"Total Marks  : {student['total']}")
        print(f"Average      : {student['average']}%")
        print(f"Grade        : {student['grade']}")
        print(f"Status       : {student['status']}")
        print("-" * 55)

    # Class-level summary
    class_avg = sum(s["average"] for s in students_data) / len(students_data)
    topper = max(students_data, key=lambda s: s["average"])
    passed_count = sum(1 for s in students_data if s["status"] == "Pass")

    print("\nCLASS SUMMARY")
    print(f"Total Students : {len(students_data)}")
    print(f"Passed         : {passed_count}/{len(students_data)}")
    print(f"Class Average  : {round(class_avg, 2)}%")
    print(f"Top Performer  : {topper['name']} ({topper['average']}%)")
    print("=" * 55)


def main():
    print("=== Student Grade Analyzer ===")

    # Define subjects using a list
    num_subjects = int(input("Enter the number of subjects: "))
    subjects = [input(f"Enter name of subject {i + 1}: ").strip() for i in range(num_subjects)]

    # Collect data for multiple students
    num_students = int(input("\nEnter the number of students: "))
    students_data = []

    for i in range(num_students):
        print(f"\n--- Entering details for Student {i + 1} ---")
        name = input("Student Name: ").strip()
        marks = {}
        for subject in subjects:
            marks[subject] = get_valid_mark(subject)

        report = analyze_student(name, marks)
        students_data.append(report)

    display_report(students_data)


if __name__ == "__main__":
    main()