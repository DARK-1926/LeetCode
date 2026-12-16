# cook your dish here
for i in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    cnt=0
    dic={arr[0]:True}
    for i in range(1,n):
        if arr[i]!=arr[i-1] and dic.get(arr[i],False):
            cnt+=1
        dic[arr[i]]=True
    print(cnt)
