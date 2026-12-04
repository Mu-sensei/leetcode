class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        res = []
        stack = [(1, [])]
        while stack:
            start, path = stack.pop()
            if len(path) == k:
                res.append(path)
                continue
            for num in range(n - (k - len(path)) + 1, start - 1, -1):
                stack.append((num + 1, path + [num]))
        return res
