class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        n=len(nums)
        visited=[False]*n
        def solve(path):
            if len(path)==n:
                ans.append(path[:])
                return
            for i in range(n):
                if not visited[i]:
                    visited[i]=True
                    path.append(nums[i])
                    solve(path)
                    path.pop()
                    visited[i]=False
        solve([])
        return ans
