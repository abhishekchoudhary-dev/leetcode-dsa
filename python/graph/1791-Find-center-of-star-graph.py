
# Problem: Leetcode 1791 - Find center of star graph
# Difficulty: Easy
# Link: https://leetcode.com/problems/find-center-of-star-graph/description/
# Time Complexity: O(1)
# Space Complexity: O(1)
# Approach: in a star shape only one node will repeat so we just check the common node
# in between edges[1] and edges[0] and thats it


from collections import defaultdict
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # i dont even need to do DFS or BFS
        for i in range(len(edges[1])):
            if edges[i] in edges[0]:
                return edges[i]
        '''
        n = len(edges)
        d = defaultdict(int)
        target = 0
        for i in range(2):
            for j in range(len(edges[i])):
                d[edges[i][j]]+=1
                if d[edges[i][j]]==i+1:
                    target= edges[i][j]
        return target
        '''
