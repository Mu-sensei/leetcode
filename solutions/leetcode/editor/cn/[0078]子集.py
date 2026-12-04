class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        stack = [(0, [])]
        while stack:
            index, path = stack.pop()
            if index == len(nums):
                res.append(path)
                continue
            stack.append((index + 1, path + [nums[index]]))
            stack.append((index + 1, path))
        return res
