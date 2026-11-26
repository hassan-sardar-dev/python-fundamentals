students = {"Ali": 85, "Sara": 92, "Ahmed": 76, "Hina": 58, "Bilal": 64}
for student, marks in students.items():
    if marks >= 80:
        print(f"{student} - A")
    elif marks >= 70 and marks <= 79:
        print(f"{student}- B")
    elif marks >= 60 and marks <= 69:
        print(f"{student} - C")
    else:
        print(f"{student} - F")

average_marks = sum(students.values()) / len(students)
print(f"Average Marks: {average_marks:.2f}")