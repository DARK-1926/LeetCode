# cook your dish here
for i in range(int(input())):
    n,m,k=map(int,input().split())
    ans=[0]*m
    pa=0
    for i in range(n):
        s=input()
        score=s.count('1')
        if score>=k:
            pa+=1
        elif score==k-1:
            for j in range(m):
                if s[j]=='0':
                    ans[j]+=1
    print(pa+max(ans))
