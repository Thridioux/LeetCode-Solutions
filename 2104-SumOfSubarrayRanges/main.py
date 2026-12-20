class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # sum(range) = sum(max of every subarray) - sum(min of every subarray)
        # Each element's contribution is counted with a monotonic stack: when
        # nums[j] is popped by index i, it is the max (or min) of every subarray
        # starting in (left, j] and ending in [j, i), i.e. (j - left) * (i - j) of them.
        n = len(nums)

        def total(is_max: bool) -> int:
            res = 0
            stack = []
            for i in range(n + 1):
                while stack and (
                    i == n
                    or (nums[stack[-1]] <= nums[i] if is_max else nums[stack[-1]] >= nums[i])
                ):
                    j = stack.pop()
                    left = stack[-1] if stack else -1
                    res += nums[j] * (j - left) * (i - j)
                stack.append(i)
            return res

        return total(True) - total(False)
