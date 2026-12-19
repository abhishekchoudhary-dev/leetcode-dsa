# Problem: Leetcode 1961 - Check if String Is a Prefix of Array
# Difficulty: Easy
# Link: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/description/
# Time Complexity: O(n) - as we iterate through the array
# Space Complexity: O(n) as we use our extra list to store
# Approach: Since lengths has to be equals ofcourse we keep adding word to our test list and keep a track of total length
# the moment the length of total words in our list is equal to the length of s we check if the joined string is equal to s or not. 
# If yes we return True else False

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ans = []
        l = 0
        for word in words:
            ans.append(word)
            l+=len(word)
            if l == len(s):
                if ''.join(ans)==s:
                    return True
                else:
                    return False
        return False