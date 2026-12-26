/* 
# Problem: Leetcode 3842 - Toggle light bulbs
# Difficulty: Easy
# Link: https://leetcode.com/problems/toggle-light-bulbs/description/
# Time Complexity: O(n) 
# Space Complexity: O(n) for the new array
# Approach: We basically make a freq array where each bulb is represendted by its index
# and then i keep toggling that index as we iterate. then at the end i collect the on bulbds

*/

import java.util.List;
import java.util.Arrays;
import java.util.ArrayList;
import java.util.Collections;

class Solution {
    public List<Integer> toggleLightBulbs(List<Integer> bulbs) {
        //make freq array
        int[] arr = new int[101];
        Arrays.fill(arr,0);
        for(Integer bulb: bulbs){
            arr[bulb]^=1;
        }
        List<Integer> ans = new ArrayList<>();
        for(int i=0; i<arr.length;i++){
            if (arr[i]==1) ans.add(i);
        }
        Collections.sort(ans);
        return ans;
      
    }
}