# Problem: Leetcode 1003 - Check if word is valid after substitutions
# Difficulty: Medium
# Link: https://leetcode.com/problems/check-if-word-is-valid-after-substitution/description/
# Time Complexity: O(n)
# Space Complexity: O(n) due to stack
# Approach: we iterate through the strign and since string can be made only with one type of move
# which is to insert abc, we keep a stack and every time we find 'abc' we pop it from the stack
# then at the end we check if length of stack is 0. if yes we return true

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in range(len(s)):
            if len(stack)>=2 and s[i]=='c' and stack[-1] == 'b' and stack[-2]=='a':
                #pop both
                stack.pop()
                stack.pop()
            else:
                stack.append(s[i])
        return len(stack)==0
        