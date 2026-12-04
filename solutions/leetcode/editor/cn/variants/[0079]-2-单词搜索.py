class Solution(object):
    def exist(self, board, word):
        """
        :type board: List[List[str]]
        :type word: str
        :rtype: bool
        """
        from collections import Counter
        rows, cols = len(board), len(board[0])
        if len(word) > rows * cols:
            return False
        cnt = Counter(ch for row in board for ch in row)
        for ch, n in Counter(word).items():
            if cnt[ch] < n:
                return False
        def dfs(r, c, i):
            if board[r][c] != word[i]:
                return False
            if i == len(word) - 1:
                return True
            tmp = board[r][c]
            board[r][c] = '#'
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == word[i + 1]:
                    if dfs(nr, nc, i + 1):
                        return True
            board[r][c] = tmp
            return False
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == word[0] and dfs(r, c, 0):
                    return True
        return False
