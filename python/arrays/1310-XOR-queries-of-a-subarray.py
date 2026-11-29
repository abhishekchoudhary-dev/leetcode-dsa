
# Problem: Leetcode 1310 -xor queries of a subarray
# Difficulty: Medium
# Link: https://leetcode.com/problems/xor-queries-of-a-subarray/description/
# Time Complexity: O(n)
# Space Complexity: O(n) as we store prefix array
# Approach: Simple question for prefix sums so that we can answer the query in O(1)

class Solution:
    def xorQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        prefix = [0]*(len(arr)+1)
        xor = 0
        for i in range(len(arr)):
            xor^=arr[i]
            prefix[i+1] = xor
        ans = []
        for q in queries:
            start,end = q
            ans.append(prefix[end+1]^prefix[start])
        return ans
