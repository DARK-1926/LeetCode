# cook your dish here
for i in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    ans=[]
    summ=sum(arr)//(n-1)
    for i in range(n):
        print(summ-arr[i],end=" ")
    print()
