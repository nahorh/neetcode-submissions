# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        numNodes = 0
        currMax = float('-inf')

        if not root:
            numNodes

        def preOrder(root:TreeNode, currMax):
            if not root:
                return 0

            cnt = 0

            if root.val >= currMax:
                cnt = 1
            currMax = max(currMax, root.val)
            cnt += preOrder(root.left, currMax)
            cnt += preOrder(root.right, currMax)

            return cnt

        return preOrder(root, currMax)

