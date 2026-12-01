import java.util.*;

/* 
# Problem: Leetcode 1063 - Number of valid subarrays
# Difficulty: Hard
# Link: https://leetcode.com/problems/number-of-valid-subarrays/description/
# Time Complexity: O(n)
# Space Complexity: O(n) as we use a set
# Approach: We use a stack where we keep adding element and when we find smaller element then whats in the stack end
# then it means that we cannot add this element as this subarray will be invalid. so then we keep popping the stack
# and we keep talking the all the valid coiunt of subarrays from the popped index upto the current index
# where the element is bigger. we pop till we dont find something in stack which is less than current element
# as then they can make a valid subarray again. After end of loop all the remanining elements in stakc make a subarray
# with the end of the stack. So considering this we basically pop stack and take the number of subarrays of each with the 
# end of the array.
*/


class Solution {
    public int validSubarrays(int[] nums) {
        int ans = 0;
        Deque<Integer> stack = new ArrayDeque<>();
        for(int i=0;i<nums.length;i++){
            while(!stack.isEmpty() && nums[i] < nums[stack.peekLast()]){
                ans+=(i-stack.pollLast());
                //stack.removeLast();
            }
            stack.addLast(i);
        }
        System.out.println(stack);
        while (!stack.isEmpty()){
            ans+=(nums.length-stack.pollLast());
        }
        return ans;
    }
} {
    
}
