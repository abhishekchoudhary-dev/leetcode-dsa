# Problem: Leetcode 3738-  Longest non-decreasing subarray after replacing at most one element
# Difficulty: Medium
# Link: https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/description/
# Time Complexity: O(n) as we traverse the array twice
# Space Complexity: O(n) as we will have two arrays L and R
# Approach: We make two arrays L and R to store the length of the longest non-decreasing subarray ending at each index from left and right respectively. 
# Then for each index, we consider three cases: only the left part, only the right part, and both parts combined (if they can be merged).
# and in a loop we keep updating our ans variable for each of the possibilities together at one time.

from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        #track from both left and right ends
        L = [1]*len(nums)
        R = [1]*len(nums)
        for i in range(1,len(nums)):
            if nums[i]>=nums[i-1]:
                L[i] = L[i-1]+1
        for i in range(len(nums)-2,-1,-1):
            if nums[i] <= nums[i+1]:
                R[i] = R[i+1]+1
        print(L,R)
        ans = 1
        for i in range(len(nums)):
            if i>0:
                ans = max(ans,L[i-1]+1)
            if i<len(nums)-1:
                ans = max(ans,R[i+1]+1)
            #else we bridge
            if i>0 and i<len(nums)-1 and nums[i-1]<=nums[i+1]:
                ans = max(ans,L[i-1]+1+R[i+1])
        return ans


        '''
        dp = [0]*len(nums)
        dp[0]=1
        run = 1
        skip=1
        for i in range(1,len(nums)):
            if nums[i]>=nums[i-1]:
                run+=1
                dp[i] = max(dp[i-1],run)
            else:
                if skip:
                    dp[i] = dp[i-1]+1
                    run+=1
                    nums[i]=nums[i-1]
                    skip = 0
                else:
                    dp[i] = dp[i-1]
                    skip=1
                    run=1
               
            
        return max(dp)
        '''
        
        
            