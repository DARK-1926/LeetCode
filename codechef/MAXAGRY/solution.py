# cook your dish here
for i in range(int(input())):
    n,k=map(int,input().split())
    na=min(2*k,n)
    total=n*(n-1)//2
    removed=(n-na-1)*(n-na)//2

    print(total-removed)
