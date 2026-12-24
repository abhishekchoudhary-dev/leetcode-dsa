/* 
Problem: Leetcode 319 - Bulb switcher
# Difficulty: Medium
# Link: https://leetcode.com/problems/bulb-switcher/description/
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach - We basically need observation that only the perfect squares can stay on as only they have only 2 factors 
# including themselves. So they will be toggled back on. Everything else has either odd number of of factors(including themselves)
# just themselves like primes (since we start from 2) and they are switched off
*/

class Solution {
    public int bulbSwitch(int n) {
        if (n==0) return 0;
        int total = 1;
        int i =2;
        while (i*i<=n){
            total+=1;
            i+=1;
        }
        return total;

    }
}
