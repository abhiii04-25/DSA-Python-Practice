class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()

        # Start with the sum of the first three numbers as the initial closest.
        closest = nums[0] + nums[1] + nums[2]

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if abs(total - target) < abs(closest - target):
                    closest = total

                if total < target:
                    left += 1
                else:
                    right -= 1

        return closest


# Example:
# nums = [-1, 2, 1, -4]
# target = 1
# print(Solution().threeSumClosest(nums, target))  # 2
#
# Time Complexity: O(n^2)
# Auxiliary Space Complexity: O(1) (excluding the sorting implementation)
