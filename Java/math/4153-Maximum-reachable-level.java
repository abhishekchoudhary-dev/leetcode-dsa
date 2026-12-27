/* 
Problem: Leetcode 4153 - Maximum reachable level
# Difficulty: Easy
# Link: https://leetcode.com/problems/maximum-rechabble-level/description/
# Time Complexity: O(fastRate+slowRate)
# Space Complexity: O(1) as no extra space is used
# Approach - We simply run a loop till x<70 and t>0 and then we increment x againtst fast rate 
# and then we do the same for slowRate and then we know how much x goes up. at each level before the increment or the decrement
# we check if there is t is enough to deduct slowrate or maxrate and if not we just return the min of x and 100 as x cannot exceed 100
*/

class Solution {
    public int maxLevel(int x, int fastRate, int slowRate, int t) {
        while (x<70 && t>0){
            if (t<fastRate) return Math.min(x,100);
            t-=fastRate;
            x++;
        }
        while (t>0){
            if (t<slowRate) return Math.min(x,100);
            t-=slowRate;
            x++;
        }

        return Math.min(x,100);
    }
}