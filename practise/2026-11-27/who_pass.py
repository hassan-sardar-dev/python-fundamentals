students = {"Ali": 45, "Sara": 78, "Ahmed": 52, "Hina": 90}
def who_pass(students):
    passed_students = {}
    for student, marks in students.items():
        if marks >= 50:
            passed_students[student] = marks
            print(f"{student} has passed with marks: {marks}")
    return passed_students
who_pass(students)