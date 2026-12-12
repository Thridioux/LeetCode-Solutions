from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        R = 10**5
        s = sorted(nums)
        pairs = [s[0] * s[1], s[-1] * s[-2], s[0] * s[-1]]
        return max(R * max(pairs), -R * min(pairs))
