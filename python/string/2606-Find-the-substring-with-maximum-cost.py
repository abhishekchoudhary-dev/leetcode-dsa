
#Problem: Leetcode 2606 - Find the substring with maximum cost
# Difficulty: Medium
# Link: https://leetcode.com/problems/find-the-substring-with-maximum-cost/description/
# Time Complexity: O(n) as we construct prefix array
# Space Complexity: O(n) as we use a hashmap
# Approach: This question is nothing but kadane algorithm for max substring with extra additional of values in a hashmap
# so for quick look up we save the values in hashmap and then perform kadane algorithm.


from collections import defaultdict
class Solution:
    def maximumCostSubstring(self, s: str, chars: str, vals: list[int]) -> int:
        mx = 0
        curr=0
        best = 0
        d = {}
        for i,ch in enumerate(chars):
            d[ch]=vals[i]
        for ch in s:
            val = 0
            if ch in d:
                val = d[ch]
            else:
                val = ord(ch)-ord('a')+1
            curr = max(val,curr+val)
            best = max(best,curr)
        return best
