# Problem: Leetcode 3960- Frequency balance subarray
# Difficulty: Medium
# Link: https://leetcode.com/problems/frequency-balance-subarray/description/
# Time Complexity: O(n)
# Space Complexity: O(n) as we use two hashmaps
# Approach - The time complexity tells us that we can use nested loops and we use hashmap based counting
# the tricky part is that we need to realize that while main hashmap is new for every value of i there needs to be a separate freq hashmap
# which keeps count of the difference frequencies seen and as d[nums[j]] keep chaing with every j loop we keep updating thsi freq hashmap
# and the reason is the important part. We need to see that we need to ensure that freq hashmap has a length of 2 for the subarray to be considered
# as we can only have two unique frequencies f and 2*f so we rather just tak the min freq by taking min (freq.keys())
# and then check for 2*f being in the freq hashmap.


from collections import defaultdict
from typing import List
class Solution:
    def getLength(self, nums: List[int]) -> int:
        mx = 0
        for i in range(len(nums)):
            d = defaultdict(int)
            freq = defaultdict(int)
            f = float('inf')
            for j in range(i,len(nums)):
             
                if d[nums[j]] in freq:
                    freq[d[nums[j]]]-=1
                    if freq[d[nums[j]]]==0:
                        del freq[d[nums[j]]]
                d[nums[j]]+=1
                freq[d[nums[j]]]+=1
                if len(freq)>2:
                    continue
                f = min(freq.keys())
                if len(d)==1 or 2*f in freq:
                    if j-i+1>mx:
                        mx = j-i+1
                
        return mx