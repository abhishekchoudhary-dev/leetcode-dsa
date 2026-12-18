# Problem: Leetcode 3304 - Find the Kth Character in String Game I
# Difficulty: Medium
# Link: https://leetcode.com/problems/find-the-kth-character-in-string-game-i/description/
# Time Complexity: O(n)
# Space Complexity: O(n) 
# Approach: We just do the simulation and keep adding the next character on every iteration and then find the kth element

class Solution:
    def kthCharacter(self, k: int) -> str:
        word = ['a']
        while len(word)<k:
            temp = []
            for char in word:
                new_char = chr(ord('a') + (ord(char) - ord('a')+1)%26)
                temp.append(new_char)
            word.extend(temp)
        return word[k-1]