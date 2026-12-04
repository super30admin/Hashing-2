// Time Complexity :O(n)
// Space Complexity :O(n)
// Did this code successfully run on Leetcode :Yes
// Any problem you faced while coding this :No

// Your code here along with comments explaining your approach
// I treat every 1 as +1 and every 0 as -1 and keep a running sum. A subarray with an equal number of 0s and 1s will then add up to 0.
// If the running sum at index i is the same as the running sum at some earlier index j, 
// It means everything between j and i adds up to 0, so that part has equal 0s and 1s, and its length is i - j.
// I store only the first index where each sum appears, because the earliest index gives the longest subarray. 
// I also put (0, -1) in the map at the start so subarrays that begin at index 0 are counted correctly.
```
class Solution {
    public int findMaxLength(int[] nums) {
        int sum=0;
        int len=0;
        HashMap<Integer,Integer> map=new HashMap<>();
        map.put(0,-1);
        for(int i=0;i<nums.length;i++){
            if(nums[i]==1){
                sum+=1;
                if(!map.containsKey(sum)){
                    map.put(sum,i);
                }
                else{
                    len=Math.max(len,i-map.get(sum));
                }
            }
            else{
                sum-=1;
                if(!map.containsKey(sum)){
                    map.put(sum,i);
                }
                else{
                    len=Math.max(len,i-map.get(sum));
                }
            }
        }
        return len;
    }
}
