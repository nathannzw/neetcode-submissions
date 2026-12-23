# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        current_left_max = self.maxDepth(root.left) + 1
        current_right_max = self.maxDepth(root.right) + 1

        return max(current_left_max, current_right_max)
