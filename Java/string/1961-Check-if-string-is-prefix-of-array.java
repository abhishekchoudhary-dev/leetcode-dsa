/* 
# Problem: Leetcode 1961 - Check if String Is a Prefix of Array
# Difficulty: Easy
# Link: https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/description/
# Time Complexity: O(n) - as we iterate through the array
# Space Complexity: O(n) as we use our extra list to store
# Approach: Since lengths has to be equals ofcourse we keep adding word to our test list and keep a track of total length
# the moment the length of total words in our list is equal to the length of s we check if the joined string is equal to s or not. 
# If yes we return True else False 
*/

class Solution {
    public boolean isPrefixString(String s, String[] words) {
        List<String> list = new ArrayList<>();
        int length = 0;
        for(String word: words){
            list.add(word);
            length+=word.length();
            if (length == s.length()){
                StringBuilder sb = new StringBuilder();
                for(String w: list){
                    sb.append(w);
                }
                if (sb.toString().equals(s)){
                    return true;
                }
                else{
                    return false;
                }

            }
        }
        return false;
    }
}

