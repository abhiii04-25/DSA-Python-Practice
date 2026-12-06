"""
LeetCode 83: Remove Duplicates from Sorted List
https://leetcode.com/problems/remove-duplicates-from-sorted-list/

Time: O(n)
Space: O(1)
"""

# Definition for singly-linked list.
# LeetCode provides this class when submitting:
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def deleteDuplicates(self, head):
        current = head

        while current and current.next:
            if current.val == current.next.val:
                # Skip the duplicate node.
                current.next = current.next.next
            else:
                # Move to the next distinct node.
                current = current.next

        return head
