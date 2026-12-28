# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: TreeNode | None, k: int) -> TreeNode | None:
        def de(node,k):
            if not node:
                return 
            if node.val>k:
                node.left=de(node.left,k)
            elif node.val<k:
                node.right=de(node.right,k)
            else:
                if not node.left:
                    return node.right
                if not node.right:
                    return node.left
                temp=node.left
                while temp.right:
                    temp=temp.right
                node.val=temp.val
                node.left=de(node.left,temp.val)
            return node
        return de(root,k)
