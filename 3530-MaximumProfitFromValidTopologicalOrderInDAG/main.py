from collections import defaultdict
from typing import List


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        prereq = [0] * n
        succ = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u
            succ[u] |= 1 << v

        # Compute full ancestor and descendant masks via topological order.
        anc = prereq[:]
        desc = succ[:]
        indeg = [p.bit_count() for p in prereq]
        order = [u for u in range(n) if indeg[u] == 0]
        for u in order:
            m = succ[u]
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                anc[v] |= anc[u]
                indeg[v] -= 1
                if indeg[v] == 0:
                    order.append(v)
                m ^= lsb

        for u in reversed(order):
            m = prereq[u]
            while m:
                lsb = m & -m
                p = lsb.bit_length() - 1
                desc[p] |= desc[u]
                m ^= lsb

        # Nodes with identical (ancestors, descendants) are interchangeable in any
        # valid topological order, so an optimal ordering places them in ascending
        # order of score. Chain each twin group to prune redundant DP states.
        groups = defaultdict(list)
        for u in range(n):
            groups[(anc[u], desc[u])].append(u)

        min_pos = [0] * n
        max_pos = [0] * n
        for (a_mask, d_mask), group in groups.items():
            a_cnt = a_mask.bit_count()
            d_cnt = d_mask.bit_count()
            if len(group) > 1:
                group.sort(key=lambda u: score[u])
                for a, b in zip(group, group[1:]):
                    prereq[b] |= 1 << a
            m = len(group)
            for idx, u in enumerate(group):
                min_pos[u] = a_cnt + idx + 1
                max_pos[u] = n - d_cnt - (m - 1 - idx)

        req = [prereq[u] | (1 << u) for u in range(n)]
        bits = [1 << u for u in range(n)]

        # Level-by-level bitmask DP: cur[mask] = max profit after placing nodes in mask.
        cur = {0: 0}
        for pos in range(1, n + 1):
            nxt = {}
            transitions = [
                (bits[u], prereq[u], req[u], pos * score[u])
                for u in range(n)
                if min_pos[u] <= pos <= max_pos[u]
            ]
            for mask, val in cur.items():
                for bit, pre, rq, gain in transitions:
                    if (mask & rq) == pre:
                        nmask = mask | bit
                        nval = val + gain
                        if nmask not in nxt or nval > nxt[nmask]:
                            nxt[nmask] = nval
            cur = nxt

        return cur[(1 << n) - 1]
