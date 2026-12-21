from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def parse_lengths(s: str, idx: int) -> list[tuple[int, int]]:
            # Returns list of (length_value, next_index) for consecutive digits starting at idx
            res = []
            val = 0
            j = idx
            while j < len(s) and s[j].isdigit():
                val = val * 10 + int(s[j])
                j += 1
                res.append((val, j))
            return res

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            # diff = (remaining unmatched wildcard chars on s1) - (on s2)
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1 has unmatched wildcard characters left (diff > 0)
            if i < n1 and diff > 0:
                if s1[i].isdigit():
                    for val, ni in parse_lengths(s1, i):
                        if dp(ni, j, diff - val):
                            return True
                else:
                    # Consume one wildcard slot against literal s1[i]
                    return dp(i + 1, j, diff - 1)

            # Case 2: s2 has unmatched wildcard characters left (diff < 0)
            if j < n2 and diff < 0:
                if s2[j].isdigit():
                    for val, nj in parse_lengths(s2, j):
                        if dp(i, nj, diff + val):
                            return True
                else:
                    # Consume one wildcard slot against literal s2[j]
                    return dp(i, j + 1, diff + 1)

            # Case 3: diff == 0 -> both sides are aligned at literal characters or can expand digits
            if diff == 0:
                if i < n1 and s1[i].isdigit():
                    for val, ni in parse_lengths(s1, i):
                        if dp(ni, j, -val):
                            return True
                    return False

                if j < n2 and s2[j].isdigit():
                    for val, nj in parse_lengths(s2, j):
                        if dp(i, nj, val):
                            return True
                    return False

                if i < n1 and j < n2 and s1[i] == s2[j]:
                    return dp(i + 1, j + 1, 0)

            return False

        return dp(0, 0, 0)