# cook your dish here
for i in range(int(input())):
    r,g,b=sorted(map(int, input().split()),reverse=True)
    cnt=0
    if r>0:
        r-=1
        cnt+=1
    if g>0:
        g-=1
        cnt+=1
    if b>0:
        b-=1
        cnt+=1
    if r>0 and g>0:
        r-=1
        g-=1
        cnt+=1
    if r>0 and b>0:
        r-=1
        b-=1
        cnt+=1
    if g>0 and b>0:
        cnt+=1
    print(cnt)
