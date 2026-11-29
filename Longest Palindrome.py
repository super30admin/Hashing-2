#Problem 3
#Using HashSet
#T: O(n)
#S: O(1)

def longestPalindrome(self, s: str) -> int:
        seen = set()
        res = 0

        for c in s:
            if c not in seen:
                seen.add(c)
            else:
                seen.remove(c)
                res += 2

        return res + 1 if seen else res