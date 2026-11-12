# Q10. Find the Intersection of Two Arrays, Including Duplicates
first_array = [1, 2, 2, 3, 4]
second_array = [2, 2, 2, 4, 5]

remaining_counts = {}

for number in first_array:
    remaining_counts[number] = remaining_counts.get(number, 0) + 1

intersection = []

for number in second_array:
    if remaining_counts.get(number, 0) > 0:
        intersection.append(number)
        remaining_counts[number] -= 1

print("Intersection:", intersection)
