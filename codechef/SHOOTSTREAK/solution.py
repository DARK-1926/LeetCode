# cook your dish here
for i in range(int(input())):
    n=int(input())
    s=input()
    ans=0
    for i in range(n):
        if s[i]=='1':
            if i>0 and s[i-1]=='1':
                ans+=2
            else:
                ans+=1
    print(ans)
