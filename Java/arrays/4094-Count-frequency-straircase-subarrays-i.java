/* 
# Problem: Leetcode 4094 - Count frequency staircase subarrays
# Difficulty: Medium
# Link: https://leetcode.com/problems/count-frequency-staircase-subarrays-i/description/
# Time Complexity: O(n)
# Space Complexity: O(n) as we use two hashmaps
# Approach: Nested loop is necessary here as i need to see each subarray. but neat trick is the idea with the quota
# that each new number added to the hashmap gets its quota. if a number qexceeds its quota we break immediately and no conecurtive 
# subarray can satisfy the condition. Otherwise, we take lenght of quota which is nothing but the number of distinct elemnts
# that we have and we have already ensured that none exceeds its quota or we would have broken
# then we basically check if tsum of these elements if equal to subarray length
*/ 

import java.util.*;

class Solution {
    public int countStaircase(int[] nums) {
        int cnt=0;
        for (int i=0;i<nums.length;i++){
            Map<Integer,Integer> map = new HashMap<>();
            Map<Integer,Integer> quota = new HashMap<>();
            for (int j=i;j<nums.length;j++){
                if (!quota.containsKey(nums[j])){
                    quota.put(nums[j],quota.size()+1);
                }
                map.put(nums[j],map.getOrDefault(nums[j],0)+1);

                if (map.get(nums[j]) > quota.get(nums[j])) break;
                int k = quota.size();
                if ((k*(k+1)/2) == j-i+1) cnt++;
            }
        }
        return cnt;
    }
}