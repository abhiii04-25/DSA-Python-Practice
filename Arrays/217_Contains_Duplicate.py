"""
LeetCode 217: Contains Duplicate
https://leetcode.com/problems/contains-duplicate/

Approach: Set (Hashing)
Time: O(n) average
Space: O(n)
"""

class Solution:
    def containsDuplicate(self, nums):
        return len(nums) != len(set(nums))


if __name__ == "__main__":
    nums = [1, 2, 3, 1]
    print(Solution().containsDuplicate(nums))  # True
