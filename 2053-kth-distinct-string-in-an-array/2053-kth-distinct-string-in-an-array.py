from typing import List


class Solution:

  def kthDistinct(self, arr: List[str], k: int) -> str:
    count = {}

    # Pass 1: Count how many times each string appears
    for s in arr:
      if s in count:
        count[s] += 1
      else:
        count[s] = 1

    # Pass 2: Loop in original order and find the kth distinct string
    for s in arr:
      if count[s] == 1:
        k -= 1
        if k == 0:
          return s

    return ""