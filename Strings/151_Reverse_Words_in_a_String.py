"""
LeetCode 151: Reverse Words in a String
https://leetcode.com/problems/reverse-words-in-a-string/

Approach: Split, Reverse and Join
Time: O(n)
Space: O(n)
"""

class Solution:
    def reverseWords(self, s):
        words = s.split()
        words.reverse()
        return " ".join(words)


if __name__ == "__main__":
    s = "the sky is blue"
    print(Solution().reverseWords(s))  # "blue is sky the"
