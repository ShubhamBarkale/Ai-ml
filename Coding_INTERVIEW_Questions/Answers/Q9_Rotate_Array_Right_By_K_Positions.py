# Q9. Rotate an Array to the Right by K Positions
class Solution:
    def rotate(self, nums, k):
        n = len(nums)
        k = k % n

        self.reverse(nums, 0, n - 1)
        self.reverse(nums, 0, k - 1)
        self.reverse(nums, k, n - 1)

    def reverse(self, nums, start, end):
        while start < end:
            temp = nums[start]
            nums[start] = nums[end]
            nums[end] = temp

            start += 1
            end -= 1


nums = [1, 4, 2, 3, 7, 5, 8, 9, 44, 6]
k = 3

obj = Solution()
obj.rotate(nums, k)

print(nums)