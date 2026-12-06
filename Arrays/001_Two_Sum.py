"""
LeetCode 1: Two Sum
https://leetcode.com/problems/two-sum/

Approach 1: Brute Force
Time: O(n^2)
Space: O(1)

Approach 2: Hash Map (Optimised)
Average Time: O(n)
Space: O(n)
"""

class Solution:
    def twoSumBruteForce(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]

    def twoSum(self, nums, target):
        seen = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in seen:
                return [seen[diff], i]
            seen[nums[i]] = i


if __name__ == "__main__":
    solution = Solution()
    print(solution.twoSumBruteForce([2, 7, 11, 15], 9))  # [0, 1]
    print(solution.twoSum([3, 2, 4], 6))                 # [1, 2]
