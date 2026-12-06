class Solution:
    def subarraySum(self, nums, k):
        # I keep adding numbers and track the running sum.
        # I use a dictionary to remember sums I have already seen.
        # If the difference between the current sum and k exists, I add its count to the result.

        prefix_sum = 0
        count = 0
        seen = {0: 1}

        for num in nums:
            prefix_sum += num

            count += seen.get(prefix_sum - k, 0)
            seen[prefix_sum] = seen.get(prefix_sum, 0) + 1

        return count

# Time Complexity: O(n) - We go through the array once.
# Space Complexity: O(n) - The dictionary can store up to n prefix sums.