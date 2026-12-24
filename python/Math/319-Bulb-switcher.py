
#Problem: Leetcode 319 - Bulb switcher
# Difficulty: Medium
# Link: https://leetcode.com/problems/bulb-switcher/description/
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach - We basically need observation that only the perfect squares can stay on as only they have only 2 factors 
# including themselves. So they will be toggled back on. Everything else has either odd number of of factors(including themselves)
# just themselves like primes (since we start from 2) and they are switched off

class Solution:
    def bulbSwitch(self, n: int) -> int:
        #only perfect squares remain?
        #find number of perfect squares under n
        if n==0:
            return 0
        total = 1
        i=2
        while i*i<=n:
            total+=1
            i+=1
        return total
        '''
        usual sieve idea becomes TLE and does not work
        if n == 0:
            return 0
        #toggle even -ON and toggle odd - off
        arr = [1]*(n+1)
        arr[0]=0
        for i in range(2,n+1):
            for j in range(i,n+1,i):
                #print("inside for",j)
                arr[j]^=1
        #print(arr)
        return sum(arr)
        '''
