class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        # binary search over the shorter array so j always stays in range
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        half = (m + n + 1) // 2  # left half gets the extra element when total is odd

        lo, hi = 0, m
        while lo <= hi:
            i = (lo + hi) // 2   # how many from nums1 go in the left half
            j = half - i         # how many from nums2 go in the left half

            # infinities handle taking none / all of an array
            left1  = nums1[i - 1] if i > 0 else float('-inf')
            right1 = nums1[i]     if i < m else float('inf')
            left2  = nums2[j - 1] if j > 0 else float('-inf')
            right2 = nums2[j]     if j < n else float('inf')

            if left1 <= right2 and left2 <= right1:
                if (m + n) % 2:
                    return float(max(left1, left2))
                return (max(left1, left2) + min(right1, right2)) / 2.0
            elif left1 > right2:
                hi = i - 1   # too many from nums1
            else:
                lo = i + 1   # too few from nums1