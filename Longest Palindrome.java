// Time Complexity :O(n)
// Space Complexity :O(1)
// Did this code successfully run on Leetcode :Yes
// Any problem you faced while coding this :No

// Your code here along with comments explaining your approach
// A palindrome is built from pairs of the same letter, one on each side, plus at most one single letter in the middle.
// I go through the string and use a set to track letters that don't have a partner yet.
// If a letter isn't in the set, I add it. If it's already there, I've found a pair, so I add 2 to the length and remove it from the set.
// At the end, any letters left in the set are unpaired. 
// If there's at least one, I can  place one of them in the middle, so I add 1. Otherwise the length is just the pairs.
class Solution {
    public int longestPalindrome(String s) {
        HashSet<Character> set=new HashSet<>();
        int len=0;
        for(Character ch:s.toCharArray()){
            if(!set.contains(ch)){
                set.add(ch);
            }
            else{
                len+=2;
                set.remove(ch);
            }
        }
        return (set.isEmpty()?len:len+1);
    }
}
