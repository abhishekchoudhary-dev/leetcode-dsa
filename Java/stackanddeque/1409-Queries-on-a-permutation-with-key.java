/* 
# Problem: Leetcode 1409- Queries on a permutation with key
# Difficulty: Medium
# Link: https://leetcode.com/problems/queries-on-a-permutation-with-key/description/
# Time Complexity: O(n*m) where n is the length of queries and m is the length of permutation
# Space Complexity: O(n) as we have to make the answer
# Approach: Since we are not using a binary indexed tree, we are simple using a queue and finding the index of element to remove
# and then actually removing it using the remove method and appending to the left side. This will auto ensure the order correctness
# and it is O(n*m) but can be done due to small constraint of 1000.
*/

import java.util.*;

class Solution {
    public int[] processQueries(int[] queries, int m) {
        Deque<Integer> dq = new ArrayDeque<>();
        for(int i=1;i<=m;i++){
            dq.addLast(i);
        }
        List<Integer> res = new ArrayList<>();
        //can used linked list instead of deque
        //as it implements list interface and exposes
        //index based access
        for (int q: queries){
            int idx=0;
            for(Integer num: dq){
                if (num==q){
                    break;
                }
                idx++;
            }
            res.add(idx);
            dq.remove(Integer.valueOf(q)); //remove value and not idx
            dq.addFirst(q);

        }
    
        int[] ans = res.stream().mapToInt(Integer::intValue).toArray();
        return ans;
    }
}
