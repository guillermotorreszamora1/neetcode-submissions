# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterAndDepth(self, root) -> (int, int):
        if root is None:
            return (0,0)

        d_left, p_left = self.diameterAndDepth(root.left)
        d_right, p_right = self.diameterAndDepth(root.right)

        p_root = 1+max(p_left, p_right)
 
        diameter = max(d_left, d_right, p_left+p_right)
        return (diameter, p_root)
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        diameter, _ = self.diameterAndDepth(root)
        return diameter