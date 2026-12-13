class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stk=[]
        n=len(nums)
        ans=[-1]*n
        for i in range(2*n):
            j=i%n
            while stk and nums[stk[-1]]<nums[j]:
                a=stk.pop()
                ans[a]=nums[j]
            if i<n:
                stk.append(i)
        return ans
