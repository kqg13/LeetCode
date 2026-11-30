# 5: Longest Palindromic Substring
# https://leetcode.com/problems/longest-palindromic-substring/description/?envType=company&envId=facebook&favoriteSlug=facebook-thirty-days

class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        dp = self.createMatrix(n)
        best_index = [0, 0]

        # substrings of length 2
        for i in range(n - 1):
            if s[i] == s[i + 1]:
                dp[i][i + 1] = 2
                best_index = [i, i + 1]

        for c in range(2, n):
            for r in range(c - 1):
                bottom = dp[r + 1][c - 1]
                if bottom == c - r - 1 and s[r] == s[c]:
                    dp[r][c] = bottom + 2
                    if bottom + 2 > dp[best_index[0]][best_index[1]]: best_index = [r, c]
                else:
                    dp[r][c] = dp[r][c - 1]

        best_r, best_c = best_index
        return s[best_r:best_c + 1]

    @staticmethod
    def createMatrix(n):
        dp = [[1 for _ in range(n)] for _ in range(n)]
        return dp


s1 = "babad"  # Expected: "bab"
s2 = "cbbd"  # Expected: "bb"
