class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        # pre[i]: number of chars of t consumed to match s[:i] greedily (inf if impossible)
        INF = m + 1
        pre = [INF] * (n + 1)
        pre[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pre[i + 1] = j
        # suf[i]: largest start index in t such that s[i:] matches t[start:] (-inf if impossible)
        suf = [-1] * (n + 1)
        suf[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suf[i] = j
            j -= 1
        if pre[n] <= m:
            return True
        for i in range(n):
            # replace s[i]: need a free position between pre[i] and suf[i+1]
            if pre[i] <= m and suf[i + 1] >= 0 and pre[i] < suf[i + 1]:
                return True
        return False
