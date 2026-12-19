class Solution(object):
    def restoreIpAddresses(self, s):
        res, path = [], []
        def dfs(start):
            if len(path) == 4:
                if start == len(s):
                    res.append('.'.join(path))
                return
            for end in range(start + 1, min(start + 4, len(s) + 1)):
                seg = s[start:end]
                if (len(seg) > 1 and seg[0] == '0') or int(seg) > 255:
                    break
                path.append(seg)
                dfs(end)
                path.pop()
        dfs(0)
        return res
