# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        def findMin(node: Optional[TreeNode]):
            while node and node.left:
                node = node.left
            return node
        
        def remove(node: Optional[TreeNode], key: int):
            if not node:
                return None
            
            if node.val < key:
                node.right = remove(node.right, key)
            elif node.val > key:
                node.left = remove(node.left, key)
            else:
                if not node.left:
                    return node.right
                elif not node.right:
                    return node.left
                else:
                    minNode = findMin(node.right)
                    node.val = minNode.val
                    node.right = remove(node.right, minNode.val)
                    
            return node

        return remove(root, key)
