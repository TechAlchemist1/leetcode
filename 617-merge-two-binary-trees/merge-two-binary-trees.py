# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def mergeTrees(self, root1: TreeNode | None, root2: TreeNode | None) -> TreeNode | None:
        
        def traverse(nodeA,nodeB):
            if not nodeA:
                return nodeB
            
            if not nodeB:
                return nodeA
            
            # make current node
            sumz = nodeA.val + nodeB.val
            curr = TreeNode(sumz,None,None)

            curr.left = traverse(nodeA.left,nodeB.left)
            curr.right = traverse(nodeA.right,nodeB.right)

            return curr
        
        return traverse(root1,root2)
            