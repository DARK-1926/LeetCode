class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans=[]
        def solve(temp,i):
            a=sum(temp)
            if a==target:
                if temp not in ans:
                    ans.append(temp)
            if a>target:
                return
            if i<len(candidates):
                solve(temp+[candidates[i]],i)
            if i+1<len(candidates):
                solve(temp+[candidates[i+1]],i+1)
                solve(temp,i+1)
            return
        solve([],0)
        return ans
