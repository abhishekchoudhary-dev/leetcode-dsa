# Problem: Leetcode 4094 - Count frequency staircase subarrays
# Difficulty: Medium
# Link: https://leetcode.com/problems/count-frequency-staircase-subarrays-i/description/
# Time Complexity: O(n)
# Space Complexity: O(n) as we use two hashmaps
# Approach: Nested loop is necessary here as i need to see each subarray. but neat trick is the idea with the quota
# that each new number added to the hashmap gets its quota. if a number qexceeds its quota we break immediately and no conecurtive 
# subarray can satisfy the condition. Otherwise, we take lenght of quota which is nothing but the number of distinct elemnts
# that we have and we have already ensured that none exceeds its quota or we would have broken
# then we basically check if tsum of these elements if equal to subarray length


from collections import defaultdict
class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        cnt = 0
        n = len(nums)
        for i in range(n):
            freq = defaultdict(int)
            quota = {}
            for j in range(i,n):
                if nums[j] not in quota:
                    quota[nums[j]] = len(quota)+1
                freq[nums[j]]+=1

                if freq[nums[j]] > quota[nums[j]]:
                    break
                k = len(quota)
            
                if k*(k+1)//2 == j-i+1:
                    cnt+=1
                
        return cnt 
