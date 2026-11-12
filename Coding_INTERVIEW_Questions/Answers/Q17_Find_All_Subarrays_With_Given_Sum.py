# Q17. Find All Subarrays Whose Sum Equals a Target
numbers = [1, 2, 3, -2, 5]
target = 5

matching_subarrays = []

for start in range(len(numbers)):
    current_sum = 0

    for end in range(start, len(numbers)):
        current_sum += numbers[end]
        if current_sum == target:
            matching_subarrays.append(numbers[start:end + 1])

print("Matching subarrays:", matching_subarrays)
