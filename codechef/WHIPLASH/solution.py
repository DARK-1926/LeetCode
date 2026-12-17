# cook your dish here
for i in range(int(input())):
    n,s=map(int,input().split())
    d=list(map(int,input().split()))
    a=list(map(int,input().split()))
    cnt = 0
    for i in range(n):
        temp=a[i]-d[i]
        possible=True
        if temp > 2*d[i]:
            possible=False
            break
        final=max(0,(temp+1)//2)
        cnt=max(cnt,final)
    if not possible:
        print(-1)
    else:
        print(cnt*4+s)
