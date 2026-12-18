class Solution:
    def canIWin(self, m: int, t: int) -> bool:
        if t<=0:
            return True
        if m*(m+1)//2<t:
            return False
        mem={}
        def dfs(rem,mask):
            if mask in mem:
                return mem[mask]
            for i in range(1,m+1):
                if (1<<(i-1))&mask:
                    continue
                new=mask|1<<(i-1)
                if i>=rem or not dfs(rem-i,new):
                    mem[mask]=True
                    return True
            mem[mask]=False
            return False
        return dfs(t,0)
