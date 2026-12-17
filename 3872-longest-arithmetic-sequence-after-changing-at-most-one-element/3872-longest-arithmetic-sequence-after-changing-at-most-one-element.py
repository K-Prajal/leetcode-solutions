from typing import List


class Solution:
  def longestArithmetic(self, nums: List[int]) -> int:
    n = len(nums)
    if n <= 3:
      return n

    # left[i]: length of longest arithmetic subarray ending at i
    left = [1] * n
    left[1] = 2
    for i in range(2, n):
      if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
        left[i] = left[i - 1] + 1
      else:
        left[i] = 2

    # right[i]: length of longest arithmetic subarray starting at i
    right = [1] * n
    right[n - 2] = 2
    for i in range(n - 3, -1, -1):
      if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
        right[i] = right[i + 1] + 1
      else:
        right[i] = 2

    ans = max(left)

    for i in range(n):
      # Case 1: Extend left subarray by changing nums[i]
      if i > 0:
        ans = max(ans, left[i - 1] + 1)
      # Case 2: Extend right subarray by changing nums[i]
      if i + 1 < n:
        ans = max(ans, right[i + 1] + 1)
      # Case 3: Bridge left[i - 1] and right[i + 1] by changing nums[i]
      if 0 < i < n - 1:
        diff_total = nums[i + 1] - nums[i - 1]
        if diff_total % 2 == 0:
          d = diff_total // 2
          left_len = (
              left[i - 1]
              if (i >= 2 and nums[i - 1] - nums[i - 2] == d)
              else 1
          )
          right_len = (
              right[i + 1]
              if (i + 2 < n and nums[i + 2] - nums[i + 1] == d)
              else 1
          )
          ans = max(ans, left_len + 1 + right_len)

    return ans