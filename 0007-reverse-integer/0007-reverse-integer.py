class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0

        while x != 0:
            digit = x % 10
            x //= 10

            # Pre-overflow check before rev = rev * 10 + digit
            # Note: For negative numbers, max magnitude is 2147483648 (digit 8),
            # but any input x whose reversed magnitude is 2147483648 would have
            # started as -8463847412, which is impossible since x >= -2^31.
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                return 0

            rev = rev * 10 + digit

        return sign * rev