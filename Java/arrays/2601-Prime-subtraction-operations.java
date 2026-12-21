/* 
# Problem: Leetcode 2601 - Prime subtraction operations
# Difficulty: Medium
# Link: https://leetcode.com/problems/prime-subtraction-operation/description/
# Time Complexity: O(n*sqrt(n)) - as we check for prime for each element in the array and checking for prime takes sqrt(n) time
# Space Complexity: O(1) as i dont use any extra space
# Approach: the approach is mainly simulation where I basically go backwards as the idea is to make it strictly increase and the time constraint of 
# 1000 input size allows us to brute force. so while going backwards if nums[i] < nums[i+1] then i jsut continue
# if not then we need to fix this and the idea is that we take the difference of nums[i] and nums [i+1] and we find the 
# smallest prime greater than diff because we want to substract the smallest prime so that our change to keep it 
# strictly increasing is the highest.
*/


import java.util.*;
class Solution {

    public boolean isPrime(int n){
        for(int i=2;i<=n/i;i++){
            if (n%i==0) return false;
        }
        return true;
    }
    public int smallestPrimeGreaterThanDiff(int start,int cap){
        start = Math.max(start+1,2);
        for (int i=start;i<cap;i++){
            if (isPrime(i)){
                return i;
            }
        }
        return 0;
    }

    public boolean checkIncreasing(int[] arr){
        for(int i=0;i<arr.length-1;i++){
            if (arr[i]>=arr[i+1]) return false;
        }
        return true;
    }
    public boolean primeSubOperation(int[] nums) {
        for(int i=nums.length-2;i>=0;i--){
            if (nums[i]<nums[i+1]) continue;
            int smallest = smallestPrimeGreaterThanDiff(nums[i]-nums[i+1],nums[i]);
            nums[i]-=smallest;
        }
        System.out.println(Arrays.toString(nums));
        return checkIncreasing(nums);
    }
}
