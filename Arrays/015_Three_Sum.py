class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        """
        Return all unique triplets whose sum is zero.

        Approach: sort + fix one number + two pointers.
        Time: O(n^2)
        Auxiliary space: O(1), excluding sorting and output.
        """
        nums.sort()
        result = []

        for i in range(len(nums) - 2):
            # Skip duplicate first elements.
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left = i + 1
            right = len(nums) - 1

            while left < right:
                total = nums[i] + nums[left] + nums[right]

                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # Skip duplicate values to keep triplets unique.
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total < 0:
                    # The sum is too small, so move left to a larger value.
                    left += 1

                else:
                    # The sum is too large, so move right to a smaller value.
                    right -= 1

        return result


if __name__ == "__main__":
    nums = [-1, 0, 1, 2, -1, -4]
    print(Solution().threeSum(nums))  # [[-1, -1, 2], [-1, 0, 1]]
