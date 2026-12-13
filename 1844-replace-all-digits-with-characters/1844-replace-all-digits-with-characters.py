class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)

        for i in range(1, len(chars), 2):
            base_code = ord(chars[i - 1])
            shift_amount = int(chars[i])
            chars[i] = chr(base_code + shift_amount)

        return "".join(chars)