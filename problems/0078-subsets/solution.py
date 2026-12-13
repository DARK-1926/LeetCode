class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        ans=[]
        for mask in range(1<<n):
            temp=[]
            for i in range(n):
                if (mask>>i)&1:
                    temp.append(nums[i])
            ans.append(temp)
        return ans
