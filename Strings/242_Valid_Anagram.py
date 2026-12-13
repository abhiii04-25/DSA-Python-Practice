"""
LeetCode 242: Valid Anagram
https://leetcode.com/problems/valid-anagram/

Approach 1: Sorting
Time: O(n log n)
Space: O(n)

Approach 2: Frequency Count (Optimised)
Time: O(n)
Space: O(1) for a fixed character set
"""


class Solution:
    def isAnagramSorting(self, s, t):
        return sorted(s) == sorted(t)

    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        frequency = {}

        for char in s:
            frequency[char] = frequency.get(char, 0) + 1

        for char in t:
            if char not in frequency:
                return False

            frequency[char] -= 1

            if frequency[char] < 0:
                return False

        return True


if __name__ == "__main__":
    solution = Solution()
    print(solution.isAnagramSorting("anagram", "nagaram"))  # True
    print(solution.isAnagram("rat", "car"))                # False
