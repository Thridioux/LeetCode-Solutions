class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        if not grid or len(grid) < 2 or len(grid[0]) < 3:
            return 0

        n = len(grid[0])

        def count_in_direction(rows) -> int:
            prev = [0] * n
            total = 0
            for row in rows:
                curr = list(row)
                for c in range(1, n - 1):
                    if row[c]:
                        h = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                        curr[c] = h
                        total += h - 1
                prev = curr
            return total

        return count_in_direction(reversed(grid)) + count_in_direction(grid)
