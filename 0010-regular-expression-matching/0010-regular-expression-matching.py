class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True

        # Handle patterns like "a*", "a*b*", ".*c*" matching an empty string s[:0]
        for j in range(2, n + 1):
            if p[j - 1] == '*':
                dp[0][j] = dp[0][j - 2]

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if p[j - 1] == '*':
                    # Option 1: Match 0 occurrences of preceding token p[j - 2]
                    zero_match = dp[i][j - 2]
                    # Option 2: Match 1+ occurrences if p[j - 2] matches s[i - 1]
                    one_or_more = (
                        p[j - 2] in (s[i - 1], '.') and dp[i - 1][j]
                    )
                    dp[i][j] = zero_match or one_or_more
                elif p[j - 1] in (s[i - 1], '.'):
                    dp[i][j] = dp[i - 1][j - 1]

        return dp[m][n]