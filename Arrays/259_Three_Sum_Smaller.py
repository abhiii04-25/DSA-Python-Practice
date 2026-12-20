class Solution:
    def threeSumSmaller(self, nums: list[int], target: int) -> int:
        nums.sort()
        count = 0

        for i in range(len(nums) - 2):
            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total < target:
                    # Since nums is sorted, every value from left + 1 to
                    # right also forms a valid triplet with nums[i] and nums[left].
                    count += right - left
                    left += 1
                else:
                    right -= 1

        return count


# Example:
# nums = [-2, 0, 1, 3]
# target = 2
# print(Solution().threeSumSmaller(nums, target))  # 2
#
# Time Complexity: O(n^2)
# Auxiliary Space Complexity: O(1) (excluding the sorting implementation)
