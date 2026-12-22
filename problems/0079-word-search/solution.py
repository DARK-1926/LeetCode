class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        n, m = len(board), len(board[0])
        def solve(r, c, i):
            if i == len(word):
                return True
            if (r < 0 or r >= n or c < 0 or c >= m
                or board[r][c] != word[i]):
                return False
            temp = board[r][c]
            board[r][c] = "#"
            found = (
                solve(r+1, c, i+1) or
                solve(r-1, c, i+1) or
                solve(r, c+1, i+1) or
                solve(r, c-1, i+1)
            )
            board[r][c] = temp
            return found
        for r in range(n):
            for c in range(m):
                if solve(r, c, 0):
                    return True
        return False
