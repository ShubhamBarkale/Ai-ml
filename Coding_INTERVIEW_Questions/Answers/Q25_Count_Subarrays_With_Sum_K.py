# Q25. Count the Number of Subarrays Whose Sum Equals K
numbers = [1, 1, 1]
k = 2

prefix_counts = {0: 1}
prefix_sum = 0
subarray_count = 0

for number in numbers:
    prefix_sum += number
    subarray_count += prefix_counts.get(prefix_sum - k, 0)
    prefix_counts[prefix_sum] = prefix_counts.get(prefix_sum, 0) + 1

print("Number of subarrays:", subarray_count)
