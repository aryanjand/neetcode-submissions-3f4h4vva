# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        stack = []
        cur = root

        while cur or stack:
            while cur:
                stack.append((cur, False))  # (Node, Seen)
                cur = cur.left
                continue

            node, seen = stack.pop()
            if not seen:
                stack.append((node, True))
                cur = node.right
                continue
            
            res.append(node.val)
        
        return res