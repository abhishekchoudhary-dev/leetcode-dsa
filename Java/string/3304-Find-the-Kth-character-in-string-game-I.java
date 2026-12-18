import java.util.*;
/* 
# Problem: Leetcode 3304 - Find the Kth Character in String Game I
# Difficulty: Medium
# Link: https://leetcode.com/problems/find-the-kth-character-in-string-game-i/description/
# Time Complexity: O(n)
# Space Complexity: O(n) 
# Approach: We just do the simulation and keep adding the next character on every iteration and then find the kth element
*/

class Solution {
    public char kthCharacter(int k) {
        List<Character> list = new ArrayList<>(List.of('a'));
        while (list.size()<k){
            List<Character> temp = new ArrayList<>();
            for(Character c: list){
                Character newChar = (char) (c+1);
                temp.add(newChar);
            }
            list.addAll(temp);
        }
        return list.get(k-1);
    }
}
