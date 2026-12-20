
#Problem: Leetcode 4148- Total character score
# Difficulty: Medium
# Link: https://leetcode.com/problems/total-character-score/description/
# Time Complexity: O(n) 
# Space Complexity: O(n)
# Approach: We simple create a character map based on values in limits array give to use and then
# use each character and we basically check if freq of current character is greater than 0. if yes we increment the total
# otherwise we just skip the character and move to next character.

from collections import defaultdict
class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d=defaultdict(int)
        for i,ch in enumerate(chars):
            d[ch] = limits[i]
        total = 0
        for ch in word:
            if d[ch]>0:
                total+=1
                d[ch]-=1
        return total
