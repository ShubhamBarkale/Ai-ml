# Q26. Find the Longest Increasing Subsequence in an Array
numbers = [10, 9, 2, 5, 3, 7, 101, 18]

if not numbers:
    longest_subsequence = []
else:
    lengths = [1] * len(numbers)
    previous_indexes = [-1] * len(numbers)

    for index in range(len(numbers)):
        for earlier_index in range(index):
            if numbers[earlier_index] < numbers[index]:
                if lengths[earlier_index] + 1 > lengths[index]:
                    lengths[index] = lengths[earlier_index] + 1
                    previous_indexes[index] = earlier_index

    longest_index = lengths.index(max(lengths))
    longest_subsequence = []

    while longest_index != -1:
        longest_subsequence.append(numbers[longest_index])
        longest_index = previous_indexes[longest_index]

    longest_subsequence.reverse()

print("Longest increasing subsequence:", longest_subsequence)
