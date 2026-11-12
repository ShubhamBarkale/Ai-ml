# Q15. Find the Kth Largest Element in an Unsorted Array
numbers = [3, 2, 1, 5, 6, 4]
k = 2

if 1 <= k <= len(numbers):
    ordered_numbers = sorted(numbers, reverse=True)
    print("Kth largest element:", ordered_numbers[k - 1])
else:
    print("K is outside the valid range")
