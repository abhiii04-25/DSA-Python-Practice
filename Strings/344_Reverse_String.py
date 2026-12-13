"""
LeetCode 344: Reverse String
https://leetcode.com/problems/reverse-string/

Approach: Two Pointers (In-place)
Time: O(n)
Space: O(1)
"""


class Solution:
    def reverseString(self, s):
        left = 0
        right = len(s) - 1

        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1


if __name__ == "__main__":
    solution = Solution()

    chars = ["h", "e", "l", "l", "o"]
    solution.reverseString(chars)
    print(chars)  # ['o', 'l', 'l', 'e', 'h']
