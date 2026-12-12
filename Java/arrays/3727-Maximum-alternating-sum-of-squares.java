import java.util.*;
/* 
# Problem: Leetcode 3727 - Maximum alternating sum of squares
# Difficulty: Medium
# Link: https://leetcode.com/problems/maximum-alternating-sum-of-squares/description/
# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: We simply understand that we have to put minimal numbers (mangnitude wise by ignoring the sign) on the minus positons
# so we sort the array and we pick up the smaller half for minus positions and the bigger half for the plus positions

*/ 


class Solution {
    public long maxAlternatingSum(int[] nums) {
        long ans = 0;
        for (int i=0; i< nums.length;i++){
            if(nums[i] < 0) nums[i] = -nums[i];
        }
        Arrays.sort(nums);
        int cut = nums.length/2;
        for(int i=0;i<nums.length;i++){
            if (i<cut) ans-= (nums[i] * nums[i]);
            else ans += nums[i]*nums[i];
        }
        return ans;
    }
} {
    
}
