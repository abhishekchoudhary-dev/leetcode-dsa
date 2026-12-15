# Problem: Leetcode 1992 - Find all groups of farmland
# Difficulty: Medium
# Link: https://leetcode.com/problems/find-all-groups-of-farmland/description/
# Time Complexity: O(m*n) where m is the number of rows and n is the number of columns
# Space Complexity: O(1) excluding the output array
# Approach: The problem involves finding connected components of 1s in a binary matrix. We can use DFS to explore each component and find its boundaries.
# to avoid revisiting the nodes and avoid time limit exceeded. We set the visited cell to 0 directly and do not keep a separate visited array
# and then we iterate based on the directions array which only gives us option to right and down.
# we keep trakc of the max x value and the max y value seen and return it after the dfs is over which is stored in the ans array
# while looping over direction we need to check for bounds which is important.


class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        
        def dfs(x,y):
            nonlocal x_mx
            nonlocal y_mx
            land[x][y] = 0 #mark as visited important
            for dx,dy in directions:
                nx = x+dx
                ny = y+dy
                if nx<len(land) and ny<len(land[0]) and land[nx][ny]:
                    x_mx = max(x_mx,nx)
                    y_mx = max(y_mx,ny)
                    dfs(nx,ny)
                
            return x_mx,y_mx

        directions = [(1,0),(0,1)]
        ans = []
        x_mx , y_mx =0,0
        for i in range(len(land)):
            for j in range(len(land[i])):
                if land[i][j]==1:
                    x_mx , y_mx = i,j #cannot be smaller than current cell
                    start = [i,j]
                    mx_x,mx_y = dfs(i,j)
                    start.extend([mx_x,mx_y])
                    ans.append(start)
        return ans