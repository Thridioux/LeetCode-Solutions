class Solution:
    def secondHighest(self, s: str) -> int:
        first = -1
        second = -1

        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > first:
                    second = first
                    first = d
                elif second < d < first:
                    second = d

        return second


if __name__ == "__main__":
    sol = Solution()
    assert sol.secondHighest("dfa12321afd") == 2
    assert sol.secondHighest("abc1111") == -1
    assert sol.secondHighest("abcdef") == -1
    assert sol.secondHighest("ck077") == 0
    assert sol.secondHighest("sjhtz8344") == 4
    print("All tests passed!")
