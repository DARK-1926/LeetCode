class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        n,m=len(grid),len(grid[0])
        def solve(l,r):
            if l<0 or l>=n or r<0 or r>=m:
                return 0
            if grid[l][r]==0:
                return 0
            grid[l][r]=0
            return 1+ solve(l-1,r)+solve(l+1,r)+solve(l,r+1)+solve(l,r-1)
        ans=0
        for i in range(n):
            for j in range(m):
                ans=max(ans,solve(i,j))
        return ans
