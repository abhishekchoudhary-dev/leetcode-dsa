
/* 
# Problem: Leetcode 3402 - Minimum operations to make columns strictly increasing
# Difficulty: Medium
# Link: https://leetcode.com/problems/minimum-operations-to-make-columns-strictly-increasing/description/
# Time Complexity: O(m * n)
# Space Complexity: O(1) 
# Approach: We simply iterate over the columns and check if current element is less than or equal to the previous element.
# If it is, we need to increment the current element to be greater than the previous element and we also reset the current element for future use
# The number of operations needed is the difference between the previous element + 1 and the current element. We keep a running total of these operations and return it at the end.
*/
class Solution {
    public int minimumOperations(int[][] grid) {
        int total = 0;
        for(int i=0;i<grid[0].length;i++){
            for (int j=1;j<grid.length;j++){
                if (grid[j][i]<=grid[j-1][i]){
                    total+=Math.abs(grid[j-1][i] +1 - grid[j][i]);
                    grid[j][i] = grid[j-1][i]+1;
                }

            }
        }
        return total;
    }
}