class Solution(object):
    def myPow(self, x, n):
        """
        :type x: float
        :type n: int
        :rtype: float
        """
        neg = n < 0
        if neg:
            n = -n
        stack = []
        while n:
            stack.append(n)
            n //= 2
        res = 1.0
        while stack:
            k = stack.pop()
            res = res * res
            if k & 1:
                res = res * x
        return 1.0 / res if neg else res
