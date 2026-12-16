class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        par=list(range(n))
        rank=[0]*n
        ans=n
        def find(x):
            while par[x]!=x:
                par[x]=par[par[x]]
                x=par[x]
            return x
        def union(x,y):
            nonlocal ans
            ra=find(x)
            rb=find(y)
            if ra==rb:
                return
            if rank[ra]>rank[rb]:
                par[rb]=ra
            elif rank[rb]>rank[ra]:
                par[ra]=rb
            else:
                par[rb]=ra
                rank[ra]+=1
            ans-=1                
        for i in range(n):
            for j in range(n):
                if isConnected[i][j]==1:
                    union(i,j)
        return ans
