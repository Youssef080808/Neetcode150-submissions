# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        my_list = []
        def rec(root):
            if root is None:
                return
            nonlocal my_list
            rec(root.left)
            my_list.append(root.val)
            rec(root.right)
        rec(root)
        return my_list[k-1]

