# Problem: Leetcode 2495 - Numebr of subarrays having even product
# Difficulty: Medium
# Link: https://leetcode.com/problems/number-of-subarrays-having-even-product/description/
# Time Complexity: O(n) 
# Space Complexity: O(1)
# Approach: This is the ultimate question which teaches about the contribution technique. the momemnt we find an even number
# we want to calculate how many subarrays it contributes to because they will all have even product. But for any even number we want to keep a prev index
# of the previous even number to not double count the contribution arrays that the previous one has already found
# so we use the fommula for the closes range [L,R] as i-l+1 * R-i+1

class Solution:
    def evenProduct(self, nums: list[int]) -> int:
        cnt = 0
        n = len(nums)
        #prev = -1
        prev = 0
        # do with counters
        for i,num in enumerate(nums):
            if num%2==0:
                cnt+=(i-prev+1)*(n-i)
                prev=i+1
        return cnt

        #other options is to count the number of odd subarrays
        # by taking off number runs and then us n*(n+1)//2
        # and taking one last time after the loop also
        # then total subarray - even will give us this too