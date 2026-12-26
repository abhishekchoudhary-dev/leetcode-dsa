# Problem: Leetcode 3842 - Toggle light bulbs
# Difficulty: Easy
# Link: https://leetcode.com/problems/toggle-light-bulbs/description/
# Time Complexity: O(n) 
# Space Complexity: O(n) for the new array
# Approach: We basically make a freq array where each bulb is represendted by its index
# and then i keep toggling that index as we iterate. then at the end i collect the on bulbds


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        ans=[0]*101
        for bulb in bulbs:
           ans[bulb]^=1
        res=[]
        for i in range(len(ans)):
           if ans[i]:
               res.append(i)
        return sorted(res)