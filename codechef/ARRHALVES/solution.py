# cook your dish here
import heapq
for i in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    cnt=0
    gr=0
    for i in arr:
        if i >n:
            gr+=1
        else:
            cnt+=gr
    print(cnt)
