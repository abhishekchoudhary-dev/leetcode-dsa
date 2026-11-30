import math
# Problem: Leetcode 1362 - Closest divisors
# Difficulty: Medium
# Link: https://leetcode.com/problems/closest-divisors/description/
# Time Complexity: O(num)
# Space Complexity: O(1) as we only keep divisor
# Approach: I used separate loops but by running the loop till math.isqrt(num)+2
# we can actually track both d1 and d2 together in one loop and it counter divisor will be target//n
# so at the end we check if d1-t1//d1 is less than d2-t2//d2.

class Solution:
    def closestDivisors(self, num: int) -> list[int]:
        t1 = num+1
        t2 = num+2
        d1 = 0
        d2 = 0
        # you can run the loop a bit longer and finish it off
        # in one loop
        for i in range(1,math.isqrt(t1)+2):
            if t1%i==0:
                d1=i
            if t2%i==0:
                d2=i
        #for i in range(1,math.isqrt(t2)+1):
        #    if t2%i==0:
        #        d2=i
        if abs(d1-t1//d1)<=abs(d2-t2//d2):
            return [d1,t1//d1]
        return [d2,t2//d2]
        #if abs(ans1[1]-ans1[0]) <= abs(ans2[0]-ans2[1]):
        #    return ans1
        #return ans2