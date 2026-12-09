
# Problem: Leetcode 4131 - Decrypt the message
# Difficulty: Medium
# Link: https://leetcode.com/problems/decrypt-the-message/description/
# Time Complexity: O(n) 
# Space Complexity: O(n)
# Approach: We simply split and calculate the shifting token and we shift each character by the shift value
# and append it to the answer and return the answer

class Solution:
    def decryptMessage(self, s: str) -> str:
        ans = []
        words = s.split(" ")
        for word in words:
            token,shift = word.split('#')
            shift = int(shift)
            shift%=26
            temp = []
            for char in token:
                val = chr(ord('a') + (ord(char)-ord('a') - shift) % 26)
                temp.append(val)

            ans.append(''.join(temp))
        return ' '.join(ans)