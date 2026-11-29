class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        #idea is to calculate the running sum and substract it from k 
        mp={0:1}
        rsum=0
        res=0
        for num in nums:
            rsum+=num
            cmp=rsum-k
            if cmp in mp:
                res+=mp[cmp]
            mp[rsum]=mp.get(rsum,0)+1
        return res
        