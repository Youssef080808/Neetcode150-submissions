# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        result = float('-inf')
        def rec(root):
            nonlocal result
            if root is None:
                return 0
            left = max(rec(root.left), 0)
            right = max(rec(root.right), 0)
            rootval = root.val
            maxer = max(rootval+left, rootval+right)
            nonlocal result
            result = max(rootval+left+right, result)
            return max(rootval, maxer) 
        rec(root)
        return result



            

