# The isBadVersion API is already defined for you on LeetCode.
# This fallback allows running and testing locally without overriding LeetCode's API.
if "isBadVersion" not in globals():
    BAD_VERSION = 4

    def isBadVersion(version: int) -> bool:
        return version >= BAD_VERSION


class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left


if __name__ == "__main__":
    sol = Solution()
    print(sol.firstBadVersion(5))  # Expected: 4
