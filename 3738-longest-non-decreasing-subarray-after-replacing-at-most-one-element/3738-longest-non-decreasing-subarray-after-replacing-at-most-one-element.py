from typing import List


class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # inc_end[i]: length of longest non-decreasing subarray ending at i (no changes)
        inc_end = [1] * n
        for i in range(1, n):
            if nums[i - 1] <= nums[i]:
                inc_end[i] = inc_end[i - 1] + 1

        # inc_start[i]: length of longest non-decreasing subarray starting at i (no changes)
        inc_start = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                inc_start[i] = inc_start[i + 1] + 1

        ans = max(inc_end)

        for i in range(n):
            # Replace nums[i] to extend the non-decreasing run ending at i - 1
            if i > 0:
                ans = max(ans, inc_end[i - 1] + 1)

            # Replace nums[i - 1] to extend the non-decreasing run starting at i
            if i > 0:
                ans = max(ans, 1 + inc_start[i])

            # Replace nums[i] to bridge left run (ending at i - 1) and right run (starting at i + 1)
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, inc_end[i - 1] + 1 + inc_start[i + 1])

        return ans