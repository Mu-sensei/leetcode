class Solution(object):
    def wordBreak(self, s, wordDict):
        words = set(wordDict)
        mx = max(len(w) for w in words)
        memo = {len(s): True}
        n = len(s)
        def dfs(i):
            if i in memo:
                return memo[i]
            for j in range(i + 1, min(n, i + mx) + 1):
                if s[i:j] in words and dfs(j):
                    memo[i] = True
                    return True
            memo[i] = False
            return False
        return dfs(0)
