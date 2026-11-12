# Q22. Find the Median of Two Sorted Arrays in O(log(m+n)) Time
first_array = [1, 3]
second_array = [2]

if len(first_array) > len(second_array):
    first_array, second_array = second_array, first_array

first_length = len(first_array)
second_length = len(second_array)
left = 0
right = first_length
median = None

while left <= right:
    first_cut = (left + right) // 2
    second_cut = (first_length + second_length + 1) // 2 - first_cut

    first_left = float("-inf") if first_cut == 0 else first_array[first_cut - 1]
    first_right = float("inf") if first_cut == first_length else first_array[first_cut]
    second_left = float("-inf") if second_cut == 0 else second_array[second_cut - 1]
    second_right = float("inf") if second_cut == second_length else second_array[second_cut]

    if first_left <= second_right and second_left <= first_right:
        if (first_length + second_length) % 2:
            median = max(first_left, second_left)
        else:
            median = (max(first_left, second_left) + min(first_right, second_right)) / 2
        break
    elif first_left > second_right:
        right = first_cut - 1
    else:
        left = first_cut + 1

if first_length + second_length == 0:
    print("Median does not exist for two empty arrays")
else:
    print("Median:", median)
