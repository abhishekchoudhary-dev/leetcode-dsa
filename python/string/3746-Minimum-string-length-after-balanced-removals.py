# Problem: Leetcode 3746 - Minimum string length after balanced removals
# Difficulty: Medium
# Link: https://leetcode.com/problems/minimum-string-length-after-balanced-removals/description/
# Time Complexity: O(n)
# Space Complexity: O(1) as no extra space used
# Approach: We need observation that if any longer substring can be removed then any shorter part of that substring can also be removed
# so instead of trying to remove the substring and checking if concatenated parts can also be removed we imagine that the parts separately can
# already be removed across a character or characters which cannot be removed. So we just maintain a balance between a and b
# with a = 1 and b= -1. At the end we just return the absolute value of bal variable


class Solution:
    def minLengthAfterRemovals(self, s: str) -> int:
        bal = 0
        longest = 0
        total = 0
        for i,ch in enumerate(s):
            if ch=='a':
                bal+=1
            else:
                bal-=1
        return abs(bal)
        '''
            if bal in d:
                longest = max(longest,i-d[bal])
                del d[bal]
            else:
                total+=longest
                longest = 0
                d[bal] = i
        print(d)
        #print(longest)
        return len(s) - total
        '''
        