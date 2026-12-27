
# Problem: Leetcode 4154 - Permutation difference between two strings II
# Difficulty: Medium
# Link: https://leetcode.com/problems/permutation-difference-between-two-strings-II/description/
# Time Complexity: O(n) 
# Space Complexity: O(1)
# Approach: Since we know they are anagrams we simply make hashmaps for both the strings and we add a list for each character and since 
# we have to make the mod difference of their indices and keep it minimum a large index will be closest to another large index so we can 
# keep it sequential and that would automatically give us the lowest value so we keep popping the indices
# for each character and taking the difference between them. 

class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        si = {}
        ti = {}
        for i,ch in enumerate(s):
            if ch in si:
                si[ch].append(i)
            else:
                si[ch] = [i]
        for i,ch in enumerate(t):
            if ch in ti:
                ti[ch].append(i)
            else:
                ti[ch] = [i]
        
        diff = 0
        for char,idx in si.items():
            while si[char]:
                diff+=abs(ti[char].pop()-si[char].pop())
        return diff
