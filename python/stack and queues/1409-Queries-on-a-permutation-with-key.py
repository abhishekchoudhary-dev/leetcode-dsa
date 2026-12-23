# Problem: Leetcode 1409- Queries on a permutation with key
# Difficulty: Medium
# Link: https://leetcode.com/problems/queries-on-a-permutation-with-key/description/
# Time Complexity: O(n*m) where n is the length of queries and m is the length of permutation
# Space Complexity: O(n) as we have to make the answer
# Approach: Since we are not using a binary indexed tree, we are simple using a queue and finding the index of element to remove
# and then actually removing it using the remove method and appending to the left side. This will auto ensure the order correctness
# and it is O(n*m) but can be done due to small constraint of 1000.

from collections import deque
class Solution:
    def processQueries(self, queries: list[int], m: int) -> list[int]:
        q = deque(range(1,m+1))
        ans = []
        for i in range(len(queries)):
            idx = q.index(queries[i]) #O(m) find
            ans.append(idx)
            q.remove(queries[i]) #O(m) remove
            q.appendleft(queries[i]) #O(1)
        return ans
        # we can afford this bad time complexity
        # to reduce we need fenwick tree