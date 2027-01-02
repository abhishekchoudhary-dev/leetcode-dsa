# Problem: Leetcode 1796 - Second largest digit in a string
# Difficulty: Easy
# Link: https://leetcode.com/problems/second-largest-digit-in-a-string/description/
# Time Complexity: O(n) 
# Space Complexity: O(1)
# Approach: Straightforward question to keep the top two values

class Solution:
    def secondHighest(self, s: str) -> int:
        first = second = -1
        for ch in s:
            if ch.isdigit():
                val = int(ch)
                if val>first:
                    second = first
                    first = val
                elif val<first and val>second:
                    second = val
        return second