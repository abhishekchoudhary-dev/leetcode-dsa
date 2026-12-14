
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


class Solution:
    def minimizedMaximum(self, n: int, quantities: list[int]) -> int:
        def feasible(mid):
            cnt = 0
            for v in quantities:
                cnt+=(v+mid-1)//mid
            return cnt <= n

        lo = 1 # min 1 toh you have to give to each store
        hi = max(quantities)
        m = len(quantities)
        if n==m:
            return max(quantities)
        ans = 0
        while lo<=hi:
            mid = (lo+hi)//2
            if feasible(mid):
                ans = mid
                hi = mid-1
            else:
                lo = mid+1
        return ans