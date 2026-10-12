# 3727: Maximum Alternating Sum of Squares
# https://leetcode.com/problems/maximum-alternating-sum-of-squares/description/

from typing import List
from statistics import median
from math import ceil


class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        abs_nums = [abs(num) for num in nums]
        the_median = median(abs_nums)
        median_count = 0
        n = len(nums)

        plus = []
        minus = []

        for num in abs_nums:
            num_square = num ** 2
            if num == the_median:
                median_count += 1
            elif num > the_median:
                plus.append(num_square)
            else:
                minus.append(num_square)

        sum_plus = sum(plus)
        sum_minus = sum(minus)

        half_n = ceil(n / 2)
        # Adjust if there are dupes of medians
        if median_count > 0:
            n_plus = half_n - len(plus)
            n_minus = median_count - n_plus
            sum_plus += n_plus * (the_median ** 2)
            sum_minus += n_minus * (the_median ** 2)

        return int(sum_plus - sum_minus)


s = Solution()
nums1 = [1, 2, 3]  # Expected: 12
nums2 = [1, -1, 2, -2, 3, -3]  # Expected: 16
print(s.maxAlternatingSum(nums2))
