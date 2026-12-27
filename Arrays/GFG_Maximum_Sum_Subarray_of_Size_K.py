"""
GeeksforGeeks: Maximum Sum Subarray of Size K
Problem: https://www.geeksforgeeks.org/problems/max-sum-subarray-of-size-k5313/1

Pattern: Fixed-Size Sliding Window
Time Complexity: O(n)
Space Complexity: O(1)
"""

class Solution:
    def maxSubarraySum(self, arr, k):
        # Calculate the sum of the first window.
        window_sum = sum(arr[:k])
        max_sum = window_sum

        # Slide the window one position at a time.
        for i in range(k, len(arr)):
            window_sum += arr[i] - arr[i - k]
            max_sum = max(max_sum, window_sum)

        return max_sum


# Local test
if __name__ == "__main__":
    arr = [2, 1, 5, 1, 3, 2]
    k = 3
    print(Solution().maxSubarraySum(arr, k))  # 9
