# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        result = True
        def dfs(root, low, high):
            if root is None:
                return
            nonlocal result
            if not (root.val > low and root.val < high):
                result = False
            dfs(root.right, root.val, high)
            dfs(root.left, low, root.val)
        dfs(root, -1000000, 1000000)
        return result