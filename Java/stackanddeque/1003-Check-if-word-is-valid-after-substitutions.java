import java.util.*;
/* 
# Problem: Leetcode 1003 - Check if word is valid after substitutions
# Difficulty: Medium
# Link: https://leetcode.com/problems/check-if-word-is-valid-after-substitution/description/
# Time Complexity: O(n)
# Space Complexity: O(n) due to stack
# Approach: we iterate through the strign and since string can be made only with one type of move
# which is to insert abc, we keep a stack and every time we find 'abc' we pop it from the stack
# then at the end we check if length of stack is 0. if yes we return true
*/
class Solution {
    public boolean isValid(String s) {
        List<Character> stack = new ArrayList<>();
        //to be used for stack now
        for (char c: s.toCharArray()){
            if (stack.size()>=2 && c=='c' && stack.get(stack.size()-1)=='b' && stack.get(stack.size()-2)=='a'){
                stack.remove(stack.size()-1);
                stack.remove(stack.size()-1);
            }
            else{
                stack.add(c);
            }
        }
        return stack.isEmpty();
    }
} {
    
}
