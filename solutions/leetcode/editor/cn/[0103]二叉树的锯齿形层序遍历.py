from collections import deque
class Solution(object):
    def zigzagLevelOrder(self, root):
        if not root:
            return []
        res = []
        q = deque([root])
        left = True
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(level if left else level[::-1])
            left = not left
        return res
