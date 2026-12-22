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
                nr=r+dr
                nc=c+dc
                if 0<=nr<n and 0<=nc<m and matrix[r][c]<matrix[nr][nc]:
                    ans=max(ans,1+solve(nr,nc))
            memo[(r,c)]=ans
            return ans
        final=-1
        for i in range(n):
            for j in range(m):
                final=max(final,solve(i,j))
        return final
