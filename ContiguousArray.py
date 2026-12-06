class Solution:
    def findMaxLength(self, nums):
        # I change every 0 to -1 and keep 1 as it is.
        # This way, a running sum of zero means both numbers appear equally.
        # I store the first index of each sum and use it to get the longest length.

        seen = {0: -1}
        balance = 0
        max_length = 0

        for i, num in enumerate(nums):
            if num == 0:
                balance -= 1
            else:
                balance += 1

            if balance in seen:
                max_length = max(max_length, i - seen[balance])
            else:
                seen[balance] = i

        return max_length

# Time Complexity: O(n) - We visit each element once.
# Space Complexity: O(n) - We store the running sums and their first indices.