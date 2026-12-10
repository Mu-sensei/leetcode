class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        res = []
        def dfs(index, path):
            if index == len(nums):
                res.append(path[:])
                return
            dfs(index + 1, path)
            dfs(index + 1, path + [nums[index]])
        dfs(0, [])
        return res
