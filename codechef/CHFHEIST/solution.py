# cook your dish here
for i in range(int(input())):
    tot,cool,intial,boost=map(int,input().split())
    cnt=0
    '''for i in range(1,tot+1):
        rate=intial+boost*((i-1)//cool)
        cnt+=rate
    print(cnt)'''
    n=(tot)//cool
    rem=(tot)-(cool*n)
    ap=cool*(n*((2*intial)+(n-1)*(boost))//2)+rem*(intial+n*boost)
    print(ap)
