def find_min_max(numbers):
    min = numbers[0]
    max = numbers[0]
    for n in numbers:
        if n < min:
            min = n
        elif n > max:
            max = n
    print(f'Minimum number is: {min}')
    print(f'Maximum number is: {max}')
    return min, max

num = [32, 45, 67, 89, 23, 12, 90]
find_min_max(num)