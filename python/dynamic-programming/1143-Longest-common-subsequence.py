# Problem: Leetcode 1143 - Longest common subsequence
# Difficulty: Medium
# Link: https://leetcode.com/problems/longest-common-subsequence/description/
# Time Complexity: O(m*n) where m and n are lengths of the strings
# Space Complexity: O(m*n) for the DP table
# Approach: We use dynamic programming to build a 2D table where each cell (i,j) represents the length of the common subsequence between 
# the first i characters of text1 and the first j characters of text2. When we find character to be same we extend the subsequence by 1 but to keep subsequence alive
# we take the max of the previous states to carry forward the subsequence length. We also keep track of the longest subsequence seen so far and return that at the end.


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0]*len(text1) for _ in range(len(text2))]
        #base case
        longest = 0
        if text1[0]==text2[0]:
            dp[0][0] = 1
            longest = 1
        for i in range(1,len(text1)):
            if text1[i]==text2[0]:
                dp[0][i] = 1
                longest = 1
            else:
                dp[0][i] = dp[0][i-1]
        for i in range(1,len(text2)):
            if text2[i]==text1[0]:
                dp[i][0] = 1
                longest = 1
            else:
                dp[i][0] = dp[i-1][0]
        for i in range(1,len(text2)):
            for j in range(1,len(text1)):
                if text2[i]==text1[j]:
                    dp[i][j] = dp[i-1][j-1] + 1
                    #extend the subsequence
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1],dp[i-1][j-1]) #just carry forward 
                longest = max(longest,dp[i][j])
        return longest