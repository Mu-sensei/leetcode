class Solution(object):
    def solve(self, board):
        if not board:
            return
        m, n = len(board), len(board[0])
        def mark(si, sj):
            stack = [(si, sj)]
            while stack:
                i, j = stack.pop()
                if 0 <= i < m and 0 <= j < n and board[i][j] == 'O':
                    board[i][j] = '#'
                    stack += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
        for i in range(m):
            mark(i, 0)
            mark(i, n - 1)
        for j in range(n):
            mark(0, j)
            mark(m - 1, j)
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == '#':
                    board[i][j] = 'O'
