class Solution:
    def numDecodings(self, s: str) -> int:
        def valid(x):
            if x[0]=='0' or int(x)>26:
                return False
            return True
        dp=[0]*(len(s)+1)
        dp[0]=1
        for i in range(1,len(s)+1):
            temp=0
            if valid(s[i-1]):
                temp+=dp[i-1]
            if i-2>=0 and valid(s[i-2:i]):
                temp+=dp[i-2]
            dp[i]=temp
        print(dp)
        return dp[len(s)]
