class Solution(object):
    def buildTree(self, inorder, postorder):
        index = {v: i for i, v in enumerate(inorder)}
        def build(il, ir, pl, pr):
            if il > ir:
                return None
            root = TreeNode(postorder[pr])
            k = index[root.val]
            root.left = build(il, k - 1, pl, pl + k - il - 1)
            root.right = build(k + 1, ir, pl + k - il, pr - 1)
            return root
        return build(0, len(inorder) - 1, 0, len(postorder) - 1)
