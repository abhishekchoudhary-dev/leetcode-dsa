import java.util.*;
/* 
Problem: Leetcode 4148- Total character score
# Difficulty: Medium
# Link: https://leetcode.com/problems/total-character-score/description/
# Time Complexity: O(n) 
# Space Complexity: O(n)
# Approach: We simple create a character map based on values in limits array give to use and then
# use each character and we basically check if freq of current character is greater than 0. if yes we increment the total
# otherwise we just skip the character and move to next character.
*/

class Solution {
    public int calculateScore(String word, String chars, int[] limits) {
        Map<Character,Integer> map = new HashMap<>();
        int total = 0;
        for (int i=0;i<chars.length();i++){
            map.put(chars.charAt(i),limits[i]);
        }
        for(char ch: word.toCharArray()){
            if (map.containsKey(ch) && map.get(ch)>0) {
                total++;
                map.put(ch,map.get(ch)-1);

             }
        }
        return total;
    }
} {
    
}
