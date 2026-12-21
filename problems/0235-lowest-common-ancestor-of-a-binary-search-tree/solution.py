# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def solve(node):
            if node==p or node==q or node==None:
                return node
            a=solve(node.left)
            b=solve(node.right)
            if a and b:
                return node
            return a or b
        return solve(root)
