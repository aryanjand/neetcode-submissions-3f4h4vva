# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        stack = [root]
        seen, res = set(), []

        while stack:
            node = stack[-1]
            if node and node not in seen and node.left:
                seen.add(node)
                stack.append(node.left)
                continue

            node = stack.pop()
            res.append(node.val)

            if node.right:
                stack.append(node.right)

        return res
