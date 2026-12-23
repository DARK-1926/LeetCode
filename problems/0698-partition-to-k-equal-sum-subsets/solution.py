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
            summ=sum([nums[i] for i in range(n) if (1<<i)&mask])
            for i in range(n):
                if not((1<<i)&mask) and (summ%target)+nums[i]<=target:
                    dp[mask|1<<i]=True
        return dp[(1<<n)-1]
