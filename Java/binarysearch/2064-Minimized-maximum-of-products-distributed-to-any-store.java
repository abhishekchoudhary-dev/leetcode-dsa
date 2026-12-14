package Java.binarysearch;
/* 
# Problem: Leetcode 2064 - Minimized maximum of products distributed to any store
# Difficulty: Medium
# Link: https://leetcode.com/problems/minimized-maximum-of-products-distributed-to-any-store/description/
# Time Complexity: O(n)
# Space Complexity: O(n)
# Approach: Since we have to minimize the maximum this is a straight signal to use binary search on solution space
# where for the current mid value we take each different items value and see how many stores it can be distributed to.
# the count of stores whould stay <=n as we want to get closest to n. the product quantities which are < mid add nothing
# as they can only possibly go to one store so on division they give zero and only go as one unit together to one store
# only the products with greater quantities can be distributed.
*/

class Solution {
    private boolean feasible(int n,int mid, int[] q){
        int cnt = 0;
        for (int v: q){
            cnt+=(v+mid-1)/mid;
        }
        return cnt<=n;
    }
    private int findMax(int[] arr){
        int ans = 0;
        for(int val:arr){
            ans = Math.max(ans,val);
        }
        return ans;
    }
    public int minimizedMaximum(int n, int[] quantities) {
        int lo = 1;
        int hi = findMax(quantities);
        int res = 0;
        while(lo<=hi){
            int mid = (lo+hi)/2;
            if (feasible(n,mid,quantities)){
                res = mid;
                hi = mid-1;
            }
            else lo = mid+1;
        }
        return res;
    }
}