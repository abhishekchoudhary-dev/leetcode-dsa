/* 
# Problem: Leetcode 1839 - Longest Substring of All Vowels in Order
# Difficulty: Easy
# Link: https://leetcode.com/problems/longest-substring-of-all-vowels-in-order/description/
# Time Complexity: O(n) - as we use a sliding window
# Space Complexity: O(n) as we use a hashmap for order and counting
# Approach: We move based on sliding window with two while loops and once we start from the alphabet a
# we keep moving forward till we find alphabets which have higher ascii value as that itself ensured order and when the inner loop breaks
# then we check that character at lastest index is u and the hashmap has a size of 5 as that means that hashmap has all the vowels.
# if yes then we update our mx length and at the end we return it.
*/

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class Solution {
    public int longestBeautifulSubstring(String word) {
        int mx = 0;
        int i=0;
        while (i<word.length()){
            Map<Character,Integer> map = new HashMap<>();
            if (word.charAt(i)=='a'){
                int j = i;
                map.put(word.charAt(j),1);
                while (j+1 < word.length() && (int)word.charAt(j+1)>=(int)word.charAt(j)){
                    j++;
                    map.put(word.charAt(j), map.getOrDefault(word.charAt(j),0)+1);
                }
                if (word.charAt(j)=='u' && map.size()==5) mx = Math.max(mx, j-i+1);
                i = j+1;
                continue;
            }
            i++;
        }
        return mx;
    }
}