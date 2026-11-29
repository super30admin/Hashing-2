#Problem 1
#Using Hash Map and rSum method.
#T: O(n)

#S: O(n)


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        rSum = 0
        res = 0
        prefixSum = {0:1}

        for n in nums:
            rSum += n
            diff = rSum - k

            if diff in prefixSum:
                res += prefixSum[diff]

            prefixSum[rSum] = prefixSum.get(rSum, 0) + 1

        return res
