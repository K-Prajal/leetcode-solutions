class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1 or numRows >= len(s):
            return s

        cycle = 2 * (numRows - 1)
        res = [s[0::cycle]]  # Top row: single stride

        for r in range(1, numRows - 1):
            vertical = s[r::cycle]
            diagonal = s[cycle - r::cycle]
            # Interleave vertical and diagonal slices in C
            merged = [None] * (len(vertical) + len(diagonal))
            merged[0::2] = vertical
            merged[1::2] = diagonal
            res.append("".join(merged))

        res.append(s[numRows - 1::cycle])  # Bottom row: single stride
        return "".join(res)