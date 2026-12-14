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
freq={}
for i in range(n):
    left=i-prev[i]
    right=nxt[i]-i
    freq[arr[i]]=freq.get(arr[i],0)+left*right
for i in range(int(input())):
    print(freq.get(int(input()),0))
