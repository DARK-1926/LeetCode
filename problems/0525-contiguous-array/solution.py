class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
            freq={0:-1}
            nums=[i if i>0 else -1 for i in nums]
            ans=0
            s=0
            for i in range(len(nums)):
                s+=nums[i]
                if s in freq:
                    ans=max(ans,i-freq[s])
                else:
                    freq[s]=i
            return ans
