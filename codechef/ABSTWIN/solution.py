# cook your dish here
for i in range(int(input())):
    n=int(input())
    a=list(map(int,input().split()))
    freq=[0]*(n+1)
    for x in a:
        freq[x]+=1
    maxi=max(freq)
    count=freq.count(maxi)
    ans=0
    for i in range(n):
        student=i+1
        target=a[i]
        if freq[student]==maxi:
            if target==student:
                continue
            if freq[target]==maxi:
                if count==2:
                    ans+=1
            else:
                if count==1:
                    ans+=1
    print(ans)
