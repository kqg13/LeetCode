# 797: All Paths Source to Target
# https://leetcode.com/problems/all-paths-from-source-to-target/description/

from typing import List


class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        self.graph = graph
        self.target = (len(self.graph)) - 1
        node, currentPath = 0, [0]
        self.results = []

        self.backtrack(node, currentPath)
        return self.results

    def backtrack(self, node, currentPath):
        if node == self.target:
            self.results.append(currentPath.copy())
            return

        edges = self.graph[node]

        for edge in edges:
            currentPath.append(edge)
            self.backtrack(edge, currentPath)
            currentPath.pop()


s = Solution()
graph1 = [[1, 2], [3], [3], []]
graph2 = [[4, 3, 1], [3, 2, 4], [3], [4], []]
