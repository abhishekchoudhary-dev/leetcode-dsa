
# Problem: Leetcode 2601 - Prime subtraction operations
# Difficulty: Medium
# Link: https://leetcode.com/problems/prime-subtraction-operation/description/
# Time Complexity: O(n*sqrt(n)) - as we check for prime for each element in the array and checking for prime takes sqrt(n) time
# Space Complexity: O(1) as i dont use any extra space
# Approach: the approach is mainly simulation where I basically go backwards as the idea is to make it strictly increase and the time constraint of 
# 1000 input size allows us to brute force. so while going backwards if nums[i] < nums[i+1] then i jsut continue
# if not then we need to fix this and the idea is that we take the difference of nums[i] and nums [i+1] and we find the 
# smallest prime greater than diff because we want to substract the smallest prime so that our change to keep it 
# strictly increasing is the highest.

from ast import List
import math

class Solution:
    def primeSubOperation(self, nums: List[int]) -> bool:
        def is_prime(n)->bool:
            for i in range(2,math.isqrt(n)+1):
                if n%i==0:
                    return False
            return True

        def smallest_prime_greater_than_n(start,cap)->bool:
            for i in range(max(start+1,2),cap):
                if is_prime(i):
                    return i
            return 0

        for i in range(len(nums)-2,-1,-1):
            if nums[i]<nums[i+1]:
                continue
            smallest = smallest_prime_greater_than_n(nums[i]-nums[i+1],nums[i])
            nums[i]-=smallest
        return all(nums[i]<nums[i+1] for i in range(len(nums)-1))
