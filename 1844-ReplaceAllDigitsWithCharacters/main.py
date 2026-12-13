class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c: str, x: int) -> str:
            return chr(ord(c) + x)

        res = list(s)
        for i in range(1, len(s), 2):
            res[i] = shift(s[i - 1], int(s[i]))
        return "".join(res)
