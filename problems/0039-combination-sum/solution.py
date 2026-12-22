class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []
        def solve(temp, i, total):
            if total == target:
                ans.append(temp)
                return
            if total > target or i == len(candidates):
                return
            solve(temp + [candidates[i]], i, total + candidates[i])
            solve(temp, i + 1, total)
        solve([], 0, 0)
        return ans
