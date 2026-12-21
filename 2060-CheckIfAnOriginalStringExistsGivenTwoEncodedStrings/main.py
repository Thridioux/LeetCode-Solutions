from functools import cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        # dfs(i, j, diff): s1[i:] and s2[j:] remain, and diff is
        # (original chars covered by s1) - (original chars covered by s2).
        # Digit runs are expanded into every possible number split; letters
        # either match each other (diff == 0) or consume the other side's
        # pending wildcard length.
        n1, n2 = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0
            if i < n1 and s1[i].isdigit():
                num, k = 0, i
                while k < n1 and s1[k].isdigit():
                    num = num * 10 + int(s1[k])
                    k += 1
                    if dfs(k, j, diff + num):
                        return True
                return False
            if j < n2 and s2[j].isdigit():
                num, k = 0, j
                while k < n2 and s2[k].isdigit():
                    num = num * 10 + int(s2[k])
                    k += 1
                    if dfs(i, k, diff - num):
                        return True
                return False
            if diff == 0:
                return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
            if diff > 0:
                return j < n2 and dfs(i, j + 1, diff - 1)
            return i < n1 and dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)
