from collections import Counter
# cook your dish here
for i in range(int(input())):
    n=int(input())
    s=input()
    b=set()
    stk=[]
    for i in s:
        while stk and stk[-1]!=i:
            if len(stk)%2:
                b.add(stk[-1])
            stk=[]
        stk.append(i)
    if len(stk)%2:
        b.add(stk[-1])
    for i in range(97,123):
        if chr(i) not in b:
            print(chr(i),end="")
    print()
