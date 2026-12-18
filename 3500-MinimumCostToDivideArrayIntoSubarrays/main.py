from collections import deque
from typing import List


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        total_cost = prefix_cost[n]
        # dp[r] = P[r] * C[r] + k * C[n] + min_{0 <= l < r} (-C[l] * (P[r] + k) + dp[l])
        # Each entry in hull is (c_l, b_l) representing line y = -c_l * x + b_l.
        hull = deque([(0, 0)])
        dp_r = 0

        for r in range(1, n + 1):
            x = prefix_nums[r] + k
            while len(hull) >= 2 and (
                -hull[1][0] * x + hull[1][1] <= -hull[0][0] * x + hull[0][1]
            ):
                hull.popleft()

            c_l, b_l = hull[0]
            dp_r = prefix_nums[r] * prefix_cost[r] + k * total_cost - c_l * x + b_l

            c_new, b_new = prefix_cost[r], dp_r
            while len(hull) >= 2:
                c1, b1 = hull[-2]
                c2, b2 = hull[-1]
                if (b_new - b2) * (c2 - c1) <= (b2 - b1) * (c_new - c2):
                    hull.pop()
                else:
                    break
            hull.append((c_new, b_new))

        return dp_r
