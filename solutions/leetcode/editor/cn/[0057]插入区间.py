class Solution(object):
    def insert(self, intervals, newInterval):
        """
        :type intervals: List[List[int]]
        :type newInterval: List[int]
        :rtype: List[List[int]]
        """
        res = []
        for start, end in intervals:
            if end < newInterval[0]:
                res.append([start, end])
            elif start > newInterval[1]:
                res.append([start, end])
            else:
                newInterval[0] = min(newInterval[0], start)
                newInterval[1] = max(newInterval[1], end)
        res.append(newInterval)
        res.sort(key=lambda x: x[0])
        return res
