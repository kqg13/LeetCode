# 456: 132 Pattern

# Given an array of n ints nums, a 132 pattern is a subsequence of three ints
# nums[i], nums[j] and nums[k] such that i < j < k and nums[i] < nums[k] < nums[j].
#
# Return true if there is a 132 pattern in nums, otherwise, return false.
# Could you come up with the O(NlogN) or O(N) solution?

# Example 1: nums1 = [1, 2, 3, 4] --> False
# Example 2: nums2 = [3, 1, 4, 2] --> True because [1, 4, 2] is 132 pattern
# Example 2: nums3 = [6, 12, 3, 4, 6, 11, 20] --> True because [6, 12, 11] is 132 pattern


class Solution:
    def find132pattern(self, nums) -> bool:
        stack = []
        mins = self.createMins(nums)
        for j in range(len(nums) - 1, 0, -1):
            j_val = nums[j]
            i_val = mins[j]
            if j_val <= i_val:
                continue
            if not stack or j_val <= stack[-1]:
                stack.append(j_val)
                continue
            # j_val > stack[-1]
            while stack and i_val >= stack[-1]:
                del stack[-1]
            if stack and stack[-1] < j_val:
                return True
            stack.append(j_val)  # new k
        return False

    def createMins(self, nums):
        mins = [nums[0]] * len(nums)
        for i in range(1, len(nums)):
            mins[i] = min(mins[i - 1], nums[i])
        return mins


s = Solution()
nums1 = [1, 2, 3, 4]
nums2 = [3, 1, 4, 2]
nums3 = [8, 20, 6, 12, 3, 4, 6, 12]
nums4 = [1, 5, 0, 4]
nums5 = [80, 84, 70, 80, 60, 70, 50, 60, 82, 85]
