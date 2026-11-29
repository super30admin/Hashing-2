class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        mp={0:-1}
        maxlen=0
        rsum=0
        for i in range(len(nums)):
            curr_num=nums[i]
            if curr_num==0:
                rsum-=1
            else:
                rsum+=1
            if rsum in mp:
                maxlen=max(maxlen,i-mp[rsum])
            else:
                mp[rsum]=i
        return maxlen
        