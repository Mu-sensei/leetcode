class Solution(object):
    def sumNumbers(self, root):
        if not root:
            return 0
        total = 0
        stack = [(root, 0)]
        while stack:
            node, cur = stack.pop()
            cur = cur * 10 + node.val
            if not node.left and not node.right:
                total += cur
            if node.left:
                stack.append((node.left, cur))
            if node.right:
                stack.append((node.right, cur))
        return total
