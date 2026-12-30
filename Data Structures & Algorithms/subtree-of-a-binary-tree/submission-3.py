# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isIdentical(self, p : TreeNode, q : TreeNode):
        if p is None and q is not None:
            return False
        if p is not None and q is None:
             return False
        if p is None and q is None:
            return True
        if p.val == q.val:
            return True and self.isIdentical(p.left, q.left) and self.isIdentical(p.right,q.right)
        
        return False
        
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None and subRoot is None:
            return True
        if root is None and subRoot is not None:
            return False
        if root is not None and subRoot is None:
            return False
        
        if root.val == subRoot.val:
            return self.isIdentical(root, subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right,subRoot)
        
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right,subRoot)
        # return self.isIdentical(root.left,subRoot) or self.isIdentical(root.right,subRoot)
        # return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)