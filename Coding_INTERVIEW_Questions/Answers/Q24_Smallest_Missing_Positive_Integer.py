# Q24. Find the Smallest Missing Positive Integer
numbers = [3, 4, -1, 1]

number_set = set(numbers)
smallest_missing = 1

while smallest_missing in number_set:
    smallest_missing += 1

print("Smallest missing positive integer:", smallest_missing)
