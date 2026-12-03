import java.util.*;

/* 
# Problem: Leetcode 2845 - Count of interesting subarrays
# Difficulty: Medium
# Link: https://leetcode.com/problems/count-of-interesting-subarrays/description/
# Time Complexity: O(n)
# Space Complexity: O(n) as we use a hashmap
# Approach: We have input size as 10^5 so we have to find to find breakpoints inthe array as  i tried to keep a prefix
# and then in a nested loop we use prefix to find if that subarray is interesting but that is TLE
# so we use hashmap based counting. pyton is easy as modulo also use floor towardss 0 but java and c++ use floor towards -infinity 
# whch we need to handle explicitly. and we keep counting the number of subarray with the hashmap at at every iteration 
# add into answer the number of subarrays that can combine with current count value by using the key currCount - k % modulo.
# only thing is that since in Java we have floor towards -infinity then that means that 
# we need to floor it towards 0 by using addition of modulo and taking modulo again.
*/

class Solution {
    public long countInterestingSubarrays(List<Integer> nums, int modulo, int k) {
        //lets avoid the prefix we used in python approach
        //to save space
        int currCount = 0;
        long cnt = 0;
        Map<Integer,Integer> map = new HashMap<>();
        map.put(0,1);
        for (int i=0; i < nums.size();i++){
            if (nums.get(i)%modulo==k) currCount++;
            cnt += map.getOrDefault(((currCount-k)%modulo + modulo)%modulo,0);
            map.put(currCount%modulo,map.getOrDefault(currCount%modulo,0)+1);

        }
        return cnt;
    }
}