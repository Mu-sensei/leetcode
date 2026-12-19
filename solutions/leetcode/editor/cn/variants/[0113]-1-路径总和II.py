class Solution(object):
    def pathSum(self, root, targetSum):
        if not root:
            return []
        res = []
        stack = [(root, targetSum - root.val, [root.val])]
        while stack:
            node, rest, path = stack.pop()
            if not node.left and not node.right:
                if rest == 0:
                    res.append(path)
                continue
            if node.left:
                stack.append((node.left, rest - node.left.val, path + [node.left.val]))
            if node.right:
                stack.append((node.right, rest - node.right.val, path + [node.right.val]))
        return res
