# Q21. Find the Trapped Rainwater Between Elevation Bars
heights = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]

left = 0
right = len(heights) - 1
left_maximum = 0
right_maximum = 0
water = 0

while left < right:
    if heights[left] <= heights[right]:
        if heights[left] >= left_maximum:
            left_maximum = heights[left]
        else:
            water += left_maximum - heights[left]
        left += 1
    else:
        if heights[right] >= right_maximum:
            right_maximum = heights[right]
        else:
            water += right_maximum - heights[right]
        right -= 1

print("Trapped rainwater:", water)
