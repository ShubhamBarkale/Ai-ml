# Q4. Find the Missing Number from 1 to N
numbers = [1, 2, 4, 5]
n = 5

expected_sum = n * (n + 1) // 2
actual_sum = sum(numbers)

print("Missing number:", expected_sum - actual_sum)
