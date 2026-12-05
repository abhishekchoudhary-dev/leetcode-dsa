
# Problem: Leetcode 3561- Resulting string after adjacent removals
# Difficulty: Medium
# Link: https://leetcode.com/problems/resulting-string-after-adjacent-removals/description/
# Time Complexity: O(n)
# Space Complexity: O(n) due to stack(deque) usage
# Approach: Simple stack problem where we pop if current matchign with previous in stack as per condition of being adjacent 
# of we just append to the stack and keep moving. At the end we collect elements from the stack.


class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and abs(ord(ch)-ord(stack[-1]))%24==1:
                stack.pop()
            else:
                stack.append(ch)
        
        return ''.join(stack)