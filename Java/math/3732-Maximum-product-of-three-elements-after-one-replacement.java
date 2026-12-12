/* 
Problem: Leetcode 3732 - Maximum product of elements after one replacement
# Difficulty: Medium
# Link: https://leetcode.com/problems/maximum-produce-of-elements-after-one-replacement/description/
# Time Complexity: O(n log n)
# Space Complexity: O(1)
# Approach - We simply sort the array and then we already know that maximum magnitude will be acheived if we take the smallest two numbers(ive
# so that sign flips to positive and replace the largest with 10^5 or we take the largest two and then replace third largest with 10^6
# or we take one negative and one positive and replace any other number by -10^5. Then the magnitude will be postivie 
# maximum of these three will be the largest number
*/

import java.util.*;

class Solution {
    public long maxProduct(int[] nums) {
        int n = nums.length;
        Arrays.sort(nums);
        return Math.max((long)nums[0]*nums[1]*100000, Math.max((long)nums[n-1]*nums[n-2]*100000, (long)nums[0]*nums[n-1]*-100000));
    }
}