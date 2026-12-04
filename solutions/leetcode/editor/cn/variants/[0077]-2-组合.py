class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        res = []
        def dfs(start, path):
            if len(path) == k:
                res.append(path[:])
                return
            for num in range(start, n - (k - len(path)) + 2):
                path.append(num)
                dfs(num + 1, path)
                path.pop()
        dfs(1, [])
        return res
