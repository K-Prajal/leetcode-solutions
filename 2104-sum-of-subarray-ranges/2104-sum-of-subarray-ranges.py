class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_mins() -> int:
            stack = []
            total = 0
            for i in range(n + 1):
                curr = nums[i] if i < n else float("-inf")
                while stack and nums[stack[-1]] >= curr:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return total

        def sum_subarray_maxs() -> int:
            stack = []
            total = 0
            for i in range(n + 1):
                curr = nums[i] if i < n else float("inf")
                while stack and nums[stack[-1]] <= curr:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return total

        return sum_subarray_maxs() - sum_subarray_mins()