package Java.string;
/* 
Problem: Leetcode 2606 - Find the substring with maximum cost
# Difficulty: Medium
# Link: https://leetcode.com/problems/find-the-substring-with-maximum-cost/description/
# Time Complexity: O(n) as we construct prefix array
# Space Complexity: O(n) as we use a hashmap
# Approach: This question is nothing but kadane algorithm for max substring with extra additional of values in a hashmap
# so for quick look up we save the values in hashmap and then perform kadane algorithm.
*/
import java.util.*;
class Solution {
    public int maximumCostSubstring(String s, String chars, int[] vals) {
        int best = 0;
        int curr = 0;
        Map<Character, Integer> map = new HashMap<>();
        int j = 0;
        for (char ch : chars.toCharArray()){
            map.put(ch,vals[j]);
            j++;
        }
        for (char ch: s.toCharArray()){
            int val = 0;
            if (map.containsKey(ch)) val = map.get(ch);
            else val = ch - 'a' + 1;
            curr = Math.max(val, curr+val);
            best = Math.max(curr,best);
        }
        return best;
        
    }
}