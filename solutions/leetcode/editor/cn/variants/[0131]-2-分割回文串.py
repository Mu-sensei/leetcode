class Solution(object):
    def partition(self, s):
        res, path = [], []
        def dfs(start):
            if start == len(s):
                res.append(path[:])
                return
            for end in range(start + 1, len(s) + 1):
                seg = s[start:end]
                if seg == seg[::-1]:
                    path.append(seg)
                    dfs(end)
                    path.pop()
        dfs(0)
        return res
