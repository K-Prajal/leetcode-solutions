class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # Always binary search on the shorter array to keep bounds clean and fast
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        left_total = (m + n + 1) // 2  # Number of elements in the left half

        low, high = 0, m
        while low <= high:
            cut1 = (low + high) // 2       # Elements taken from nums1 into left half
            cut2 = left_total - cut1       # Remaining elements needed from nums2

            left1 = nums1[cut1 - 1] if cut1 > 0 else float("-inf")
            right1 = nums1[cut1] if cut1 < m else float("inf")

            left2 = nums2[cut2 - 1] if cut2 > 0 else float("-inf")
            right2 = nums2[cut2] if cut2 < n else float("inf")

            if left1 <= right2 and left2 <= right1:
                # Valid partition found
                if (m + n) % 2 == 1:
                    return float(max(left1, left2))
                return (max(left1, left2) + min(right1, right2)) / 2.0
            elif left1 > right2:
                # cut1 is too far right; move left
                high = cut1 - 1
            else:
                # cut1 is too far left; move right
                low = cut1 + 1

        return 0.0