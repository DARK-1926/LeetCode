# cook your dish here
from collections import Counter
for i in range(int(input())):
    n=int(input())
    arr=list(map(int,input().split()))
    b=Counter(arr)
    ans=0
    one=0
    for i in b:
        if b[i]>1:
            ans+=b[i]
        elif b[i]==1:
            one+=1
    ans=ans+min(2,one)
    print(ans)
