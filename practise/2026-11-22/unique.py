# check how many times unique numbers are repeated in the list : unique [3, 5, 8, 9] · most frequent 3 (3 times)
nums = [3, 5, 3, 8, 5, 3, 9]
for i in nums:
    count = nums.count(i)
    print(f"Number: {i} - Count: {count}")
    if count > 1:
        print(f"Number: {i} is repeated {count} times")
    else:
        print(f"Number: {i} is unique")