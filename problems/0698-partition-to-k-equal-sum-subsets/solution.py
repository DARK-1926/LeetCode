class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        summ=sum(nums)
        if summ%k:
            return False
        n=len(nums)
        target=summ//k
        dp=[False]*(1<<n)
        dp[0]=True
        for mask in range(1<<n):
            if not(dp[mask]):
                continue
            s=sum([nums[i] for i in range(n) if (mask>>i)&1])
            for i in range(n):
                if not((mask>>i)&1) and (s%target)+nums[i]<=target:
                    dp[mask|1<<i]=True
        return dp[(1<<n)-1]
