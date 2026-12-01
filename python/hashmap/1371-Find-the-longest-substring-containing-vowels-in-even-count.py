# Problem: Leetcode 1371 -Find the longest substring containing vowels in even count
# Difficulty: Medium
# Link: https://leetcode.com/problems/find-the-longest-substring-containing-vowels-in-even-counts/description/
# Time Complexity: O(n)
# Space Complexity: O(n) 
# Approach: This is harder problem where we need to find a way to store indexes where the vowels counts become even so that every time we find a count 
# we can check the hashmap of when that count was seen previously and find the length of the subaray and update our longest variable. 
# But to save the checkpoints its hard to see that we can give value to each vowels which dont have colliding bits 
# and we can keeping XORing the prefix and xor of two same vowels will make it cancel out and then we know if we have seen the 0 value before.
# or some other intermediate value. Seeing this observation is the hardest part.


class Solution:
    def findTheLongestSubstring(self, s: str) -> int:
        prefixXOR = 0
        char_map = [0] * 26
        char_map[ord('a')-ord('a')] = 1
        char_map[ord('e')-ord('a')] = 2 #assign e 2 to power 1
        char_map[ord('i')-ord('a')] = 4 #assign it 2 to the power 2
        char_map[ord('o')-ord('a')] = 8
        char_map[ord('u')-ord('a')] = 16
        vowels_map = {
            'a':1,
            'e':2,
            'i':4,
            'o':8,
            'u':16 #ensure bits dont clash
        }
        #mp = [-1]*32
        mp = {0:-1}
        longest = 0
        for i in range(len(s)):
            #prefixXOR ^= char_map[ord(s[i])- ord('a')]
            if s[i] in vowels_map:
                prefixXOR^=vowels_map[s[i]]
        
            if prefixXOR in mp:
                longest = max(longest, i - mp[prefixXOR])
            else:
                mp[prefixXOR] = i
            #print(mp, prefixXOR)
            #mp[prefixXOR] = i
            #if mp[prefixXOR] == -1 and prefixXOR!=0:
            #    mp[prefixXOR] = i
            #longest = max(longest, i - mp[prefixXOR])
        return longest
