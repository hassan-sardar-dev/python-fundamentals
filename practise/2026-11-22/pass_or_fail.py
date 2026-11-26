marks = [78, 45, 92, 33, 67, 88]
pass_marks = 0
for i in marks:
    if i >= 40:
        print(f"Mark: {i} - Pass")
        pass_marks += 1

    else:
        print(f"Mark: {i} - Fail")
print(f"Total Pass Marks: {pass_marks}")