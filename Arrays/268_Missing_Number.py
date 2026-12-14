"""
LeetCode 268: Missing Number
https://leetcode.com/problems/missing-number/

Approach: Expected Sum - Actual Sum
Time: O(n)
Space: O(1)
"""

class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        expected_sum = n * (n + 1) // 2
        actual_sum = sum(nums)
        return expected_sum - actual_sum


if __name__ == "__main__":
    nums = [3, 0, 1]
    print(Solution().missingNumber(nums))  # 2
