students = [ {"name": "Ali",   "marks": [80, 75, 90]},
             {"name": "Sara",  "marks": [95, 88, 92]}, 
             {"name": "Ahmed", "marks": [55, 62, 48]}, ]
for i in students:
    students_marks = i["marks"]
    total_marks = sum(students_marks)
    average_marks = total_marks / len(students_marks)
    if average_marks >= 60:
        print(f"Student: {i['name']}, Total Marks: {total_marks}, Average Marks: {average_marks:.2f} - Pass")
    else:
        print(f"Student: {i['name']}, Total Marks: {total_marks}, Average Marks: {average_marks:.2f} - Fail")
   