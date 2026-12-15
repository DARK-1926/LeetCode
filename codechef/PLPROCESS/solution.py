# cook your dish here
for i in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    summ=sum(arr)
    target=summ//2
    cnt=0
    prev=cnt
    for i in range(n):
        if cnt>=target:
            break
        prev=cnt
        cnt+=arr[i]
    print(min(max(prev,summ-prev),max(cnt,summ-cnt)))
