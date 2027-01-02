/* 
# Problem: Leetcode 1796 - Second largest digit in a string
# Difficulty: Easy
# Link: https://leetcode.com/problems/second-largest-digit-in-a-string/description/
# Time Complexity: O(n) 
# Space Complexity: O(1)
# Approach: Straightforward question to keep the top two values
*/

class Solution {
    public int secondHighest(String s) {
        int fir = -1;
        int sec = -1;
        for(char c: s.toCharArray()){
            if (Character.isDigit(c)){
                int val = c-'0';
                if (val>fir){
                    sec = fir;
                    fir = val;
                }
                else if(val<fir && val>sec){
                    sec=val;
                }
            }
        }
        return sec;
    }
}