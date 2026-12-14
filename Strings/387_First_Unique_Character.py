"""
LeetCode 387: First Unique Character in a String
https://leetcode.com/problems/first-unique-character-in-a-string/

Approach: Frequency Count
Time: O(n)
Space: O(1) for lowercase English letters
"""

class Solution:
    def firstUniqChar(self, s):
        frequency = {}

        for char in s:
            frequency[char] = frequency.get(char, 0) + 1

        for index, char in enumerate(s):
            if frequency[char] == 1:
                return index

        return -1


if __name__ == "__main__":
    s = "leetcode"
    print(Solution().firstUniqChar(s))  # 0
