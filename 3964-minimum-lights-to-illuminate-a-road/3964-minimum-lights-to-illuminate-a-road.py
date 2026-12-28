class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        cur_lit = 0
        extra_cover_end = -1
        added = 0

        for i in range(n):
            cur_lit += diff[i]
            if cur_lit > 0 or i <= extra_cover_end:
                continue

            # Place an additional bulb as far right as possible while still covering i
            pos = min(n - 1, i + 1)
            extra_cover_end = min(n - 1, pos + 1)
            added += 1

        return added