package Java.stackanddeque;
import java.util.*;

/* 
# Problem: Leetcode 3561- Resulting string after adjacent removals
# Difficulty: Medium
# Link: https://leetcode.com/problems/resulting-string-after-adjacent-removals/description/
# Time Complexity: O(n)
# Space Complexity: O(n) due to stack(deque) usage
# Approach: Simple stack problem where we pop if current matchign with previous in stack as per condition of being adjacent 
# of we just append to the stack and keep moving. At the end we collect elements from the stack.
*/
class Solution {
    public String resultingString(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for(Character ch: s.toCharArray()){
            if (!stack.isEmpty() && Math.abs((ch-'a')-(stack.peekLast()-'a'))%24==1) stack.removeLast();
            else stack.addLast(ch);
        }

        //what i did with join in python
        StringBuilder ans = new StringBuilder();
        for(Character c: stack){
            ans.append(c);
        }
        return ans.toString();

    }
} {
    
}
