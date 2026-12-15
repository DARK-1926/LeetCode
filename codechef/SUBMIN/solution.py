# cook your dish here
n=int(input())
arr=list(map(int,input().split()))
prev=[-1]*n
stk=[]
for i in range(n-1,-1,-1):
    while stk and arr[stk[-1]]>arr[i]:
        a=stk.pop()
        prev[a]=i
    stk.append(i)
nxt=[n]*n
stk=[]
for i in range(n):
    while stk and arr[stk[-1]]>=arr[i]:
        a=stk.pop()
        nxt[a]=i
    stk.append(i)
dic={}
for i in range(n):
    low=i-prev[i]
    high=nxt[i]-i
    dic[arr[i]]=dic.get(arr[i],0)+low*high
for i in range(int(input())):
    a=int(input())
    print(dic.get(a,0))
