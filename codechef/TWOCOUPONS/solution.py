# cook your dish here
i,j=map(int,input().split())
a=i-i//10-j
b=(i-j)-(i-j)//10
print(min(a,b))
