class Solution:
    def sumSubarrayMins(self, arr: list[int]) -> int:
        n=len(arr)
        prev=[-1]*n
        mod=(10**9)+7
        stk=[]
        for i in range(n-1,-1,-1):
            while stk and arr[stk[-1]]>=arr[i]:
                a=stk.pop()
                prev[a]=i
            stk.append(i)
        nxt=[n]*n
        stk=[]
        for i in range(n):
            while stk and arr[stk[-1]]>arr[i]:
                a=stk.pop()
                nxt[a]=i
            stk.append(i)
        dic={}
        for i in range(n):
            l=i-prev[i]
            r=nxt[i]-i
            dic[arr[i]]=dic.get(arr[i],0)+l*r
        cnt=0
        print(dic)
        for i in dic:
            if dic[i]>0:
                cnt+=(i*dic[i])
        return cnt%mod
