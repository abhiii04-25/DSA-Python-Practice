"""
LeetCode 283: Move Zeroes
https://leetcode.com/problems/move-zeroes/

Approach: Two Pointers (In-place)
Time: O(n)
Space: O(1)
"""


class Solution:
    def moveZeroes(self, nums):
        position = 0

        for num in nums:
            if num != 0:
                nums[position] = num
                position += 1

        while position < len(nums):
            nums[position] = 0
            position += 1


if __name__ == "__main__":
    solution = Solution()

    nums = [0, 1, 0, 3, 12]
    solution.moveZeroes(nums)
    print(nums)  # [1, 3, 12, 0, 0]
