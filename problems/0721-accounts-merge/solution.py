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
        ee={}
        for i,j in enumerate(accounts):
            for email in j[1:]:
                if email in ee:
                    union(i,ee[email])
                ee[email]=i
        order={}
        for k in ee:
            order.setdefault(find(ee[k]),set()).add(k)
        return [[accounts[i][0]]+sorted(list(order[i])) for i in order]
