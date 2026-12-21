# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        cnt=0
        ans=0
        def ino(node):
            nonlocal cnt
            nonlocal ans
            if node and cnt<=k:
                ino(node.left)
                cnt+=1
                if cnt==k:
                    ans=node
                    return node
                ino(node.right)
        ino(root)
        return ans.val
