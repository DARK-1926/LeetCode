class Solution(object):
    def twoSum(self, nums, target):
        nuums = [(j,i) for i , j in enumerate(nums)]
        nuums.sort()
        left,right= 0,len(nuums)-1
        while left <= right:
            if nuums[left][0]+nuums[right][0]==target:
                return [nuums[left][1],nuums[right][1]]
            elif nuums[left][0]+nuums[right][0]>target:
                right-=1
            else:
                left+=1
