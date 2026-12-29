# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        def traverse(node) -> list[int]:
            if not node:
                return [] 
            
            leftSub  = traverse(node.left)
            rightSub = traverse(node.right)
            return  leftSub + [node.val] + rightSub
        

        return traverse(root)
