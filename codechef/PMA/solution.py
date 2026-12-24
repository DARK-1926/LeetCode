# cook your dish here
for i in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    summ1=0
    summ2=0
    l,k=-1,0
    for i in range(0,n):
        if i%2 :
            if abs(arr[i])>=l:
                l=abs(arr[i])
                k=i
            summ2+=abs(arr[i])
        else:
            summ1+=abs(arr[i])
    maxx=summ1-summ2
    r=1000000000
    for i in range(0,n,2):
        r=min(r,abs(arr[i]))
    print(max(maxx,maxx+2*l-2*r))
