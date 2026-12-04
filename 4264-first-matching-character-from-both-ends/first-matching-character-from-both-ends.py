class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)

        for i in range(n):
            if s[i] == s[n -i -1]:
                return i

        return -1


# Time  Complexity = O(n)
# Space Complexity = O(1)
        