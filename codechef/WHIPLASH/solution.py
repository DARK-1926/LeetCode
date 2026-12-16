# cook your dish here
for i in range(int(input())):
    n,s=map(int,input().split())
    d=list(map(int,input().split()))
    a=list(map(int,input().split()))
    cnt = 0
    possible=True
    for i in range(n):
        temp=a[i]-d[i]
        if temp>2*d[i]:
            possible=False
            break
        fast=max(0,(temp+1)//2)
        cnt=max(cnt,fast)
    if not possible:
        print(-1)
    else:
        print(s +4*cnt)
