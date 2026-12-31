package Java.graph;

/* 
# Problem: Leetcode 1791 - Find center of star graph
# Difficulty: Easy
# Link: https://leetcode.com/problems/find-center-of-star-graph/description/
# Time Complexity: O(1)
# Space Complexity: O(1)
# Approach: in a star shape only one node will repeat so we just check the common node
# in between edges[1] and edges[0] and thats it
*/

class Solution {
    public int findCenter(int[][] edges) {
        int first = edges[1][0];
        int second = edges[1][1];
        //if(Arrays.asList(edges[0]).contains(first)==true) return first;
        //if its object array then we can do asList otherwise we stream
        //if(Arrays.stream(edges[0]).anyMatch(n->n==first) == true) return first;
        for (int node: edges[0]){
            if (node==first) return first;
        }
        return second;
    }
}
