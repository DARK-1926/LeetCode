class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        n=len(graph)
        state=[0]*n
        def dfs(node):
            if state[node]==2:
                return True
            if state[node]==1:
                return False
            state[node]=1
            for j in graph[node]:
                if not dfs(j):
                    return False
            state[node]=2
            return True
        ans=[]
        for i in range(n):
            if dfs(i):
                ans.append(i)
        return sorted(ans)
