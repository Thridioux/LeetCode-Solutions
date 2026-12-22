from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        # Keep the k most frequent characters; delete all occurrences of the rest.
        freqs = sorted(Counter(s).values())
        return sum(freqs[:max(0, len(freqs) - k)])

