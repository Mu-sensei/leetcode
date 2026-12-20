class Solution(object):
    def partition(self, s):
        res = []
        stack = [(0, [])]
        while stack:
            start, path = stack.pop()
            if start == len(s):
                res.append(path)
                continue
            for end in range(start + 1, len(s) + 1):
                seg = s[start:end]
                if seg == seg[::-1]:
                    stack.append((end, path + [seg]))
        return res
