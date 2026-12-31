# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """
        Logic here is on every node we make a call to left and right subtree to search for p and q values.
        if they are present in any of the subtre
        """
        if not root:
            return None
        
        if root == p or root == q:
            return root

        leftLCA = self.lowestCommonAncestor(root.left, p, q)
        rightLCA = self.lowestCommonAncestor(root.right, p, q)

        if leftLCA and rightLCA:
            return root

        if leftLCA:
            return leftLCA

        if rightLCA:
            return rightLCA
        