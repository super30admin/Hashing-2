// Time Complexity :O(n)
// Space Complexity :O(n)
// Did this code successfully run on Leetcode :Yes
// Any problem you faced while coding this :No

// Your code here along with comments explaining your approach
```java
// My approach:
// I keep a running sum as I go through the array. If the running sum equals k, the subarray from the start up to here adds up to k, so I count it.
// I also check if (sum - k) is already in the map. If it is, the running sum was (sum - k) at some earlier point, so the numbers after that point up to here add up to k.
// The same sum can show up more than once, and each one is a different starting point, so I add how many times (sum - k) appeared instead of just 1.
// After checking, I store the current sum in the map and increase its count.

class Solution {
    public int subarraySum(int[] nums, int k) {
        HashMap<Integer,Integer> map=new HashMap<>();
        int sum=0;
        int count=0;
        for(int i:nums){
            sum+=i;
            if(sum==k){
                count++;

            }
            
            if(map.containsKey(sum-k)){
                count+=map.get(sum-k);
            }
            if(!map.containsKey(sum)){
                map.put(sum,1);
            }
            else{
                map.put(sum,map.get(sum)+1);
            }
        }
        return count;
    }
}
