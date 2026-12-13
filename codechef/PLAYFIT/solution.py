# cook your dish here
for i in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    minn=arr[0]
    maxx=0
    for i in range(n):
        maxx=max(maxx,arr[i]-minn)
        minn=min(arr[i],minn)
    if maxx>0:
        print(maxx)
    else:
        print('UNFIT')
