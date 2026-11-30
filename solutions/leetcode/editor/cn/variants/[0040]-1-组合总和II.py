class Solution(object):
    def combinationSum2(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        candidates.sort()
        res = []
        stack = [(0, [], 0)]
        while stack:
            start, path, total = stack.pop()
            if total == target:
                res.append(path)
                continue
            for i in range(len(candidates) - 1, start - 1, -1):
                if i > start and candidates[i] == candidates[i - 1]:
                    continue
                if total + candidates[i] > target:
                    continue
                stack.append((i + 1, path + [candidates[i]], total + candidates[i]))
        return res
