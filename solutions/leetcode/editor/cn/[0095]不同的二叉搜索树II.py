class Solution(object):
    def generateTrees(self, n):
        from functools import lru_cache
        @lru_cache(None)
        def build(lo, hi):
            if lo > hi:
                return (None,)
            ans = []
            for i in range(lo, hi + 1):
                for l in build(lo, i - 1):
                    for r in build(i + 1, hi):
                        node = TreeNode(i)
                        node.left, node.right = l, r
                        ans.append(node)
            return tuple(ans)
        return list(build(1, n)) if n else []
