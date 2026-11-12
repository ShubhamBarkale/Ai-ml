# Q19. Search for an Element in a Rotated Sorted Array
numbers = [4, 5, 6, 7, 0, 1, 2]
target = 0

left = 0
right = len(numbers) - 1
found_index = -1

while left <= right:
    middle = (left + right) // 2

    if numbers[middle] == target:
        found_index = middle
        break

    if numbers[left] <= numbers[middle]:
        if numbers[left] <= target < numbers[middle]:
            right = middle - 1
        else:
            left = middle + 1
    else:
        if numbers[middle] < target <= numbers[right]:
            left = middle + 1
        else:
            right = middle - 1

print("Target index:", found_index)
