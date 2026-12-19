class Solution(object):
    def subsetsWithDup(self, nums):
        nums.sort()
        res = []
        stack = [(0, [])]
        while stack:
            start, path = stack.pop()
            res.append(path)
            used = set()
            for i in range(start, len(nums)):
                if nums[i] in used:
                    continue
                used.add(nums[i])
                stack.append((i + 1, path + [nums[i]]))
        return res
