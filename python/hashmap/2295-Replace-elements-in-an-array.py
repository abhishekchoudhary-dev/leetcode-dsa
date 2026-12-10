
# Problem: Leetcode 2295 - Replace elements in an array
# Difficulty: Medium
# Link: https://leetcode.com/problems/replace-elements-in-an-array/description/
# Time Complexity: O(n) 
# Space Complexity: O(n) 
# Approach: We basically just store each number in hashmap for quick look up and then in a reversed hashmap
# we store the index values. When operations come we quickly look up the index of first number in hashmap and then in the
# reversed real hashmap we quickly swap the number out for the new number. But main catch is that now in the first (index based)
# hashmap the number which was look up in an operation first has changed. So then we need to 
# just basically remove that number out from hashmap and put the new number mapping at the old index for
# any future look ups being fast when they arrive.

from collections import Counter

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        #replacing each number mean we can out number with index in hashmap
        d = {num:idx for idx,num in enumerate(nums)} #first find index
        real_d = {idx:num for idx,num in enumerate(nums)} #then swap on that index
        for op in operations:
            old,new = op
            #find index and replace
            real_d[d[old]] = new
            d[new] = d[old]
            del d[old]

        return [k for k in real_d.values()]