class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MIN = -(1 << 31)
        INT_MAX = (1 << 31) - 1

        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        negative = (dividend < 0) ^ (divisor < 0)
        a = abs(dividend)
        b = abs(divisor)

        quotient = 0
        while a >= b:
            shift = 0
            while a >= (b << (shift + 1)):
                shift += 1
            quotient += 1 << shift
            a -= b << shift

        return -quotient if negative else quotient