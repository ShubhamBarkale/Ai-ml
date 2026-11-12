# Q20. Find the Longest Consecutive Sequence in an Unsorted Array
numbers = [100, 4, 200, 1, 3, 2]

number_set = set(numbers)
longest_length = 0

for number in number_set:
    if number - 1 not in number_set:
        current_number = number
        current_length = 1

        while current_number + 1 in number_set:
            current_number += 1
            current_length += 1

        longest_length = max(longest_length, current_length)

print("Longest consecutive sequence length:", longest_length)
