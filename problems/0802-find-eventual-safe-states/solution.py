class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        N=len(graph)
        stat=[0]*N
        def dfs(n):
            if stat[n]==1:
                return False
            elif stat[n]==2:
                return True
            else:
                stat[n]=1
                for i in graph[n]:
                    if not dfs(i):
                        return False
                stat[n]=2
                return True
        ans=[]
        for k in range(N):
            if dfs(k):
                ans.append(k)
        return sorted(ans)
