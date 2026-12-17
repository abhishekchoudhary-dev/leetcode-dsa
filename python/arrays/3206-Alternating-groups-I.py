
# Problem: Leetcode 3206 - Alternating Groups I
# Difficulty: Easy
# Link: https://leetcode.com/problems/alternating-groups-i/description/
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: We just count altenating groups by checking if the current element is different from its previous and next element. 
# If it is, we increment the count of groups. To ensure correct check we use wraparound with the modulus indexing

class Solution:
    def numberOfAlternatingGroups(self, colors: List[int]) -> int:
        groups = 0
        n = len(colors)
        for i in range(n):
            if colors[i]!= colors[(i-1+n)%n] and colors[i]!=colors[(i+1)%n]:
                groups+=1
        return groups
        