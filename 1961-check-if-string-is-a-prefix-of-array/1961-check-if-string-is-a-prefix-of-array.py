class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        n = len(s)

        for word in words:
            prefix += word
            if prefix == s:
                return True
            if len(prefix) >= n or not s.startswith(prefix):
                return False

        return False