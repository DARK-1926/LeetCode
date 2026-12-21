# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, k: int) -> TreeNode | None:
        if not root:
            return None
        if k < root.val:
            root.left = self.deleteNode(root.left, k)
        elif k > root.val:
            root.right = self.deleteNode(root.right, k)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            temp = root.left
            while temp.right:
                temp=temp.right
            root.val=temp.val
            root.left=self.deleteNode(root.left,temp.val)
        return root
