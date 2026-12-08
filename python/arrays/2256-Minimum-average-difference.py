
# Problem: Leetcode 2256 - Minimum average difference
# Difficulty: Medium
# Link: https://leetcode.com/problems/minimum-average-difference/description/
# Time Complexity: O(n) 
# Space Complexity: O(1) as we simply use one data structure
# Approach: We simply have prefix sum that will give us sum of the element we have seen
# and to ensure saving time and space we actually dont need a suffix sum as we would need to revert it too
# rather we keep a total for the suffix we just subtract from the total and then accordingly the avg diff will be calculated at each step.
# so in this sense quite a straightforward question

class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        #calculate prefis and suffix
        prefix = [0]
        suffix = [0]
        total = sum(nums)
        for i in range(len(nums)):
            prefix.append(prefix[-1]+nums[i])
        #for i in range(len(nums)-1,-1,-1):
        #    suffix.append(suffix[-1]+nums[i])
        #suffix[::-1]
        mn = float('inf')
        ans = 0
        n = len(nums)
        for i in range(n):
            #avg_diff = abs(prefix[i+1]//(i+1) - (0 if n-i-1==0 else suffix[n-i-1]//(n-i-1)))
            avg_diff = abs(prefix[i+1]//(i+1) - (0 if n-i-1==0 else (total-prefix[i+1])//(n-i-1)))
            if avg_diff<mn:
                ans = i
                mn = avg_diff
        return ans