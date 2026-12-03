# Problem: Leetcode 2845 - Count of interesting subarrays
# Difficulty: Medium
# Link: https://leetcode.com/problems/count-of-interesting-subarrays/description/
# Time Complexity: O(n) + O(n) which averages out to O(n)
# Space Complexity: O(n) as we use a hashmap 
# Approach: We approach the question in usual way of subarray sums equals K where we save the cnt seen before in hashmap
# and at each iteration save that if there is any cnt which will combine with current count to 
# basically give k after modulus of the differences and we take its count.
# we can probably avoid doing prefix and do it straight in one loop but it was nice to do it with prefix
# and see the difference and not keep a separate variable but it costed more space.

from collections import defaultdict
from typing import List
class Solution:
    def countInterestingSubarrays(self, nums: List[int], modulo: int, k: int) -> int:
        total = 0
        cnt = 0
        prefix = [0] * (len(nums)+1)
        for i in range(len(nums)):
            if nums[i]%modulo == k:
                cnt+=1
            prefix[i+1] = cnt 
        #print(prefix)
        d = defaultdict(int)
        d[0]=1
        for i in range(1,len(prefix)):
            total+=d[(prefix[i]-k)%modulo]
            d[prefix[i]%modulo]+=1
        return total

        '''
        #GOES TLE on nested loops with prefix. too
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                if (prefix[j+1] - prefix[i])%modulo == k:
                    total+=1
                    #print("interesting from",i,"to",j)
        return total
        '''