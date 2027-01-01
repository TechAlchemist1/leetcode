# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #The depth of a tree is how far a node is from the root
        #The height is the distance from that node to the furthest leaf node
        
        def traverse(node):
            if not node:
                return 0
            
            left = 1 + traverse(node.left)
            right = 1 + traverse(node.right)

            return max(left,right)
        
        return traverse(root)