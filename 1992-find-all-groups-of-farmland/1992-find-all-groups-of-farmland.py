class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        groups = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    # Since groups are axis-aligned rectangles and we scan top-to-bottom,
                    # left-to-right, the first '1' we see in a group is (r1, c1).
                    r2, c2 = r, c

                    # Expand downward to the bottom edge of this rectangular group
                    while r2 + 1 < m and land[r2 + 1][c] == 1:
                        r2 += 1

                    # Expand rightward to the right edge of this rectangular group
                    while c2 + 1 < n and land[r][c2 + 1] == 1:
                        c2 += 1

                    # Mark all cells in this rectangle as visited (0) so it isn't recounted
                    for i in range(r, r2 + 1):
                        for j in range(c, c2 + 1):
                            land[i][j] = 0

                    groups.append([r, c, r2, c2])

        return groups