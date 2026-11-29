#Problem 2
#Using HashMap and rSum method.
#T: O(n)
#S: O(n)


class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        n = len(nums)
        map = {0:-1} #{rSum:idx}
        maxLen = 0
        rSum = 0

        for i in range(n):
            if nums[i] == 0:
                rSum -= 1

            else:
                rSum += 1

            if rSum in map:
                maxLen = max(maxLen, i - map[rSum])

            else:
                map[rSum] = i

        return maxLen