# Problem: Leetcode 2461 - Maximum sum of distinct subarrays with length k
# Difficulty: Medium
# Link: https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/description/
# Time Complexity: O(n) + O(n) = O(n)
# Space Complexity: O(n) is basically for prefix sum
# Approach: We count the unique characters with a hashmap. Once during the loop once the window is k length we remove the leftmose i-kth element
# freq from hashmap and if it decreased to zero we remove the key. Then if we can check with len(d)==k
# meaning that the total of distinct elements is the required k and at that point we basically use the prefix sum 
# we are holding to calculate the max sum and update it.


from collections import defaultdict
class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        d = defaultdict(int)
        prefix = [0] * (len(nums)+1)
        mx_sum = 0
        for i in range(len(nums)):
            prefix[i+1] = prefix[i]+nums[i]
        for i in range(len(nums)):
            d[nums[i]]+=1
            if i>=k:
                d[nums[i-k]]-=1
                if d[nums[i-k]]==0:
                    del d[nums[i-k]]
            if len(d) == k:
                mx_sum = max(mx_sum,prefix[i+1]-prefix[i-k+1])
        return mx_sum