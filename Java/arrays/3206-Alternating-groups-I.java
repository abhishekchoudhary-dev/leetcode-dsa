/* 
# Problem: Leetcode 3206 - Alternating Groups I
# Difficulty: Easy
# Link: https://leetcode.com/problems/alternating-groups-i/description/
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: We just count altenating groups by checking if the current element is different from its previous and next element. 
# If it is, we increment the count of groups. To ensure correct check we use wraparound with the modulus indexing
*/ 

class Solution {
    public int numberOfAlternatingGroups(int[] colors) {
        int groups = 0;
        int n = colors.length;
        for(int i=0;i < n; i++){
            if (colors[i]!=colors[(i-1+n)%n] && colors[i]!=colors[(i+1)%n]) groups++;
        }
        return groups;
    }
} 
