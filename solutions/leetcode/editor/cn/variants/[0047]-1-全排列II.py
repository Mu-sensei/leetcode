class Solution(object):
    def permuteUnique(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nums.sort()
        res = []
        stack = [([], [False] * len(nums))]
        while stack:
            path, used = stack.pop()
            if len(path) == len(nums):
                res.append(path)
                continue
            for i in range(len(nums) - 1, -1, -1):
                if used[i]:
                    continue
                if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                    continue
                new_used = used[:]
                new_used[i] = True
                stack.append((path + [nums[i]], new_used))
        return res
