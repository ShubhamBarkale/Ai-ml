# Q5. Find All Duplicate Elements Without Nested Loops
numbers = [4, 3, 2, 7, 8, 2, 3, 1]

seen = set()
duplicates = set()
duplicate_values = []

for number in numbers:
    if number in seen:
        if number not in duplicates:
            duplicates.add(number)
            duplicate_values.append(number)
    else:
        seen.add(number)

print("Duplicates:", duplicate_values)
