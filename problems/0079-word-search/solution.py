class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        n=len(board)
        m=len(board[0])
        def solve(ss,r,c,i,vis):
            if (r,c) in vis:
                return
            nonlocal flag
            if ss!=word[:i]:
                return
            elif ss==word:
                flag=True
                return
            else:
                vis.add((r,c))
                if r+1<n:
                    solve(ss+board[r+1][c],r+1,c,i+1,vis)
                if r-1>=0:
                    solve(ss+board[r-1][c],r-1,c,i+1,vis)
                if c+1<m:
                    solve(ss+board[r][c+1],r,c+1,i+1,vis)
                if c-1>=0:
                    solve(ss+board[r][c-1],r,c-1,i+1,vis)
                vis.remove((r,c))
                return
        for i in range(n):
            for j in range(m):
                flag=False
                solve(board[i][j],i,j,1,set())
                if flag:
                    return True
        return False
