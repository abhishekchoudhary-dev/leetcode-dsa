
# Problem: Leetcode 278-First bad version
# Difficulty: Easy
# Link: https://leetcode.com/problems/first-bad-version/description/
# Time Complexity: O(log n) due to binary search
# Space Complexity: O(1)
# Approach: Simple binary search

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo = 1
        hi = n
        ans = 0
        while lo<hi:
            mid = (lo+hi)//2
            if isBadVersion(mid):
                #ans=mid
                hi=mid
            else:
                lo=mid+1
        return lo