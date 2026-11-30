# 814: Binary Tree Pruning
# https://leetcode.com/problems/binary-tree-pruning/description/

from constructTreeHelper import createTree


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def pruneTree(self, root: TreeNode) -> TreeNode:
        if root is None:
            return None

        root.left = self.pruneTree(root.left)
        root.right = self.pruneTree(root.right)

        if root.left is None and root.right is None and root.val == 0:
            return None
        return root


s = Solution()
root1 = [1, None, 0, 0, 1]
tree1 = createTree(root1)
root2 = [1, 0, 1, 0, 0, 0, 1]
tree2 = createTree(root2)
root3 = [1, 1, 0, 1, 1, 0, 1, 0]
tree3 = createTree(root3)

