/* 
# Problem: Leetcode 4154 - Permutation difference between two strings II
# Difficulty: Medium
# Link: https://leetcode.com/problems/permutation-difference-between-two-strings-II/description/
# Time Complexity: O(n) 
# Space Complexity: O(1)
# Approach: Since we know they are anagrams we simply make hashmaps for both the strings and we add a list for each character and since 
# we have to make the mod difference of their indices and keep it minimum a large index will be closest to another large index so we can 
# keep it sequential and that would automatically give us the lowest value so we keep popping the indices
# for each character and taking the difference between them. 
*/

import java.util.*;

class Solution {
    public long findPermutationDifference(String s, String t) {
        Map<Character,List<Integer>> si = new HashMap<>();
        Map<Character,List<Integer>> ti = new HashMap<>();
        long diff = 0;
        for(int i=0;i<s.length();i++){
            if (si.containsKey(s.charAt(i))) si.get(s.charAt(i)).add(i);
            //si.put(s.charAt(i), si.get(s.charAt(i)).add(i));
            else {
                List<Integer> list = new ArrayList<>();
                list.add(i);
                si.put(s.charAt(i), list);
             }
        }
        for(int i=0; i < t.length();i++){
            if (ti.containsKey(t.charAt(i))) ti.get(t.charAt(i)).add(i);
            //ti.put(t.charAt(i), ti.get(t.charAt(i)).add(i));
            else{
                List<Integer> list = new ArrayList<>();
                list.add(i);
                ti.put(t.charAt(i),list);
            }
        }
     
        for (char a: s.toCharArray()){
            while (!si.get(a).isEmpty()){
                diff += Math.abs(si.get(a).remove(si.get(a).size()-1) - ti.get(a).remove(ti.get(a).size()-1));
            }
        }
        return diff;
    }
}
