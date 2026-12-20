
# Problem: Leetcode 4149 - Sum of subarray extremum rations III
# Difficulty: Medium
# Link: https://leetcode.com/problems/sum-of-subarray-extremum-ratios-iii/description/
# Time Complexity: O(n) 
# Space Complexity: O(1)
# Approach: This is tricky question where it looks tough but we just need to see that the momment a subarray has a mismatch between mn and mx then
# the the contribution it will make will be 0. So we basically caclulate runs of subarray with same element and take its contribution to the total
# by the formula n*(n+1)/2 as all subarrays in this run will contribute 1 to the total. THen we just reset run to 1
# after finishing the loop is run is still greater than 0 we just take contirbution of this element also to the total.

class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        run = 1
        total = 0
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                run+=1
            else:
                total+=run*(run+1)//2
                run=1
        if run:
            total+= run*(run+1)//2
        return total