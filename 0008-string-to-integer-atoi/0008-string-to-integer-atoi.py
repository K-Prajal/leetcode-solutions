class Solution:
    def myAtoi(self, s: str) -> int:
        INT_MAX = 2**31 - 1   # 2147483647
        INT_MIN = -2**31      # -2147483648

        n = len(s)
        i = 0

        # 1. Skip leading whitespace
        while i < n and s[i] == ' ':
            i += 1

        if i == n:
            return 0

        # 2. Check optional sign
        sign = 1
        if s[i] == '-':
            sign = -1
            i += 1
        elif s[i] == '+':
            i += 1

        # 3. Convert digits manually and clamp to 32-bit signed range
        res = 0
        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')

            # Pre-overflow check against INT_MAX (2147483647) / abs(INT_MIN) (2147483648)
            if res > INT_MAX // 10 or (res == INT_MAX // 10 and digit > (7 if sign == 1 else 8)):
                return INT_MAX if sign == 1 else INT_MIN

            res = res * 10 + digit
            i += 1

        return sign * res