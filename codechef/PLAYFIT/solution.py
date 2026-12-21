# cook your dish here
for i in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    maxx=-10
    minn=arr[0]
    for i in range(1,n):
        maxx=max(maxx,arr[i]-minn)
        minn=min(minn,arr[i])
    if maxx<=0:
        print('UNFIT')
    else:
        print(maxx)
