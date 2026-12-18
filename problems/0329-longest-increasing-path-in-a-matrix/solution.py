class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        n,m=len(matrix),len(matrix[0])
        di=[(1,0),(0,1),(-1,0),(0,-1)]
        memo={}
        def solve(r,c):
            if (r,c) in memo:
                return memo[(r,c)]
            ans=1
            for dr,dc in di:
                nr,nc=r+dr,c+dc
                if 0<=nr<n and 0<=nc<m and matrix[r][c]<matrix[nr][nc]:
                    ans=max(ans,1+solve(nr,nc))
            memo[(r,c)]=ans
            return ans
        maxx=-10
        for i in range(n):
            for j in range(m):
                maxx=max(maxx,solve(i,j))
        print(memo)
        return maxx
