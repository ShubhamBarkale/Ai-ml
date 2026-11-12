# Q11. Find the Maximum Sum of a Contiguous Subarray
numbers = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

if not numbers:
    print("Maximum subarray sum does not exist")
else:
    current_sum = numbers[0]
    maximum_sum = numbers[0]

    for number in numbers[1:]:
        current_sum = max(number, current_sum + number)
        maximum_sum = max(maximum_sum, current_sum)

    print("Maximum subarray sum:", maximum_sum)
