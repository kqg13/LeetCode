# 250: Count Univalue Subtrees
# https://leetcode.com/problems/count-univalue-subtrees/description/

from constructTreeHelper import createTree


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countUnivalSubtrees(self, root: TreeNode) -> int:
        self.count = 0
        if root:
            _ = self.countUnivalSubtreesDfs(root)
        return self.count

    def countUnivalSubtreesDfs(self, node: TreeNode):
        if not node.left and not node.right:
            self.count += 1
            return node.val

        left_val = right_val = 1001
        if node.left:
            left_val = self.countUnivalSubtreesDfs(node.left)
        if node.right:
            right_val = self.countUnivalSubtreesDfs(node.right)

        if left_val is None or right_val is None:
            return None

        if left_val != 1001 and right_val != 1001 and left_val != right_val:
            return None

        unique_val = min(left_val, right_val)
        if unique_val != node.val:
            return None

        self.count += 1
        return unique_val


s = Solution()
root1 = [5, 1, 5, 5, 5, None, 5]
tree1 = createTree(root1)
print(s.countUnivalSubtrees(tree1))
# root2 = []
# tree2 = createTree(root2)
# root3 = [5, 5, 5, 5, 5, None, 5]
# tree3 = createTree(root3)
