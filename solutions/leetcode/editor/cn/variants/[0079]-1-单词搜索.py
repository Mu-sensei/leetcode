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
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        for r in range(rows):
            for c in range(cols):
                if board[r][c] != word[0]:
                    continue
                board[r][c] = '#'
                stack = [[r, c, 0, 0]]
                while stack:
                    x, y, i, d = stack[-1]
                    if i == len(word) - 1:
                        return True
                    if d == 4:
                        board[x][y] = word[i]
                        stack.pop()
                        continue
                    stack[-1][3] += 1
                    dx, dy = directions[d]
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < rows and 0 <= ny < cols and board[nx][ny] == word[i + 1]:
                        board[nx][ny] = '#'
                        stack.append([nx, ny, i + 1, 0])
        return False
