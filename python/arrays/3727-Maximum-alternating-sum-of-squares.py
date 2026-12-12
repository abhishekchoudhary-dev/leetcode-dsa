
# Problem: Leetcode 3727 - Maximum alternating sum of squares
# Difficulty: Medium
# Link: https://leetcode.com/problems/maximum-alternating-sum-of-squares/description/
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: We simply understand that we have to put minimal numbers (mangnitude wise by ignoring the sign) on the minus positons
# so we sort the array and we pick up the smaller half for minus positions and the bigger half for the plus positions


class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        #just put smaller magnituede on odd positions
        nums = [abs(num) for num in nums]
        nums.sort()
        left = 0
        right = len(nums)-1
        move = 0
        ans = 0
        while left<=right:
            if move%2==0:
                ans+=nums[right]**2
                right-=1
            else:
                ans-=nums[left]**2
                left+=1
            move+=1
        return ans
