import java.util.*;
/* 
# Problem: Leetcode 2461 - Maximum sum of distinct subarrays with length k
# Difficulty: Medium
# Link: https://leetcode.com/problems/maximum-sum-of-distinct-subarrays-with-length-k/description/
# Time Complexity: O(n) + O(n) = O(n)
# Space Complexity: O(n) is basically for prefix sum
# Approach: We count the unique characters with a hashmap. Once during the loop once the window is k length we remove the leftmose i-kth element
# freq from hashmap and if it decreased to zero we remove the key. Then if we can check with len(d)==k
# meaning that the total of distinct elements is the required k and at that point we basically use the prefix sum 
# we are holding to calculate the max sum and update it.
*/

class Solution {
    public long maximumSubarraySum(int[] nums, int k) {
        long[] prefix = new long[nums.length+1];
        long mx = 0;
        Arrays.fill(prefix,0);
        for (int i=0;i<nums.length;i++){
            prefix[i+1] = prefix[i] + nums[i];
        }
        Map<Integer, Integer> map = new HashMap<>();
        for (int i=0; i<nums.length;i++){
            map.put(nums[i],map.getOrDefault(nums[i],0)+1);
            if (i>=k){
                map.put(nums[i-k],map.get(nums[i-k])-1);
                if (map.get(nums[i-k])==0){
                    map.remove(nums[i-k]);
                }
            }
            if (map.size()==k){
                mx = Math.max(mx, prefix[i+1] - prefix[i-k+1]);
            }

        }
        return mx;
    }
}
