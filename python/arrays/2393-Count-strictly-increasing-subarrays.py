# Problem: Leetcode 2363 - Count strictly increasing subarrays
# Difficulty: Medium
# Link: https://leetcode.com/problems/count-strictly-increasing-subarrays/description/
# Time Complexity: O(n)
# Space Complexity: O(n)
# Approach: We count a run of increasing elements as all subarrays within that run which is given by n*(n+1)//2
# will basically satisfy the criteria of strictly increasing subarrays. THen we reset run to one once we take this total into our
# total variable when the run breaks. after the loop we check if run is greater than 1 then we collect the remaining subarrays.

class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        total = 0
        run = 1
        for i in range(1,len(nums)):
            if nums[i] >nums[i-1]:
                run+=1
            else:
                total += (run * (run+1))//2
                run = 1
        #collect the remaining ones
        if run>=1:
            total += (run * (run+1))//2
        return total