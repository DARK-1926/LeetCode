# cook your dish here
for i in range(int(input())):
    n=int(input())
    s=input()
    stk=[]
    cnt=0
    flag=False
    for i in s:
        while stk and stk[-1]!=i:
            stk.pop()
            cnt+=1
            flag=True
            break
        if flag:
            flag=False
        else:
            stk.append(i)
    if cnt%2:
        print("Zlatan")
    else:
        print("Ramos")
