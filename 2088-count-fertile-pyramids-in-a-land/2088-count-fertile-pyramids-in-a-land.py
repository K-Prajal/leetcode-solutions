class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count_for_grid(mat: list[list[int]]) -> int:
            m, n = len(mat), len(mat[0])
            dp = [row[:] for row in mat]
            total = 0

            # dp[r][c] = max height of a regular pyramid with apex at (r, c)
            for r in range(m - 2, -1, -1):
                for c in range(n):
                    if dp[r][c] == 1:
                        left_h = dp[r + 1][c - 1] if c - 1 >= 0 else 0
                        mid_h = dp[r + 1][c]
                        right_h = dp[r + 1][c + 1] if c + 1 < n else 0
                        dp[r][c] = 1 + min(left_h, mid_h, right_h)
                        if dp[r][c] > 1:
                            total += dp[r][c] - 1

            return total

        regular = count_for_grid(grid)
        inverse = count_for_grid(grid[::-1])
        return regular + inverse