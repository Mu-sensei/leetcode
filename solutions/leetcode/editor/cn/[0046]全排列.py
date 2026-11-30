class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        stack = [([], [False] * len(nums))]
        while stack:
            path, used = stack.pop()
            if len(path) == len(nums):
                res.append(path)
                continue
            for i in range(len(nums) - 1, -1, -1):
                if not used[i]:
                    new_used = used[:]
                    new_used[i] = True
                    stack.append((path + [nums[i]], new_used))
        return res
