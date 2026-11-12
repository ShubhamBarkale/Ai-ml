# Q8. Merge Two Sorted Arrays Without sort()
first_array = [1, 3, 5, 7]
second_array = [2, 4, 6, 8]

merged = []
first_index = 0
second_index = 0

while first_index < len(first_array) and second_index < len(second_array):
    if first_array[first_index] <= second_array[second_index]:
        merged.append(first_array[first_index])
        first_index += 1
    else:
        merged.append(second_array[second_index])
        second_index += 1

while first_index < len(first_array):
    merged.append(first_array[first_index])
    first_index += 1

while second_index < len(second_array):
    merged.append(second_array[second_index])
    second_index += 1

print("Merged array:", merged)
