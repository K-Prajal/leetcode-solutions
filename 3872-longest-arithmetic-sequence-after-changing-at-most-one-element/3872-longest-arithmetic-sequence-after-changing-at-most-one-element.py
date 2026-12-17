from typing import List


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left_len[i]: length of arithmetic subarray ending at i without changes
        left_len = [1] * n
        left_len[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2

        # right_len[i]: length of arithmetic subarray starting at i without changes
        right_len = [1] * n
        right_len[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2

        ans = max(max(left_len), max(right_len))

        for i in range(n):
            # 1. Extend left arithmetic run (ending at i - 1) by replacing nums[i]
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)

            # 2. Extend right arithmetic run (starting at i + 1) by replacing nums[i]
            if i + 1 < n:
                ans = max(ans, 1 + right_len[i + 1])

            # 3. Bridge left and right runs across i when nums[i+1] - nums[i-1] is even
            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    d = span // 2
                    if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                        l_count = left_len[i - 1]
                    else:
                        l_count = 1

                    if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                        r_count = right_len[i + 1]
                    else:
                        r_count = 1

                    ans = max(ans, l_count + 1 + r_count)

        return ans