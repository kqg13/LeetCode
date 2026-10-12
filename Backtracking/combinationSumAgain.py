# 39: Combination Sum
# https://leetcode.com/problems/combination-sum/description/

from typing import List


# O(N^(T/M + 1))
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        self.candidates = candidates
        self.results = []
        self.combinationsSumBackTrack(0, [], target)
        return self.results

    def combinationsSumBackTrack(self, start_index, current, remaining):
        if remaining < 0:
            return
        if remaining == 0:
            self.results.append(current.copy())
            return
        for i, c in enumerate(self.candidates[start_index:]):
            current.append(c)
            new_remaining = remaining - c
            self.combinationsSumBackTrack(start_index + i, current, new_remaining)
            current.pop()


s = Solution()
candidates1, target1 = [2, 3, 6, 7], 7
candidates2, target2 = [2, 3, 5], 8
candidates3, target3 = [2], 1
