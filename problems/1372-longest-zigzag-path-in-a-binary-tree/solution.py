# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        ans=0
        def dfs(node,l,r):
            nonlocal ans
            if node is None:
                return
            ans=max(ans,l,r)
            dfs(node.left,r+1,0)
            dfs(node.right,0,l+1)
        dfs(root,0,0)
        return ans
