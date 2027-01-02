package Java.binarysearch;

/* The isBadVersion API is defined in the parent class VersionControl.
      boolean isBadVersion(int version); */

/* 
# Problem: Leetcode 278-First bad version
# Difficulty: Easy
# Link: https://leetcode.com/problems/first-bad-version/description/
# Time Complexity: O(log n) due to binary search
# Space Complexity: O(1)
# Approach: Simple binary search
*/

class Solution extends VersionControl {
    public int firstBadVersion(int n) {
        int lo=1;
        int hi=n;
        int ans = 0;
        while (lo<=hi){
            int mid = lo + (hi-lo)/2;
            if (isBadVersion(mid)==true){
                ans = mid;
                hi = mid-1;
            }
            else lo=mid+1;
        }
        return ans;
    }
}