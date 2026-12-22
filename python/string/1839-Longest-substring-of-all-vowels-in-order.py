
# Problem: Leetcode 1839 - Longest Substring of All Vowels in Order
# Difficulty: Easy
# Link: https://leetcode.com/problems/longest-substring-of-all-vowels-in-order/description/
# Time Complexity: O(n) - as we use a sliding window
# Space Complexity: O(n) as we use a hashmap for order and counting
# Approach: We move based on sliding window with two while loops and once we start from the alphabet a
# we keep moving forward till we find alphabets which have higher ascii value as that itself ensured order and when the inner loop breaks
# then we check that character at lastest index is u and the hashmap has a size of 5 as that means that hashmap has all the vowels.
# if yes then we update our mx length and at the end we return it.

from collections import defaultdict
class Solution:
    def longestBeautifulSubstring(self, word: str) -> int:
        #hashmap based counting then
        mx = 0
        i = 0
        while i < len(word):
            d = defaultdict(int)
            if word[i] == 'a':
                j = i
                d[word[j]]+=1
                while j+1<len(word) and ord(word[j+1])>=ord(word[j]):
                    j+=1
                    d[word[j]]+=1
                if word[j]=='u' and len(d)==5:
                    mx = max(mx,j-i+1)
                i = j+1
                continue
            i+=1
        return mx
