# Q23. Find the Maximum Product of a Contiguous Subarray
numbers = [2, 3, -2, 4]

if not numbers:
    print("Maximum product does not exist")
else:
    largest_product = numbers[0]
    smallest_product = numbers[0]
    maximum_product = numbers[0]

    for number in numbers[1:]:
        if number < 0:
            largest_product, smallest_product = smallest_product, largest_product

        largest_product = max(number, largest_product * number)
        smallest_product = min(number, smallest_product * number)
        maximum_product = max(maximum_product, largest_product)

    print("Maximum subarray product:", maximum_product)
