# cook your dish here
for i in range(int(input())):
    n,x =map(int,input().split())
    a=list(map(int,input().split()))
    if a.count((x-sum(a)))==1:
        print("YES")
    else:
        print("NO")
