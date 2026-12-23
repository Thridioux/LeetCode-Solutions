class Solution:
    def appealSum(self, s: str) -> int:
        last_seen: dict[str, int] = {}
        total = 0
        cur = 0

        for i, ch in enumerate(s):
            cur += i - last_seen.get(ch, -1)
            total += cur
            last_seen[ch] = i

        return total
