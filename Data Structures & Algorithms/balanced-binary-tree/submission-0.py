# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def helper(self, root: Optional[TreeNode]) -> (int, bool):
        if not root:
            return (0, True)

        left_depth, left_balanced = self.helper(root.left)
        right_depth, right_balanced = self.helper(root.right)

        depth = 1 + max(left_depth, right_depth)
        if not (left_balanced and right_balanced):
            return (depth, False)

        if abs(left_depth-right_depth) > 1:
            return (depth, False)
        return depth, True
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        depth, balanced = self.helper(root)
        return balanced