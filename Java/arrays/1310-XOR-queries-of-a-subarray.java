import java.util.*;
/* 
# Problem: Leetcode 1310 -xor queries of a subarray
# Difficulty: Medium
# Link: https://leetcode.com/problems/xor-queries-of-a-subarray/description/
# Time Complexity: O(n)
# Space Complexity: O(n) as we store prefix array
# Approach: Simple question for prefix sums so that we can answer the query in O(1). We store all prefix sum at each index in prefix array
# and then we just look for the answer for the query in the prefix sum array
*/

class Solution {
    public int[] xorQueries(int[] arr, int[][] queries) {
        int xor = 0;
        int[] prefix = new int[arr.length+1];
        Arrays.fill(prefix,0);
        for (int i=0;i<arr.length;i++){
            xor^=arr[i];
            prefix[i+1] = xor;
        }
        int[] ans = new int[queries.length];
        int write = 0;
        for (int[] q: queries){
            int start = q[0];
            int end = q[1];
            ans[write] = prefix[end+1]^prefix[start];
            write++;
        }
        return ans;
    }
}