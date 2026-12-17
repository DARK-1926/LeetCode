class Solution:
    def accountsMerge(self, accounts: list[list[str]]) -> list[list[str]]:
        n = len(accounts)
        parent = list(range(n))
        rank = [0] * n
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        def union(a,b):
            ra,rb=find(a),find(b)
            if ra==rb:
                return
            if rank[ra]<rank[rb]:
                ra,rb=rb,ra
            parent[rb]=ra
            if rank[ra]==rank[rb]:
                rank[ra]+=1
        email={}
        for i,j in enumerate(accounts):
            for ema in j[1:]:
                if ema in email:
                    union(email[ema],i)
                else:
                    email[ema]=i
        group={}
        for i in email:
            root=find(email[i])
            group.setdefault(root,set()).add(i)
        return [[accounts[i][0]]+sorted(list(group[i])) for i in group]
