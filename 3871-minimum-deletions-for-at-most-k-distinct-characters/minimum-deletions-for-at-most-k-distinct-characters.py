
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        # Step 1: Count frequency of each character
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        # Step 2: Sort frequencies in descending order
        frequencies = sorted(freq.values(), reverse=True)

        # Step 3: Delete all occurrences beyond k distinct characters
        deletions = sum(frequencies[k:])

        return deletions

# - Time Complexity: O(n + d log d)
# - Space Complexity: O(d)