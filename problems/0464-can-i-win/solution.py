class Solution:
    def canIWin(self, m: int, t: int) -> bool:
        if t<=0:
            return True
        if m*(m+1)//2<t:
            return False
        mem={}
        def dfs(mask,rem):
            if mask in mem:
                return mem[mask]
            for i in range(1,m+1):
                bit=1<<(i-1)
                if bit&mask:
                    continue
                if i>=rem or not dfs(mask|bit,rem-i):
                    mem[mask]=True
                    return True
            mem[mask]=False
            return False
        return dfs(0,t)
