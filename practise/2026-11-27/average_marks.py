def average_marks(marks):
    total = sum(marks)
    average = total / len(marks)
    if not marks:
        print('provide the marks to check ')
        return 0
    print(f'The average marks are: {average}')
    return average
average = average_marks([85, 90, 78, 92, 88])