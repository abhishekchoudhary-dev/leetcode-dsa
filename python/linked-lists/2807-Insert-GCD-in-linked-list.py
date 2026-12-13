
# Problem: Leetcode 2807 - Insert GCD in linked lists
# Difficulty: Medium
# Link: https://leetcode.com/problems/insert-gcd-in-linked-list/description/
# Time Complexity: O(n) as we do simple insertion
# Space Complexity: O(n//2) as we make half new nodes
# Approach: We basically see tht we need to do simple insertion in linked list which is easy
# so we traverse the nodes and for each pair we calculate their gcd with our helper function
# and add it between the nodes.


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional
class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def gcd(a,b):
            if b==0:
                return a
            return gcd(b,a%b)
        
        current = head
        while current and current.next:
            val = gcd(current.val,current.next.val)
            new_node = ListNode(val, current.next)
            current.next = new_node
            current = current.next.next
        return head
