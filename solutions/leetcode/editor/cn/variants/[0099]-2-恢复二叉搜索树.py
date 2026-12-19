class Solution(object):
    def recoverTree(self, root):
        first = second = prev = None
        def dfs(node):
            nonlocal first, second, prev
            if not node:
                return
            dfs(node.left)
            if prev and prev.val > node.val:
                if not first:
                    first = prev
                second = node
            prev = node
            dfs(node.right)
        dfs(root)
        first.val, second.val = second.val, first.val
