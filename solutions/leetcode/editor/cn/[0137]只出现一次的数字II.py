class Solution(object):
    def singleNumber(self, nums):
        ans = 0
        for i in range(32):
            cnt = sum((x >> i) & 1 for x in nums)
            ans |= (cnt % 3) << i
        return ans if ans < 1 << 31 else ans - (1 << 32)
