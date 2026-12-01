# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        position = {v: i for i, v in enumerate(inorder)}

        def dfs(prestart, l, r):
            if l>r:
                return None
            root = TreeNode(preorder[prestart])
            mid = position[root.val]
            leftsize=mid-l

            root.left = dfs(prestart+1, l, mid-1)
            root.right = dfs(prestart+1+leftsize, mid+1,r)

            return root
        return dfs(0, 0, len(inorder)-1)