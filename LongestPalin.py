class Solution:
    def longestPalindrome(self, s):
        # I count how many times each character appears.
        # I use pairs of the same character to build the palindrome.
        # If any character has an odd count, I can use one extra character in the middle.

        from collections import Counter

        freq = Counter(s)
        length = 0
        odd_found = False

        for count in freq.values():
            length += (count // 2) * 2

            if count % 2 != 0:
                odd_found = True

        if odd_found:
            length += 1

        return length

# Time Complexity: O(n) - We count and check each character once.
# Space Complexity: O(1) - The dictionary stores at most 52 characters (uppercase and lowercase English letters).