


SUBJECTS = [
    "Python",
    "Mathematics",
    "Science",
    "English",
    "Computer Science"
]

PASS_MARK = 35



def get_student_details():
    student_name = input("\nEnter student name: ")

    marks = {}

    for subject in SUBJECTS:
        while True:
            try:
                score = int(input(f"Enter {subject} marks: "))

                if 0 <= score <= 100:
                    marks[subject] = score
                    break
                else:
                    print("Marks must be between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    return student_name, marks



def calculate_total(marks):
    return sum(marks.values())



def calculate_average(total, subjects):
    return total / subjects



def calculate_grade(average):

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



def check_result(marks):

    for score in marks.values():
        if score < PASS_MARK:
            return "FAIL"

    return "PASS"


def display_report(student_name, marks):

    total = calculate_total(marks)
    average = calculate_average(total, len(marks))
    grade = calculate_grade(average)
    result = check_result(marks)

    print("\n========================================")
    print("             STUDENT REPORT")
    print("========================================")

    print("Student Name:", student_name)

    print("\nSubject-wise Marks:")

    for subject, score in marks.items():
        print(f"{subject}: {score}")

    print("\n----------------------------------------")
    print("Total Marks:", total, "/", len(marks) * 100)
    print("Average Marks:", round(average, 2), "%")
    print("Grade:", grade)
    print("Result:", result)
    print("========================================")



def main():

    print("========================================")
    print("         STUDENT GRADE ANALYZER")
    print("========================================")

    
    students = []

    while True:

        student_name, marks = get_student_details()

        
        student = {
            "name": student_name,
            "marks": marks
        }

        students.append(student)

        display_report(student_name, marks)

        choice = input("\nDo you want to add another student? (yes/no): ")

        if choice.lower() != "yes":
            break

    
    print("\n========================================")
    print("             CLASS SUMMARY")
    print("========================================")

    print("Total Students:", len(students))

    for student in students:
        print(
            student["name"],
            "-",
            calculate_grade(
                calculate_average(
                    calculate_total(student["marks"]),
                    len(student["marks"])
                )
            )
        )

    print("\nThank you for using Student Grade Analyzer!")


if __name__ == "__main__":
    main()
