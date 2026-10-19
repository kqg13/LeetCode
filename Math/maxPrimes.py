# 4079: Prime Subset Selection I
# https://leetcode.com/problems/prime-subset-selection-i/description/

import math
from typing import List


class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        primes = self.doSieve(n)
        results = []
        current_sum = 0
        for p in primes:
            if current_sum + p > s:
                break
            current_sum += p
            results.append(p)
        return results

    def doSieve(self, n):
        numbers = [True for i in range(n + 1)]
        stop_sqrt = math.floor(math.sqrt(n))

        for i in range(2, stop_sqrt + 1):
            if not numbers[i]:
                continue
            # multiples
            for m in range(2, math.floor(n / i) + 1):
                to_remove = m * i
                if numbers[to_remove]:
                    numbers[to_remove] = False

        primes = [i for i in range(2, n + 1) if numbers[i]]
        return primes


s = Solution()
n1, s1 = 7, 20  # Expected: [2, 3, 5, 7]
n2, s2 = 15, 15  # Expected: [3, 5, 7]
n3, s3 = 5, 1  # Expected: []
