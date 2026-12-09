# Problem: Leetcode 4130 - Time needed to receive candy
# Difficulty: Medium
# Link: https://leetcode.com/problems/time-needed-to-receive-candy/description/
# Time Complexity: O(k) where we have total k candies
# Space Complexity: O(1) as we only use variables
# Approach - We just take an infinite loop and we move bob up in the queue. if the balance in adult position
# is less than 3 meaning some unused spots will be left for bob then we can give those spots to bob as well and move him up 
# and the moment bob reaches the front we maintain this tick pointer which we multiply by 5 and return


class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        bob_pos = numChildren+1
        tick = 0
        while 1:
            bob_pos -= 8
            if bob_pos<=0:
                return tick*5
            if numAdults<4:
                balance = 4-numAdults
                numAdults=0
                bob_pos-=balance
                if bob_pos<=0:
                    return tick*5
            else:
                numAdults-=4
            tick+=1
        