# Q9. Rotate an Array to the Right by K Positions
numbers = [1, 2, 3, 4, 5, 6, 7]
k = 3

if numbers:
    k = k % len(numbers)
    rotated = numbers[-k:] + numbers[:-k] if k else numbers[:]
else:
    rotated = []

print("Rotated array:", rotated)
