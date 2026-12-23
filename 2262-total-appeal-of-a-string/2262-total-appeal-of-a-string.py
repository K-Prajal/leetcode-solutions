class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        total = 0
        curr = 0

        for i, ch in enumerate(s):
            prev = last_seen.get(ch, -1)
            # Number of substrings ending at i where ch is counted for the first time
            curr += i - prev
            total += curr
            last_seen[ch] = i

        return total