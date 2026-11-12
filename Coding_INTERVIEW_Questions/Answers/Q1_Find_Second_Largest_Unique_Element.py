# Q1. Find the Second-Largest Unique Element Without sort() or max()
numbers = [10, 20, 40, 40, 30, 20]

largest = None
second_largest = None

for number in numbers:
    if largest is None or number > largest:
        second_largest = largest
        largest = number
    elif number != largest and (second_largest is None or number > second_largest):
        second_largest = number

if second_largest is None:
    print("Second largest element does not exist")
else:
    print("Second largest element:", second_largest)
