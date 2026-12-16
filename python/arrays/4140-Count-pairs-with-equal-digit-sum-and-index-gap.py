
# Problem: Leetcode 4140 - Count pairs with equal digit sum with index gap
# Difficulty: Medium
# Link: https://leetcode.com/problems/count-pairs-with-equal-digit-sum-and-index-gap/description/
# Time Complexity: O(n) even if we loop twice
# Space Complexity: O(1)
# Approach: The question involves finding the sum of digits and then sliding window oever it with hashmap based counting with window width being fixed at d
# Then we keep moving the left pointer forward remove it from both hashmaps and quickly calculation how many pairs the current element will have after index gap of d
# by subtraction. Not a straightforward question but the approach is simple once you understand the problem and the constraints. 

from collections import defaultdict,Counter
class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        #prefix sum on digit sum
        digit_nums = []
        n = len(nums)
        for i in range(n):
            digit_nums.append(sum(int(d)for d in str(nums[i])))
        d1 = Counter(digit_nums) #keep total count then move window
        d2 = defaultdict(int)
        cnt = 0
        left = 0
        for right in range(n):
            if right-left>=d:
                cnt += (d1[digit_nums[left]] - d2[digit_nums[left]])
                d2[digit_nums[left]]-=1
                d1[digit_nums[left]]-=1
                if d2[digit_nums[left]]==0:
                    del d2[digit_nums[left]]
                left+=1
            d2[digit_nums[right]]+=1
        return cnt