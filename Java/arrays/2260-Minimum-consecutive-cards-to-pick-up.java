import java.util.*;
/* 
# Problem: Leetcode 2260 - Minimum consecutive cars to pick up
# Difficulty: Medium
# Link: https://leetcode.com/problems/minimum-consecutive-cards-to-pick-up/description/
# Time Complexity: O(n) 
# Space Complexity: O(1) 
# Approach: Quite straight forward question. the moment we find an element that already exists in the hasmap
# we calcualte how many cards we have to pick up and then store its latest value in the hashmap for future calcualtions.
# this way we will always find the minimum value.
*/

class Solution {
    public int minimumCardPickup(int[] cards) {
        int mn = Integer.MAX_VALUE;
        Map<Integer,Integer> map = new HashMap<>();
        for (int i=0; i<cards.length;i++){
            if (map.containsKey(cards[i])){
                mn = Math.min(mn,i-map.get(cards[i])+1);
            }
            map.put(cards[i],i);
        }
        if (mn==Integer.MAX_VALUE) return -1;
        return mn;
    }
} {
    
}
