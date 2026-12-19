class Solution(object):
    def buildTree(self, preorder, inorder):
        index = {v: i for i, v in enumerate(inorder)}
        def build(pl, pr, il, ir):
            if pl > pr:
                return None
            root = TreeNode(preorder[pl])
            k = index[preorder[pl]]
            root.left = build(pl + 1, pl + k - il, il, k - 1)
            root.right = build(pl + k - il + 1, pr, k + 1, ir)
            return root
        return build(0, len(preorder) - 1, 0, len(inorder) - 1)
